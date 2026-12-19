#!/usr/bin/env python3
"""Sade dil katmanı (2026-12-17, görev "Sade Dil" — Genel Soru Cevap oturumundan, kullanıcı onaylı).

Amaç: teknik bilgisi olmayan kişinin kararları anlayabilmesi. Yalnız görünür metin katmanı: kayıt, alan kimlikleri, seçenek
değerleri, seçenek etiketleri (kurala girer), kural / ruleDetail, Claude promptu ve JSON dışa aktarımı değişmez.

Kaynak tek dosya: docs/sade-dil/sade-dil.json
  glossary : [{id, t (ad), a [eş adlar; sonu "~" olan eş ad Türkçe ek alabilir], d (sade tanım), w (neden önemli), x (örnek), c (kategori),
              ar / nar [yalnız bu menü alanlarında / bu alanlar dışında işaretle], nt 1 [ad t eş ad sayılmaz]}]
             → DATA.glossary (Terimler Sözlüğü; işaretleme, açılır tanım, sözlük sayfası).
  fields   : {alan id: {s, u, w ("u" Siz | "b" Siz + teknik ekip | "t" Teknik ekibiniz) → f.sd;
                         explanation / scenario / example → alanın görünen metni (özgünü kayda alınır);
                         options: {seçenek değeri: {explanation / scenario / example → seçenek metni, sdTr → Türkçe görünen ad notu}}}}
  nav      : [{id, navGroup, navAfter}] — yalnız menü görünümü (Pazarlama kategori paketi).
Görünüm: docs/v26/v26-sade-dil.{js,css} → <style id="v26-sade-dil"> (v26-mobile'dan önce), <script id="v26-sade-dil"> (v26-area-dash'ten önce).

Kullanım:  python3 -I docs/v26/sade_dil_ekle.py <html> [--undo] [--src <json>]
Uygulamadan sonra docs/sade-dil/denetle.py bilgi amaçlı çalışır (bulguları yazar, sonucu engellemez).
Zincirin EN SONU (docs/v26/kararlar_menu_ekle.py'den sonra); zincir geri alınırken İLK --undo edilir.
Her çalıştırmada önce kendini geri alır (tekrar çalıştırılabilir). Kayıt DATA.sadeDilKit (özgün değerler; sayfa okumaz,
yayın kopyasına girmez); --undo DATA'yı ve HTML bloklarını birebir eski hâline döndürür.
"""
import json
import re, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
KIT = "sadeDilKit"
SRC = os.path.join(ROOT, "docs", "sade-dil", "sade-dil.json")
WHO = {"u", "b", "t"}
FKEYS = ("explanation", "scenario", "example")
CATS = None  # serbest; boş olamaz
BAD = ("</script", "<!--", "</style")


def die(m):
    sys.exit("HATA: " + m)


def one(t, s, what):
    n = t.count(s)
    if n != 1:
        die("%s: %d kez bulundu (1 bekleniyordu)" % (what, n))


def load(t):
    a = t.index("<script>const DATA=") + len("<script>const DATA=")
    d, b = json.JSONDecoder().raw_decode(t, a)
    if json.dumps(d, ensure_ascii=False) != t[a:b]:
        die("DATA serileştirmesi birebir değil")
    return d, a, b


def txt(v, what):
    if not isinstance(v, str) or not v.strip():
        die(what + ": boş ya da metin değil")
    for x in BAD:
        if x in v:
            die(what + ": yasak dizgi " + x)
    return v


