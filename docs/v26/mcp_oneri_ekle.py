# -*- coding: utf-8 -*-
"""Kararlara göre MCP önerisi (2026-12-01, kullanıcı isteği: "öneri yolunu yap").
Kullanım: python3 -I docs/v26/mcp_oneri_ekle.py <html>
<script id="v26-mcp-rec"> bloğunu <script id="v26-area-dash">'ten (en son betik) hemen önce, <style id="v26-mcp-rec">'i
<style id="v26-mobile">'dan önce yerinde yeniler (tekrar çalıştırılabilir). Ana betiğe ve DATA'ya dokunmaz.
Denetim: v26-mcp-rec.js'teki MR tablosundaki MCP kimliklerinin hepsi DATA.mcpCatalog'da, karar kimliklerinin hepsi DATA.fields'ta,
eşleşen değerler alanın seçeneklerinde olmalı (boolean alanda true)."""
import json, os, re, sys
H = sys.argv[1]
D = os.path.dirname(os.path.abspath(__file__))
MID = "v26-mcp-rec"
s = open(H, encoding="utf-8").read()
js = open(os.path.join(D, MID + ".js"), encoding="utf-8").read().strip()
css = open(os.path.join(D, MID + ".css"), encoding="utf-8").read().strip()
assert "</script" not in js and "<!--" not in js and "</style" not in css

# --- denetim ---
MARK = "const DATA="
i = s.index(MARK) + len(MARK)
DATA, _ = json.JSONDecoder().raw_decode(s, i)
MC = {x["id"] for x in DATA["mcpCatalog"]["items"]}
FI = {f["id"]: f for f in DATA["fields"]}
m = re.search(r"const MR=\[(.*?)\n\];", js, re.S)
assert m, "MR tablosu bulunamadı"
rows = json.loads("[" + m.group(1).replace("\n", "") + "]")
err = []
for fid, vals, ids in rows:
    f = FI.get(fid)
    if not f:
        err.append("alan yok: " + fid); continue
    for mid in ids:
        if mid not in MC:
            err.append("MCP yok: %s (%s)" % (mid, fid))
    if vals == "*":
        continue
    if f.get("type") == "boolean":
        if vals != [True]:
            err.append("boolean alan yalnız [true]: " + fid)
        continue
    ov = {o.get("value") for o in f.get("options") or []}
    for v in vals:
        if v not in ov:
            err.append("değer yok: %s = %r" % (fid, v))
assert not err, "\n".join(err)

def put(tag, body, anchor):
    global s
    o = '<%s id="%s">' % (tag, MID)
    s = re.sub(re.escape(o) + r".*?</%s>" % tag, "", s, flags=re.S)
    assert s.count(anchor) == 1, anchor
    k = s.index(anchor)
    s = s[:k] + o + body + "</%s>" % tag + s[k:]

put("script", js, '<script id="v26-area-dash">')
put("style", css, '<style id="v26-mobile">')
open(H, "w", encoding="utf-8").write(s)
print("tamam", len(rows), "kural", len(s.encode("utf-8")))
