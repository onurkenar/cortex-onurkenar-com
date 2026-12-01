"""Üçüncü Taraf Hizmet ve Veri İşleyen Kaydı — G3 (2026-12-01). docs/v26/v26-service-registry.{js,css}.
Kullanım: python3 -I docs/v26/hizmet_kaydi_ekle.py <html>
<script id="v26-service-registry"> v26-field-types betiğinden hemen sonra (FT, FT_RULE, FT_TOOLS ondan gelir), stil v26-mobile'dan önce.
Çelişkiler v26-global-rules'taki window.GR_EXTRA ile sayaca gider. Tekrar çalıştırılabilir. Alan tanımı v3 hattında
(docs/v3-moduller/parca_hizmet_kaydi.py)."""
import os, re, sys
H = sys.argv[1]
D = os.path.dirname(os.path.abspath(__file__))
s = open(H, encoding="utf-8").read()
js = open(os.path.join(D, "v26-service-registry.js"), encoding="utf-8").read().strip()
css = open(os.path.join(D, "v26-service-registry.css"), encoding="utf-8").read().strip()
for t in (js, css):
    assert "</script" not in t and "<!--" not in t
assert '<script id="v26-field-types">' in s, "önce alan_tipleri_ekle.py"

def put(tag, body, anchor_re, before):
    global s
    o = '<%s id="v26-service-registry">' % tag
    blk = o + body + "</%s>" % tag
    s = re.sub(re.escape(o) + r".*?</%s>" % tag, "", s, flags=re.S)
    m = list(re.finditer(anchor_re, s, flags=re.S))
    assert len(m) == 1, (tag, len(m))
    k = m[0].start() if before else m[0].end()
    s = s[:k] + blk + s[k:]

put("style", css, r'<style id="v26-mobile">', True)
put("script", js, r'<script id="v26-field-types">.*?</script>', False)
open(H, "w", encoding="utf-8").write(s)
print("tamam", len(s.encode("utf-8")))