def check_src(src, d):
    F = {f["id"]: f for f in d["fields"]}
    S = {s["id"]: s for s in d["sections"]}
    G = src.get("glossary") or []
    ids, alias = set(), {}
    for i, g in enumerate(G):
        gid = g.get("id")
        if not gid or gid in ids:
            die("sözlük: kimlik boş ya da tekrar: %r" % gid)
        ids.add(gid)
        for k in ("t", "d"):
            txt(g.get(k), "sözlük %s.%s" % (gid, k))
        for k in ("w", "x", "c"):
            if k in g:
                txt(g[k], "sözlük %s.%s" % (gid, k))
        for k in ("ar", "nar"):
            if k in g and (not isinstance(g[k], list) or not all(isinstance(x, str) and x for x in g[k])):
                die("sözlük %s.%s: alan listesi olmalı" % (gid, k))
        if set(g) - {"id", "t", "a", "d", "w", "x", "c", "ar", "nar", "nt"}:
            die("sözlük %s: bilinmeyen anahtar %s" % (gid, set(g) - {"id", "t", "a", "d", "w", "x", "c", "ar", "nar", "nt"}))
        if "nt" in g and g["nt"] != 1:
            die("sözlük %s.nt: yalnız 1 olabilir" % gid)
        if g.get("nt") and not g.get("a"):
            die("sözlük %s: nt varken eş ad gerekir" % gid)
        for a in ([] if g.get("nt") else [g["t"]]) + list(g.get("a") or []):
            txt(a, "sözlük %s eş ad" % gid)
            k = a.rstrip("~").strip()
            if k in alias and alias[k] != gid:
                o = next(x for x in G if x["id"] == alias[k])
                # aynı eş ad ancak alan kapsamları ayrıysa iki terimde olabilir (ör. PR: Kararlar'da birleştirme isteği, diğer menülerde halkla ilişkiler)
                if not ((g.get("ar") and set(g["ar"]) <= set(o.get("nar") or [])) or (o.get("ar") and set(o["ar"]) <= set(g.get("nar") or []))):
                    die("sözlük: '%s' eş adı iki terimde: %s, %s" % (k, alias[k], gid))
            alias.setdefault(k, gid)
    warn = []
    for fid, e in (src.get("fields") or {}).items():
        f = F.get(fid)
        if not f:
            die("alan yok: " + fid)
        for k in ("s", "u"):
            if k in e:
                txt(e[k], "%s.%s" % (fid, k))
        if "w" in e and e["w"] not in WHO:
            die("%s.w geçersiz: %r" % (fid, e["w"]))
        for k in FKEYS:
            if k in e:
                txt(e[k], "%s.%s" % (fid, k))
        O = {o.get("value"): o for o in (f.get("options") or [])}
        for v, oe in (e.get("options") or {}).items():
            if v not in O:
                die("%s: seçenek yok: %r" % (fid, v))
            for k in FKEYS + ("sdTr",):
                if k in oe:
                    txt(oe[k], "%s[%s].%s" % (fid, v, k))
            extra = set(oe) - set(FKEYS + ("sdTr",))
            if extra:
                die("%s[%s]: bilinmeyen anahtar %s" % (fid, v, extra))
        extra = set(e) - {"s", "u", "w", "options"} - set(FKEYS)
        if extra:
            die("%s: bilinmeyen anahtar %s" % (fid, extra))
        # «Emin değilseniz» önerilen seçenekle çelişmesin (uyarı)
        rec = [str(o.get("label", "")).replace("(önerilen)", "").strip() for o in (f.get("options") or []) if "(önerilen)" in str(o.get("label", ""))]
        cut = lambda r: re.split(r":| \(| / ", r)[0].strip()
        if rec and e.get("u") and not any(r and (r.lower() in e["u"].lower() or cut(r).lower() in e["u"].lower()) for r in rec):
            warn.append("%s: «Emin değilseniz» önerilen seçeneği anmıyor (%s)" % (fid, " / ".join(rec)))
    for n in src.get("nav") or []:
        s = S.get(n.get("id"))
        if not s:
            die("nav: bölüm yok: %r" % n.get("id"))
        if n.get("navAfter") and n["navAfter"] not in S:
            die("nav: navAfter bölümü yok: %r" % n["navAfter"])
        if set(n) - {"id", "navGroup", "navAfter"}:
            die("nav: bilinmeyen anahtar")
        g = n.get("navGroup")
        if g and not any((x.get("navGroup") or x.get("group")) == g and x.get("area") == s.get("area") for x in d["sections"] if x is not s):
            die("nav: grup yok: %r" % g)
    return warn


def data_undo(d):
    kit = d.get(KIT)
    if not kit:
        return False
    F = {f["id"]: f for f in d["fields"]}
    S = {s["id"]: s for s in d["sections"]}

    def rest(obj, keys):
        for k, (had, v) in keys.items():
            if had:
                obj[k] = v
            else:
                obj.pop(k, None)
    for fid, keys in kit["f"].items():
        rest(F[fid], keys)
    for fid, ov in kit["o"].items():
        O = {o.get("value"): o for o in F[fid]["options"]}
        for v, keys in ov.items():
            rest(O[v], keys)
    for sid, keys in kit["s"].items():
        rest(S[sid], keys)
    had, v = kit["g"]
    if had:
        d["glossary"] = v
    else:
        d.pop("glossary", None)
    del d[KIT]
    return True


