#!/bin/sh
# WP-OnKe → cortex.onurkenar.com
# 2026-11-07: ana sayfa yayın sırasında önceden sıkıştırılır (index.html.br / .gz) — Cloudflare'in 22 MB'lık
# dosyayı anlık sıkıştırması çok yavaştı. Worker (src/index.js) uygun sürümü gönderir; ETag = içerik md5.
set -eu
cd "$(dirname "$0")"
SRC=../web-proje-gelistirme.html
LIMIT=26214400  # Cloudflare statik dosya sınırı: 25 MiB
# 2026-12-16 (Performans Faz 2): skill dizini, skill kataloğu ve departman akışları yayın kopyasında ayrı dosyalardır
# (veri_bol.py → public/data/<ad>.<özet>.json; sayfa ilk boyamadan sonra arka planda indirir). Kaynak dosya değişmez;
# sınır yalnız yayın kopyasına ve veri dosyalarına uygulanır. Önceki yöntem (sikistir.py, 2026-11-11: gzip + base64
# gömme) artık çağrılmıyor.
PREV_ETAG=$(sed -n 's/.*"\([0-9a-f]*\)".*/\1/p' src/etag.js 2>/dev/null || true)
# 2026-12-01: sürüm vXX.YY — kaynak içeriği son yayından beri değiştiyse YY bir artar (surum.py, kayıt surum.json).
PREV_V=$(python3 -I -c 'import json;print(json.load(open("surum.json",encoding="utf-8"))["surum"])' 2>/dev/null || true)
python3 -I surum.py "$SRC" surum.json
# 2026-12-14: sürüm değiştiyse yenilikler.json'a kayıt (notlar git commit başlıklarından; elle: YENILIKLER="a | b").
python3 -I yenilikler.py ekle surum.json yenilikler.json "$PREV_V"
python3 -I veri_bol.py "$SRC" public/index.html.tmp public/data
# 2026-12-01: üst şeritteki "Son güncelleme" — kaynak dosyanın değişme zamanı (epoch sn) <meta name="cortex-build">'e yazılır.
# Şimdiki zaman değil: içerik değişmediyse ETag de değişmez (IndexNow gereksiz bildirim göndermez).
python3 -I -c '
import os,sys
p,src=sys.argv[1],sys.argv[2]
s=open(p,encoding="utf-8").read();m="<meta name=\"cortex-build\" content=\"\">"
assert s.count(m)==1,"cortex-build meta etiketi bulunamadı"
open(p,"w",encoding="utf-8").write(s.replace(m,m.replace("\"\"","\"%d\""%int(os.path.getmtime(src)))))
' public/index.html.tmp "$SRC"
SIZE=$(wc -c < public/index.html.tmp | tr -d ' ')
if [ "$SIZE" -ge "$LIMIT" ]; then
  rm -f public/index.html.tmp
  echo "HATA: yayın kopyası $SIZE bayt — 25 MiB sınırını aşıyor, yayınlanamaz." >&2
  exit 1
