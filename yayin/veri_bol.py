#!/usr/bin/env python3
"""Yayın kopyasında büyük veriyi ayrı dosyalara böler (2026-12-16, Performans Faz 2 — kullanıcı kararı A / A1).

Kullanım (yayinla.sh çağırır): python3 -I veri_bol.py <kaynak.html> <çıktı.html> <veri klasörü>

Neden: sayfa açılır açılmaz kullanılabilsin diye skill dizini, skill kataloğu ve departman akışları ilk yükten çıkar;
tarayıcı ilk boyamadan sonra bunları arka planda indirir (kaynakta v26-lazy-data bloğu). Kaynak dosya değişmez ve
yerelde (file://) tek dosya olarak eşzamanlı çalışır; bölme yalnız yayın kopyasına uygulanır. Eski sikistir.py'nin
yerini alır (o, veriyi sayfanın içine gzip + base64 gömüp bütün betikleri veri açılana kadar bekletiyordu).

Dönüşüm:
  1. KEYS'teki her anahtarın değeri <veri klasörü>/<anahtar>.<md5 ilk 12>.json dosyasına yazılır (sıkı JSON, UTF-8).
     Ad içerikten türediği için dosya değişmez (immutable); Worker uzun önbellekle sunar. .br / .gz'yi yayinla.sh üretir.
  2. DATA'da değer aynı anahtarlı boş yer tutucuyla değişir (nesne → aynı anahtarlar, boş değerler; dizi → []); anahtar
     sırası korunur. Tarayıcı gelen veriyi yer tutucunun içine doldurur (const başvuruları aynı nesneyi gösterir).
  3. DATA betiğinden hemen önce <script id="wpc-lazy">window.WPC_LAZY={files:{anahtar:"/data/…json"}}</script>.
  4. Çalışma anında okunmayan geri alma kayıtları (*Kit) yayın kopyasına girmez: DATA satırı dışındaki kodda adı
     geçmeyen *Kit anahtarı çıkarılır (kaynaktaki betikler --undo için okur; sayfa okumaz). Kodda DATA'ya dinamik
     erişim (Object.keys(DATA), DATA[ifade], ...DATA, JSON.stringify(DATA)) varsa bu tespit güvenilmez: betik durur.
  5. Veri klasöründe bu ve bir önceki yayının dosyaları kalır (açık sekmeler eski adı isteyebilir); diğerleri silinir.
     Liste: veri klasörünün iki üstünde veri-liste.json (yayin/veri-liste.json; yayına gitmez).
Denetimler: DATA bulunur ve tek; anahtarlar var; çıktıdaki DATA ve wpc-lazy betiğinde </script ya da <!-- yok; her dosya
25 MiB'tan küçük; dosyalar geri okununca özgün değerle aynı; yer tutucu tarayıcıdaki gibi doldurulunca DATA'nın
serileştirilmiş hâli özgünle (çıkarılan *Kit'ler hariç) birebir aynı (anahtar sırası dahil).
"""
import hashlib
import json
import os
import re
import sys

KEYS = ["skillDirectory", "skillCatalog", "deptFlows"]
MARK = "<script>const DATA="
URL = "/data/"
LIMIT = 25 * 1024 * 1024


def fail(m):
    sys.exit("HATA (veri_bol.py): " + m)


def empty(v):
    if isinstance(v, dict):
        return {}
    if isinstance(v, list):
        return []
    if isinstance(v, str):
        return ""
    if isinstance(v, bool):
        return False
    if isinstance(v, (int, float)):
        return 0
    return None


def holder(v):
    if isinstance(v, list):
        return []
    if isinstance(v, dict):
        return {k: empty(x) for k, x in v.items()}
    fail("yer tutucu yalnız nesne ya da dizi için")


def fill(p, v):
    """v26-lazy-data.js fill() ile aynı."""
    if isinstance(p, list):
        p.extend(v)
        return
    for k, x in v.items():
        if isinstance(p.get(k), list) and isinstance(x, list) and not p[k]:
            p[k].extend(x)
        else:
            p[k] = x


def bad(t):
    return "</script" in t.lower() or "<!--" in t