def data_apply(d, src):
    F = {f["id"]: f for f in d["fields"]}
    S = {s["id"]: s for s in d["sections"]}
    kit = {"f": {}, "o": {}, "s": {}, "g": ["glossary" in d, d.get("glossary")], "note": "docs/v26/sade_dil_ekle.py (--undo)"}

    def put(obj, rec, k, v):
        if k not in rec:
            rec[k] = [k in obj, obj.get(k)]
        obj[k] = v
    d["glossary"] = src.get("glossary") or []
    nf = no = 0
    for fid, e in (src.get("fields") or {}).items():
        f = F[fid]
        rec = kit["f"].setdefault(fid, {})
        sd = {k: e[k] for k in ("s", "u", "w") if k in e}
        if sd:
            put(f, rec, "sd", sd)
        for k in FKEYS:
            if k in e:
                put(f, rec, k, e[k])
        if not rec:
            del kit["f"][fid]
        nf += 1
        O = {o.get("value"): o for o in (f.get("options") or [])}
        for v, oe in (e.get("options") or {}).items():
            orec = kit["o"].setdefault(fid, {}).setdefault(v, {})
            for k in FKEYS + ("sdTr",):
                if k in oe:
                    put(O[v], orec, k, oe[k])
            no += 1
    for n in src.get("nav") or []:
        s = S[n["id"]]
        rec = kit["s"].setdefault(n["id"], {})
        for k in ("navGroup", "navAfter"):
            if k in n:
                put(s, rec, k, n[k])
    d[KIT] = kit
    return nf, no


def block_strip(t, tag, what):
    op = '<%s id="v26-sade-dil">' % tag
    if op not in t:
        return t
    one(t, op, what)
    i = t.index(op)
    j = t.index("</%s>" % tag, i) + len("</%s>" % tag)
    if tag == "style" and t[j:j + 1] == "\n":
        j += 1
    return t[:i] + t[j:]


def block_add(t, tag, body, anchor, what):
    t = block_strip(t, tag, what)
    one(t, anchor, what + " çapası")
    blk = '<%s id="v26-sade-dil">\n%s</%s>%s' % (tag, body, tag, "\n" if tag == "style" else "")
    return t.replace(anchor, blk + anchor)


def main():
    if len(sys.argv) < 2:
        die("kullanım: sade_dil_ekle.py <html> [--undo] [--src <json>]")
    path, args = sys.argv[1], sys.argv[2:]
    undo = "--undo" in args
    src_p = args[args.index("--src") + 1] if "--src" in args else SRC
    t = open(path, encoding="utf-8").read()
    d, a, b = load(t)
    had = data_undo(d)
    warn, nf, no = [], 0, 0
    if not undo:
        src = json.load(open(src_p, encoding="utf-8"))
        warn = check_src(src, d)
        nf, no = data_apply(d, src)
    js = json.dumps(d, ensure_ascii=False)
    for x in BAD[:2]:
        if x in js:
            die("DATA'da " + x + " var")
    t = t[:a] + js + t[b:]
    if undo:
        t = block_strip(t, "style", "HTML stil")
        t = block_strip(t, "script", "HTML betik")
    else:
        css = open(os.path.join(HERE, "v26-sade-dil.css"), encoding="utf-8").read()
        jsx = open(os.path.join(HERE, "v26-sade-dil.js"), encoding="utf-8").read()
        for x in BAD:
            if x in css or x in jsx:
                die("kaynakta yasak dizgi " + x)
        t = block_add(t, "style", css, '<style id="v26-mobile">', "HTML stil")
        t = block_add(t, "script", jsx, '<script id="v26-area-dash">', "HTML betik")
    open(path, "w", encoding="utf-8").write(t)
    for w in warn:
        print("UYARI:", w)
    if undo:
        print("geri alındı" if had else "geri alınacak kayıt yoktu (bloklar temizlendi)")
    else:
        print("uygulandı%s: %d terim, %d karar, %d seçenek" % (" (önceki uygulama geri alındı)" if had else "", len(d.get("glossary") or []), nf, no))
        # Sade dil denetimi (Faz 4): yalnız bilgi — sonucu ve çıkış kodunu etkilemez
        try:
            import importlib.util
            sp = importlib.util.spec_from_file_location("sade_denetle", os.path.join(ROOT, "docs", "sade-dil", "denetle.py"))
            mod = importlib.util.module_from_spec(sp)
            sp.loader.exec_module(mod)
            print(mod.report(mod.audit(path), 10))
        except Exception as e:  # denetim hiçbir zaman uygulamayı durdurmaz
            print("Sade dil denetimi çalıştırılamadı (bilgi): %s" % e)


if __name__ == "__main__":
    main()
