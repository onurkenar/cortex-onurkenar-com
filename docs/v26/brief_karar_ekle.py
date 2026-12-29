# -*- coding: utf-8 -*-
"""Brief Biçimi kararına "Ayrıntılı brief" seçeneği (2026-12-29, kullanıcı kararı). Yalnız DATA.
Kullanım: python3 -I docs/v26/brief_karar_ekle.py <html> [--undo]
- mk_brief_format'a "detailed" seçeneği ("Kurumsal tek tip brief"ten sonra); mevcut seçenekler değişmez.
- mk_brief_format koşullu kararlara (Brief Numarası, Brief Teslimi) "detailed" eklenir, yoksa yeni seçenekte gizlenirlerdi.
- Tasarım teslimi yayından 3 iş günü önce (kullanıcı kararı 2026-12-29): "2 iş günü" yazan üç metin (Brief Biçimi ›
  Kurumsal tek tip brief örneği ve kural ayrıntısı, Özel Gün Hazırlık Süresi kuralı) 3 yapılır; --undo eski metni getirir.
- Sıra: veri katmanlarının sonunda (freshsignal_ekle.py'den sonra); geri almada onlardan önce. Tekrar çalıştırılabilir."""
import hashlib, json, sys

UNDO = "--undo" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]
OPT = {
    "value": "detailed",
    "label": "Ayrıntılı brief",
    "explanation": "Kısa brief'in alanlarına ek olarak her blog yazısı ve sosyal paylaşım kaydında ayrıntılı brief doldurulur: iş ve tasarım sahibi, strateji, ton ve dil, görsel tasarım yönü, üretim kaynakları, onay sorumluları ve formata özel akış (sahne kartları, slaytlar, tek görsel metinleri).",
    "scenario": "Tasarımı ya da videoyu ajans veya birden çok kişi üretiyorsa ve her iş için aynı ayrıntıda tarif gerekiyorsa. Hazırlığı emek ister; revizyonu azaltır.",
    "example": "Bir kısa video kaydına sahne kartları, konuşma metni, kamera notu ve her aşamayı onaylayacak kişiler yazılır.",
    "ruleDetail": "Ayrıntılı brief kısa brief'in bütün alanlarını içerir; ayrıca iş sahibi, tasarım sahibi, öncelik, hedef kitle içgörüsü ve problemi, destekleyici kanıt, ton ve dil sınırları, görsel konsept ve kompozisyon, kaynak dosya bağlantısı, onay aşamalarının sorumluları ve formata özel içerik akışı her kayıtta yazılır. Bilinmeyen bilgi uydurulmaz, boş bırakılır.",
}

with open(p, encoding="utf-8") as f:
    s = f.read()
a = s.index("const DATA=") + len("const DATA=")
D, b = json.JSONDecoder().raw_decode(s, a)
if json.dumps(D, ensure_ascii=False) != s[a:b]:
    sys.exit("HATA: DATA yeniden serileştirme aynı değil")
fs = [f for f in D["fields"] if f["id"] == "mk_brief_format"]
if len(fs) != 1:
    sys.exit("HATA: mk_brief_format tek olmalı")
opts = fs[0]["options"]
if [o["value"] for o in opts if o["value"] != "detailed"] != ["full", "short", "none"]:
    sys.exit("HATA: beklenmeyen seçenek listesi: %s" % [o["value"] for o in opts])
have = any(o["value"] == "detailed" for o in opts)
conds = [c for f in D["fields"] for c in (f.get("showIf") or []) if c.get("field") == "mk_brief_format"]
if len(conds) != 2 or any([v for v in c["in"] if v != "detailed"] != ["full", "short"] for c in conds):
    sys.exit("HATA: beklenmeyen showIf: %s" % conds)
# (karar, seçenek ya da None, anahtar, eski, yeni)
LEAD = [
    ("mk_brief_format", "full", "example", "Teslim: yayından 2 iş günü önce", "Teslim: yayından 3 iş günü önce"),
    ("mk_brief_format", "full", "ruleDetail", "Tasarım yayından en az 2 iş günü önce teslim edilir", "Tasarım yayından en az 3 iş günü önce teslim edilir"),
    ("mk_days_lead", None, "rule", "tasarım yayından en az 2 iş günü önce teslim edilir", "tasarım yayından en az 3 iş günü önce teslim edilir"),
]
for fid, val, key, old, new_ in LEAD:
    fl = [f for f in D["fields"] if f["id"] == fid]
    if len(fl) != 1:
        sys.exit("HATA: karar tek olmalı: " + fid)
    target = fl[0] if val is None else [o for o in fl[0]["options"] if o["value"] == val][0]
    a_, b_ = (new_, old) if UNDO else (old, new_)
    cur = target.get(key, "")
    if cur.count(b_) == 1 and a_ not in cur:
        continue
    if cur.count(a_) != 1:
        sys.exit("HATA: %s.%s.%s içinde tam 1 kez olmalı: %s" % (fid, val, key, a_))
    target[key] = cur.replace(a_, b_)
if UNDO:
    opts[:] = [o for o in opts if o["value"] != "detailed"]
    for c in conds:
        c["in"] = ["full", "short"]
else:
    if not have:
        opts.insert(1, OPT)
    else:
        opts[[o["value"] for o in opts].index("detailed")] = OPT
    for c in conds:
        c["in"] = ["full", "short", "detailed"]
new = json.dumps(D, ensure_ascii=False)
if "</script" in new or "<!--" in new:
    sys.exit("HATA: DATA içinde </script ya da <!--")
s = s[:a] + new + s[b:]
with open(p, "w", encoding="utf-8") as f:
    f.write(s)
print("tamam%s · md5 %s · boyut %d" % (" (geri alındı)" if UNDO else "", hashlib.md5(s.encode("utf-8")).hexdigest(), len(s.encode("utf-8"))))