fi
mv public/index.html.tmp public/index.html
# 2026-12-11: güncel olmayan sürüm uyarısı — açık sekmeler /cortex-surum.json'u okuyup kendi sürümleriyle karşılaştırır
# (v26-version.js). build = cortex-build meta etiketine yazılan değerin aynısı; dosya önbelleğe alınmaz (_headers: no-store).
python3 -I -c '
import json,os,sys
v=json.load(open("surum.json",encoding="utf-8"))["surum"]
# 2026-12-14: son 30 sürümün yenilikleri — güncelleme penceresi açık sürümden yenilerini listeler.
y=[{"v":e["v"],"tarih":e["tarih"],"notlar":e["notlar"]} for e in (json.load(open("yenilikler.json",encoding="utf-8")) if os.path.exists("yenilikler.json") else [])[:30]]
json.dump({"v":v,"build":int(os.path.getmtime(sys.argv[1])),"yenilikler":y},open("public/cortex-surum.json","w",encoding="utf-8"),ensure_ascii=False)
' "$SRC"
echo "cortex-surum.json: $(wc -c < public/cortex-surum.json | tr -d ' ') bayt"
echo "index.html: $SIZE bayt (sınırın %$((SIZE * 100 / LIMIT))'i; kaynak $(wc -c < "$SRC" | tr -d ' ') bayt)"
# 2026-12-18 (Sade Dil Faz 4, kullanıcı kararı "Yalnız göstersin"): sade dil denetiminin özet satırı (hata / uyarı sayısı).
# Sonuç yayını durdurmaz; betik çalışamazsa yalnız not düşülür. Ayrıntı: python3 -I docs/sade-dil/denetle.py
DEN=$(python3 -I ../docs/sade-dil/denetle.py "$SRC" 2>&1 | head -1) || true
echo "${DEN:-Sade dil denetimi çalıştırılamadı (yayın sürüyor)}"
# 2026-12-16: veri dosyaları — her biri 25 MiB'tan küçük, önceden sıkıştırılır (.br / .gz); açılınca özgünle aynı olmalı.
node -e '
const fs=require("fs"),z=require("zlib"),L=26214400;
for(const f of fs.readdirSync("public/data").filter(f=>f.endsWith(".json"))){
  const p="public/data/"+f,b=fs.readFileSync(p);
  if(b.length>=L){console.error("HATA: "+p+" 25 MiB sınırını aşıyor");process.exit(1)}
  if(!fs.existsSync(p+".br")||!z.brotliDecompressSync(fs.readFileSync(p+".br")).equals(b))fs.writeFileSync(p+".br",z.brotliCompressSync(b,{params:{[z.constants.BROTLI_PARAM_QUALITY]:11,[z.constants.BROTLI_PARAM_LGWIN]:24,[z.constants.BROTLI_PARAM_SIZE_HINT]:b.length,[z.constants.BROTLI_PARAM_MODE]:z.constants.BROTLI_MODE_TEXT}}));
  if(!fs.existsSync(p+".gz")||!z.gunzipSync(fs.readFileSync(p+".gz")).equals(b))fs.writeFileSync(p+".gz",z.gzipSync(b,{level:9}));
  if(!z.brotliDecompressSync(fs.readFileSync(p+".br")).equals(b)||!z.gunzipSync(fs.readFileSync(p+".gz")).equals(b)){console.error("HATA: "+p+" sıkıştırılmış hâli özgünle aynı değil");process.exit(1)}
  console.log(f+": "+b.length+" bayt · br "+fs.statSync(p+".br").size+" · gz "+fs.statSync(p+".gz").size);
}'
node -e '
const fs=require("fs"),z=require("zlib"),c=require("crypto");
const b=fs.readFileSync("public/index.html");
fs.writeFileSync("public/index.html.br.tmp",z.brotliCompressSync(b,{params:{[z.constants.BROTLI_PARAM_QUALITY]:11,[z.constants.BROTLI_PARAM_LGWIN]:24,[z.constants.BROTLI_PARAM_SIZE_HINT]:b.length,[z.constants.BROTLI_PARAM_MODE]:z.constants.BROTLI_MODE_TEXT}}));
fs.renameSync("public/index.html.br.tmp","public/index.html.br");
fs.writeFileSync("public/index.html.gz.tmp",z.gzipSync(b,{level:9}));
fs.renameSync("public/index.html.gz.tmp","public/index.html.gz");
const tag=c.createHash("md5").update(b).digest("hex");
fs.writeFileSync("src/etag.js","export const ETAG = \""+tag+"\";\n");
console.log("index.html.br: "+fs.statSync("public/index.html.br").size+" bayt · index.html.gz: "+fs.statSync("public/index.html.gz").size+" bayt · ETag "+tag);
'
npx wrangler deploy "$@"

# 2026-11-12: IndexNow — sayfa içeriği değiştiyse (ETag farklı) ana sayfa adresi IndexNow'a bildirilir; tek gönderim
# Bing, Yandex, Naver, Seznam ve Yep ile paylaşılır (Google katılmıyor). Değişmemiş adres gönderilmez. Anahtar dosyası
# public/<32 hex>.txt (içinde yalnız anahtar, kökte); önce canlıda erişilebildiği doğrulanır. Bildirim hatası yayını
# başarısız saymaz, yalnız uyarı yazar. Elle zorlamak için: INDEXNOW_FORCE=1 npm run yayinla
HOST=cortex.onurkenar.com
KEY=$(ls public | sed -n 's/^\([0-9a-f]\{32\}\)\.txt$/\1/p' | head -1)
NEW_ETAG=$(sed -n 's/.*"\([0-9a-f]*\)".*/\1/p' src/etag.js)
if [ -z "$KEY" ]; then
  echo "IndexNow: anahtar dosyası yok (public/<anahtar>.txt) — bildirim atlandı." >&2
elif [ "$NEW_ETAG" = "$PREV_ETAG" ] && [ "${INDEXNOW_FORCE:-0}" != "1" ]; then
  echo "IndexNow: sayfa içeriği değişmedi (ETag aynı) — bildirim gönderilmedi."
else
  LIVE=""; i=0
  while [ $i -lt 6 ]; do
    LIVE=$(curl -s -m 15 "https://$HOST/$KEY.txt" || true)
    [ "$LIVE" = "$KEY" ] && break
    i=$((i+1)); sleep 5
  done
  if [ "$LIVE" != "$KEY" ]; then
    echo "IndexNow: https://$HOST/$KEY.txt canlıda anahtarı döndürmüyor — bildirim gönderilmedi." >&2
  else
    CODE=$(curl -s -m 30 -o /dev/null -w "%{http_code}" -X POST "https://api.indexnow.org/indexnow" \
      -H "Content-Type: application/json; charset=utf-8" \
      -d "{\"host\":\"$HOST\",\"key\":\"$KEY\",\"keyLocation\":\"https://$HOST/$KEY.txt\",\"urlList\":[\"https://$HOST/\"]}" || true)
    case "$CODE" in
      200|202) echo "IndexNow: https://$HOST/ bildirildi (HTTP $CODE)." ;;
      *) echo "IndexNow: bildirim yanıtı HTTP $CODE (400 biçim, 403 anahtar, 422 alan adı / anahtar uyumsuz, 429 çok sık) — yayın etkilenmedi." >&2 ;;
    esac
  fi
fi
