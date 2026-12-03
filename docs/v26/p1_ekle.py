"""P1 maddelerinin koşulları ve uyarıları (2026-12-01). docs/v26/v26-p1.{js,css}.
Kullanım: python3 -I docs/v26/p1_ekle.py <html>
<script id="v26-p1"> v26-service-registry betiğinden hemen sonra (Hizmet Kaydı'nı okur), stil v26-mobile'dan önce.
Uyarılar v26-global-rules'taki window.GR_EXTRA ile sayaca gider. Tekrar çalıştırılabilir. Alanlar v3 hattında (parca_z_p1a.py …)."""
import os, re, sys
H = sys.argv[1]
D = os.path.dirname(os.path.abspath(__file__))
s = open(H, encoding="utf-8").read()
js = open(os.path.join(D, "v26-p1.js"), encoding="utf-8").read().strip()
css = open(os.path.join(D, "v26-p1.css"), encoding="utf-8").read().strip()
for t in (js, css):
    assert "</script" not in t and "<!--" not in t
assert '<script id="v26-service-registry">' in s, "önce hizmet_kaydi_ekle.py"

def put(tag, body, anchor_re, before):
    global s
    o = '<%s id="v26-p1">' % tag
    blk = o + body + "</%s>" % tag
    old = re.findall(re.escape(o) + r".*?</%s>" % tag, s, flags=re.S)
    if len(old) == 1:  # varsa yerinde yenile (stil bloğunun sırası CSS önceliğini etkiler)
        s = s.replace(old[0], blk, 1)
        return
    s = re.sub(re.escape(o) + r".*?</%s>" % tag, "", s, flags=re.S)
    m = list(re.finditer(anchor_re, s, flags=re.S))
    assert len(m) == 1, (tag, len(m))
    k = m[0].start() if before else m[0].end()
    s = s[:k] + blk + s[k:]

put("style", css, r'<style id="v26-mobile">', True)
put("script", js, r'<script id="v26-service-registry">.*?</script>', False)
open(H, "w", encoding="utf-8").write(s)
print("tamam", len(s.encode("utf-8")))
