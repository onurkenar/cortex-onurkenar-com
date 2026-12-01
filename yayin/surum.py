# -*- coding: utf-8 -*-
"""Sürüm numarası vXX.YY (2026-12-01, kullanıcı isteği). Kaynak: <title>Web Project Configurator vXX.YY</title>.
yayinla.sh her yayından önce çalıştırır: kaynak dosyanın içeriği (başlıktaki sürüm hariç) son yayından beri değiştiyse
YY bir artar (iki hane: 01, 02 … 99, 100) ve başlığa yazılır; değişmediyse sürüm aynı kalır. Büyük sürüm (XX) elle
değiştirilir: başlığa yeni sürüm yazılırsa (ör. v27.01) o kabul edilir, artırılmaz. Kayıt: yayin/surum.json
{surum, kaynak (sürümsüz içeriğin md5'i), tarih}. Kullanım: python3 -I surum.py <html> <surum.json>"""
import hashlib, json, os, re, sys, time
H, J = sys.argv[1], sys.argv[2]
RE = re.compile(r"<title>Web Project Configurator v(\d+)\.(\d+)</title>")
def oku():
    b = open(H, "rb").read(); s = b.decode("utf-8")
    m = RE.findall(s)
    assert len(m) == 1, "başlıkta vXX.YY sürümü bulunamadı (ya da birden çok)"
    return b, s, m[0]
b, s, (mj, mn) = oku()
cur = "%s.%s" % (mj, mn)
h = hashlib.md5(RE.sub("<title>Web Project Configurator vX</title>", s).encode("utf-8")).hexdigest()
old = json.load(open(J, encoding="utf-8")) if os.path.exists(J) else None
new = cur
if old and old.get("kaynak") != h and old.get("surum") == cur:
    new = "%s.%02d" % (mj, int(mn) + 1)
    b2, s2, _ = oku()
    assert b2 == b, "kaynak dosya okuma sırasında değişti — yeniden deneyin"
    open(H, "w", encoding="utf-8").write(RE.sub("<title>Web Project Configurator v%s</title>" % new, s, count=1))
why = "ilk kayıt" if not old else ("içerik değişti → v%s" % new if new != cur else ("elle belirlenen sürüm" if old.get("surum") != cur else "içerik değişmedi"))
json.dump({"surum": new, "kaynak": h, "tarih": time.strftime("%Y-%m-%d %H:%M:%S")}, open(J, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Sürüm v%s (%s)" % (new, why))
