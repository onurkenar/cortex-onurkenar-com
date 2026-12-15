"""Madde listesi düzenleyicisi (2026-12-15) — docs/proje-ozu/v26-plist.{js,css}.
Kullanım: python3 -I docs/proje-ozu/madde_listesi_ekle.py <html>
Tekrar çalıştırılabilir: bloklar varsa kaynaktan yerinde yenilenir, kanca yalnız eksikse yazılır.
Kancalar: one() — BFL_F'deki metin kararları (project_problems, project_goals, project_success) textarea yerine madde listesiyle
(bflInput) çizilir; seçimli kararlarda cards(f)'ten sonra bflGeo(f) (00.10 Hizmet Coğrafyası › Lokasyonlar → mk_geo_detail).
Değer metin olarak kalır (tek madde düz metin, birden çok madde "- " satırları); ruleBase blokta sarmalanır. DATA değişmez."""
import os, re, sys
H = sys.argv[1]
D = os.path.dirname(os.path.abspath(__file__))
s = open(H, encoding="utf-8").read()
js = open(os.path.join(D, "v26-plist.js"), encoding="utf-8").read().strip()
css = open(os.path.join(D, "v26-plist.css"), encoding="utf-8").read().strip()
for t in (js, css):
    assert "</script" not in t and "<!--" not in t and "</style" not in t

B, E_ = "/*V26-BFLIST:BEGIN*/", "/*V26-BFLIST:END*/"
blk = B + "\n" + js + "\n" + E_ + "\n"
if B in s:
    s = re.sub(re.escape(B) + r".*?" + re.escape(E_) + r"\n", lambda m: blk, s, count=1, flags=re.S)
else:
    a = "\nfunction one(f){if(f.derive"
    assert s.count(a) == 1, s.count(a)
    s = s.replace(a, "\n" + blk + a[1:])
st = '<style id="v26-plist">' + css + "</style>"
if '<style id="v26-plist">' in s:
    s = re.sub(r'<style id="v26-plist">.*?</style>', lambda m: st, s, count=1, flags=re.S)
else:
    a = '<style id="v26-mobile">'
    assert s.count(a) == 1
    s = s.replace(a, st + a)
hook = "else if(BFL_F[f.id])c=bflInput(f);"
if hook not in s:
    a = "else if(SVC_F[f.id])c=svcInput(f);"
    assert s.count(a) == 1, s.count(a)
    s = s.replace(a, hook + a)
geo = 'c=cards(f)+(typeof bflGeo==="function"?bflGeo(f):"");'
if geo not in s:
    a2 = 'else if(f.type==="select"||f.type==="multiselect")c=cards(f);'
    assert s.count(a2) == 1, s.count(a2)
    s = s.replace(a2, 'else if(f.type==="select"||f.type==="multiselect")' + geo)
open(H, "w", encoding="utf-8").write(s)
print("tamam", len(s))
