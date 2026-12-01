"""Genel alan tipleri — number, matrix, genel records (2026-12-01, Cortex Geliştirme Talimatı G6 + G5).
Kullanım: python3 -I docs/v26/alan_tipleri_ekle.py <html>
<style id="v26-field-types"> v26-mobile'dan önce, <script id="v26-field-types"> 8. menünün son kayıt betiğinden (v26-legal) sonra —
REC çekirdeği (v26-records) window.recSum'ı yeniden tanımladığı için ondan sonra yüklenmeli.
Tekrar çalıştırılabilir: bloklar varsa kaynaktan yerinde yenilenir. Ana betiğe dokunmaz (one / isset / ruleBase / shown / recSum
sarmalanır). Alan tanımları veriye v3 hattıyla yazılır (docs/v3-moduller/parca_alan_tipleri.py, field_set)."""
import os, re, sys
H = sys.argv[1]
D = os.path.dirname(os.path.abspath(__file__))
s = open(H, encoding="utf-8").read()
js = open(os.path.join(D, "v26-field-types.js"), encoding="utf-8").read().strip()
css = open(os.path.join(D, "v26-field-types.css"), encoding="utf-8").read().strip()
for t in (js, css):
    assert "</script" not in t and "<!--" not in t

def put(tag, body, anchor_re, before):
    global s
    o = '<%s id="v26-field-types">' % tag
    blk = o + body + "</%s>" % tag
    if tag == "style" and o in s:
        s = re.sub(re.escape(o) + r".*?</%s>" % tag, lambda m: blk, s, count=1, flags=re.S)
        return
    s = re.sub(re.escape(o) + r".*?</%s>" % tag, "", s, flags=re.S)  # betik: konumu değişmiş olabilir, çıkarıp yeniden yerleştir
    m = list(re.finditer(anchor_re, s, flags=re.S))
    assert len(m) == 1, (tag, len(m))
    k = m[0].start() if before else m[0].end()
    s = s[:k] + blk + s[k:]

put("style", css, r'<style id="v26-mobile">', True)
put("script", js, r'<script id="v26-legal">.*?</script>', False)
open(H, "w", encoding="utf-8").write(s)
print("tamam", len(s.encode("utf-8")))
