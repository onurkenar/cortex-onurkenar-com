# -*- coding: utf-8 -*-
"""Dijital kimlikler, anahtar kelime grupları, yurt dışı aktarım rehberi ve yazılımcı e-postası (2026-12-01).
Kullanım: python3 -I docs/v26/kimlik_ekle.py <html> [docs/ortak-bilgiler/ortak-bilgiler.json]
Blokları (MODS) <script id="v26-p1">'den hemen sonra, stilleri v26-mobile'dan önce yerinde yeniler (tekrar çalıştırılabilir).
Ayrıca Ortak Bilgiler › Hedef Sorgular (oc_keywords) açıklamasını / örneğini DATA'ya ve verilirse ortak-bilgiler.json'a yazar.
Önce p1_ekle.py (GR_EXTRA, SRV) çalışmış olmalı."""
import json, os, re, sys
H = sys.argv[1]
OB = sys.argv[2] if len(sys.argv) > 2 else None
D = os.path.dirname(os.path.abspath(__file__))
MODS = ["v26-ids", "v26-keywords", "v26-transfer", "v26-noagent", "v26-phase-agents", "v26-domains", "v26-cortex-h"]  # v26-noagent: üst şeritte "Ajan seçilmemiş" sayacı (2026-12-01)
s = open(H, encoding="utf-8").read()
assert '<script id="v26-p1">' in s, "önce p1_ekle.py"

def put(tag, mid, body, anchor_re, before):
    global s
    o = '<%s id="%s">' % (tag, mid)
    s = re.sub(re.escape(o) + r".*?</%s>" % tag, "", s, flags=re.S)
    m = list(re.finditer(anchor_re, s, flags=re.S))
    assert len(m) == 1, (tag, mid, len(m))
    k = m[0].start() if before else m[0].end()
    s = s[:k] + o + body + "</%s>" % tag + s[k:]

prev = r'<script id="v26-p1">.*?</script>'
for mid in MODS:
    jp, cp = os.path.join(D, mid + ".js"), os.path.join(D, mid + ".css")
    if not os.path.exists(jp):
        continue
    js = open(jp, encoding="utf-8").read().strip()
    assert "</script" not in js and "<!--" not in js, mid
    put("script", mid, js, prev, False)
    prev = r'<script id="%s">.*?</script>' % mid
    if os.path.exists(cp):
        css = open(cp, encoding="utf-8").read().strip()
        assert "</style" not in css
        put("style", mid, css, r'<style id="v26-mobile">', True)

# v26-phase-agents (2026-12-01): eski Claude Promptu panelindeki iç prMd() çağrıları sarmalanmış window.prMd'yi kullansın
m = re.search(r'<script id="v26-prompt-md">(.*?)</script>', s, re.S)
assert m, "v26-prompt-md yok"
b = m.group(1)
b2 = b.replace("mkSave(prMd(),", "mkSave(window.prMd(),").replace("new Blob([prMd()])", "new Blob([window.prMd()])")
if b2 != b:
    s = s[:m.start(1)] + b2 + s[m.end(1):]

# oc_keywords metinleri
EXPL = ("Sitenin görünmek istediği aramalar, gruplara ayrılmış olarak: Marka, Ortak Bilgiler › Ürün / Hizmet Listesi'ndeki her kalem, "
        "Kategori / genel, Yerel, Bilgi / soru ve Rakip. Her satıra tek anahtar kelime ya da sorgu yazılır; hedef sayfa, arama niyeti ve "
        "öncelik ayrı hücrelerdedir. Marka için 3–10, her ürün / hizmet için 5–20 kelime çoğu site için yeterlidir.")
EXAMPLE = ("İmplant (ürün / hizmet) grubunda “implant tedavisi fiyatları” — /implant-tedavisi/ — İşlem — Yüksek satırı hizmet sayfasının odak "
           "kelimesi, Google Ads'te “İmplant” reklam grubunun ana kelimesi ve SEO denetiminde arama niyeti kontrolünün hedefi olur; "
           "Marka grubundaki “ornek klinik” marka koruma kampanyasının kelimesidir.")
MARK = "const DATA="
i = s.index(MARK) + len(MARK)
DATA, end = json.JSONDecoder().raw_decode(s, i)
f = next(x for x in DATA["fields"] if x["id"] == "oc_keywords")
f["explanation"], f["example"] = EXPL, EXAMPLE
s = s[:i] + json.dumps(DATA, ensure_ascii=False) + s[end:]
if OB:
    j = json.load(open(OB, encoding="utf-8"))
    hit = 0
    def walk(o):
        global hit
        if isinstance(o, dict):
            if o.get("id") == "oc_keywords":
                t = o.get("new") if isinstance(o.get("new"), dict) else (o if "label" in o else None)
                if t is not None:
                    t["explanation"], t["example"] = EXPL, EXAMPLE
                    hit += 1
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(j)
    assert hit >= 1, "ortak-bilgiler.json'da oc_keywords yok"
    open(OB, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=1) + "\n")
open(H, "w", encoding="utf-8").write(s)
print("tamam", len(s.encode("utf-8")))