def main():
    if len(sys.argv) != 4:
        fail("kullanım: veri_bol.py <kaynak.html> <çıktı.html> <veri klasörü>")
    src, out, ddir = sys.argv[1:]
    s = open(src, encoding="utf-8").read()
    if s.count(MARK) != 1:
        fail("DATA satırı bulunamadı ya da birden çok")
    a = s.index(MARK)
    d, e = json.JSONDecoder().raw_decode(s, a + len(MARK))
    orig = json.dumps(d, ensure_ascii=False)
    if s[a + len(MARK):e] != orig:
        fail("DATA serileştirmesi beklenen biçimde değil (json.dumps ile birebir değil)")
    code = s[:a] + s[e:]
    dyn = re.search(r"Object\.(?:keys|entries|values)\(DATA\)|\bin DATA\b|JSON\.stringify\(DATA\b|DATA\[(?![\"'])|\.\.\.DATA\b", code)
    if dyn:
        fail("kodda DATA'ya dinamik erişim var (" + dyn.group(0) + "); kullanılmayan *Kit tespiti güvenilmez")
    drop = [k for k in d if k.endswith("Kit") and not re.search(r"\b" + re.escape(k) + r"\b", code)]
    kept = [k for k in d if k.endswith("Kit") and k not in drop]
    os.makedirs(ddir, exist_ok=True)
    files, sizes = {}, {}
    rest = dict(d)
    for k in KEYS:
        if k not in d:
            fail("DATA'da anahtar yok: " + k)
        raw = json.dumps(d[k], ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        if len(raw) >= LIMIT:
            fail(f"{k} {len(raw)} bayt — 25 MiB sınırını aşıyor")
        name = f"{k}.{hashlib.md5(raw).hexdigest()[:12]}.json"
        p = os.path.join(ddir, name)
        if not os.path.exists(p) or open(p, "rb").read() != raw:
            open(p, "wb").write(raw)
        if json.loads(open(p, encoding="utf-8").read()) != d[k]:
            fail(name + " geri okununca özgün değerle aynı değil")
        files[k], sizes[k] = name, len(raw)
        rest[k] = holder(d[k])
    drop_b = sum(len(json.dumps(d[k], ensure_ascii=False).encode()) for k in drop)
    for k in drop:
        del rest[k]
    # tarayıcıdaki doldurmanın benzetimi: sonuç özgün DATA ile birebir aynı olmalı
    sim = json.loads(json.dumps(rest, ensure_ascii=False))
    for k in KEYS:
        fill(sim[k], json.loads(open(os.path.join(ddir, files[k]), encoding="utf-8").read()))
    ref = dict(d)
    for k in drop:
        del ref[k]
    if json.dumps(sim, ensure_ascii=False) != json.dumps(ref, ensure_ascii=False):
        fail("yer tutucu doldurulunca DATA özgünle aynı değil")
    new = json.dumps(rest, ensure_ascii=False)
    boot = '<script id="wpc-lazy">window.WPC_LAZY=' + json.dumps(
        {"files": {k: URL + files[k] for k in KEYS}}, ensure_ascii=False, separators=(",", ":")) + ";</script>"
    if bad(new) or bad(boot[len('<script id="wpc-lazy">'):-len("</script>")]):
        fail("DATA ya da wpc-lazy metninde </script ya da <!-- var")
    if s.count('<script id="wpc-lazy">'):
        fail("kaynakta zaten wpc-lazy betiği var")
    s2 = s[:a] + boot + MARK + new + s[e:]
    open(out, "w", encoding="utf-8").write(s2)
    # eski dosyalar: bu ve önceki yayının listesi kalır
    lp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(ddir))), "veri-liste.json")
    prev = []
    if os.path.exists(lp):
        try:
            prev = json.load(open(lp, encoding="utf-8")).get("dosyalar", [])
        except ValueError:
            prev = []
    keep = set(files.values()) | set(prev)
    for f in os.listdir(ddir):
        base = f[:-3] if f.endswith(".br") or f.endswith(".gz") else f
        if base.endswith(".json") and base not in keep:
            os.remove(os.path.join(ddir, f))
    json.dump({"dosyalar": sorted(files.values())}, open(lp, "w", encoding="utf-8"), ensure_ascii=False)
    print("ayrı dosyalar: " + ", ".join(f"{files[k]} {sizes[k] / 1e6:.2f} MB" for k in KEYS)
          + f"; çıkarılan kayıt {len(drop)} (*Kit, {drop_b / 1e6:.2f} MB; kalan: {', '.join(kept) or '-'})"
          + f"; sayfa {len(s2.encode()) / 1e6:.2f} MB (kaynak {len(s.encode()) / 1e6:.2f} MB)")


if __name__ == "__main__":
    main()
