#!/usr/bin/env python3
"""Sade dil denetimi (2026-12-18, Sade Dil Faz 4 — Genel Soru Cevap oturumundan, kullanıcı onaylı).

Amaç: sonradan eklenen ya da değiştirilen karar ve seçenek metinleri sade dil standardının altına düşerse
haber vermek. SALT OKUR: HTML'i okur, DATA'yı json.JSONDecoder().raw_decode ile alır, hiçbir dosyaya yazmaz.

Kullanım:  python3 -I docs/sade-dil/denetle.py [<html>] [--json] [--max N]
  <html>  varsayılan: web-proje-gelistirme.html (proje kökü)
  --json  bulguları JSON olarak yazar ({"hata": [...], "uyari": [...], "bilgi": {...}, "ozet": {...}})
  --max N metin çıktısında her türden en çok N satır (varsayılan 40; 0 = hepsi)
Çıkış kodu: hata varsa 1, yalnız uyarı / bilgi varsa 0 (dosya okunamazsa 2).

Ölçütler (Faz 3'teki "kalan zayıf metin: 0" sayısını veren ölçütlerle aynı):
  HATA
    bos     karar ya da seçenekte açıklama / senaryo / örnek boş (seçenek açıklaması: option.explanation →
            descs[label] → descs[value], uygulamadaki öncelikle)
    zayif   karar açıklaması < 90 VE senaryosu < 45 karakter; seçenek açıklaması < 40 karakter
    kutu    kutu zorunlu menülerde (Kararlar'ın bütün grupları, Ortak Bilgiler, Google, Meta, SEO Denetimi, Yapay Zekâ,
            Pazarlama, Satış, Proje, Rapor, Kreatif Tasarım, Rakipler, LinkedIn,
            Yıllık İçerik & Reklam Planı, İçerik Planlama — 2026-12-23'ten beri bütün menüler) «Basitçe / Emin
            değilseniz / Kim karar verir?» kutusu (f.sd) yok ya da eksik (s / u boş, w ∉ u, b, t); başka menüde verilmiş kutu da
            eksiksiz olmalı
    html    DATA'daki herhangi bir metinde </script ya da <!-- (tek satırlık DATA betiğini kırar)
    sozluk  sözlük kaydında ad / tanım boş ya da kimlik tekrarı
  UYARI
    oneri   «Emin değilseniz» etikette "(önerilen)" olan seçeneği anmıyor
    uzun    aşırı uzun metin: karar açıklaması > 1000, senaryo / örnek > 500, seçenek açıklaması > 500,
            Basitçe > 300, Emin değilseniz > 220 karakter (2026-12-18 dağılımında p99'un epey üstü)
    sdtr    seçenek adı genel İngilizce görünüyor ve Türkçe görünen ad notu (sdTr) yok (sezgisel; marka / ürün
            adı, kısaltma ve iki dilli etiket — "—", "/" ya da parantezle Türkçe karşılığı olan — sayılmaz;
            elle incelenmiş ürün adları SDTR_OK listesinde)
  BİLGİ (çıkış kodunu etkilemez)
    aday    karar metinlerinde geçen, sözlükte olmayan büyük harfli kısaltmalar (sözlüğe eklenecek terim adayı)
"""
import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MARK = "<script>const DATA="
BAD = ("</script", "<!--")
FK = ("explanation", "scenario", "example")
WHO = {"u", "b", "t"}
MIN_FE, MIN_FS, MIN_OE = 90, 45, 40
LONG = {"explanation": 1000, "scenario": 500, "example": 500, "opt": 500, "s": 300, "u": 220}
NAVN = {"brief": "Proje", "creative": "Kreatif Tasarım", "report": "Rapor", "sales": "Satış", "audit": "SEO Denetimi", "google": "Google", "meta": "Meta", "ai": "Yapay Zekâ"}
SUBN = {"": "Pazarlama", "ai": "Yapay Zekâ", "audit": "SEO Denetimi", "creative": "Kreatif Tasarım",
        "dataplan": "Yıllık İçerik & Reklam Planı", "google": "Google", "linkedin": "LinkedIn", "meta": "Meta",
        "plan": "İçerik Planlama", "report": "Rapor", "rivals": "Rakipler", "sales": "Satış"}
BOX_MENUS = {"Kararlar", "Ortak Bilgiler", "Google", "Meta", "SEO Denetimi", "Yapay Zekâ", "Pazarlama", "Satış",
             "Proje", "Rapor", "Kreatif Tasarım", "Rakipler", "LinkedIn", "Yıllık İçerik & Reklam Planı",
             "İçerik Planlama"}
TRCH = re.compile(r"[çğıöşüÇĞİÖŞÜâîû]")
# Genel İngilizce kelimeler (sdTr sezgisi). Ürün / marka adlarında sık geçen kelimeler (cloud, server, page …) bilerek yok.
EN = set("""an and or of the for with without to in by per only all any none not off full first last best custom
default manual automatic based mode level basic standard advanced premium free paid monthly yearly weekly daily hourly
self hosted managed static dynamic single multi open closed strict flexible soft hard light dark simple other new
existing public private internal external shared dedicated local global live staging production primary secondary
fallback always never optional required enabled disabled yes no small medium large high low minimal maximal
balanced aggressive conservative""".split())
TRW = set("""ve ile yok var veya için her en az çok tek iki üç dört bir bu da de mi ya sade tam""".split())
ACR_SKIP = set("""TL USD EUR TRY TR US AB ABD KDV YYYY AA GG SS DD MB KB GB TB A4 A3 A5 Q1 Q2 Q3 Q4 P0 P1 P2 P3 ID OK""".split())
# sdtr istisnası: yalnız elle incelenmiş (alan, seçenek değeri) çiftleri; genel kural değişmez. Etiket değişirse istisna düşer.
SDTR_OK = {
    ("cf_products", "for SaaS"): "for SaaS",  # Cloudflare ürün adı (Cloudflare for SaaS)
    ("cms_seo_plugin", "aioseo"): "All in One SEO",  # WordPress eklentisinin adı
}


def menu_of(s):
    if s.get("nav"):
        return NAVN.get(s["nav"], s["nav"])
    if s.get("sub") == "audit":
        return "SEO Denetimi"
    a = s.get("area") or "project"
    if a == "project":
        return "Kararlar"
    if a == "common":
        return "Ortak Bilgiler"
    return SUBN.get(s.get("sub") or "", s.get("sub") or a)


def load(path):
    t = open(path, encoding="utf-8").read()
    i = t.find(MARK)
    if i < 0 or t.find(MARK, i + 1) >= 0:
        raise ValueError("DATA betiği bulunamadı ya da birden çok")
    d, end = json.JSONDecoder().raw_decode(t, i + len(MARK))
    return t[i + len(MARK):end], d


def walk(x, path=""):
    if isinstance(x, str):
        yield path, x
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from walk(v, path + "." + str(k) if path else str(k))
    elif isinstance(x, list):
        for n, v in enumerate(x):
            yield from walk(v, "%s[%d]" % (path, n))


def english_label(label):
    L = re.sub(r"\(önerilen\)", "", str(label or "")).strip()
    if not L or TRCH.search(L) or "—" in L or " / " in L or "(" in L:
        return False
    w = [x for x in re.findall(r"[A-Za-z]+", L) if len(x) > 1]  # tek harf (A4, B2B) sayılmaz
    if not w or any(x.lower() in TRW for x in w):
        return False
    gen = [x for x in w if x.lower() in EN]
    # kelimelerin çoğu genel İngilizce olmalı; tek kelimelik etikette o kelime genel olmalı
    return len(gen) >= 1 and len(gen) * 2 >= len(w)


def audit(path):
    raw, d = load(path)
    S = {s["id"]: s for s in d.get("sections") or []}
    DE = d.get("descs") or {}
    err, warn = [], []

    def where(f, s):
        if not s:
            return "? › %s" % f.get("label", "")
        g = s.get("navGroup") or s.get("group") or ""
        m = menu_of(s)
        return " › ".join(x for x in (m, g if g and g != m else "", s.get("name", ""), f.get("label", "")) if x)

    def add(L, kind, f, s, why, key=""):
        L.append({"tur": kind, "yer": where(f, s), "id": f.get("id") + (("[%s]" % key) if key else ""), "neden": why})

    def oexp(o):
        return o.get("explanation") or DE.get(o.get("label")) or DE.get(o.get("value")) or ""

    for f in d.get("fields") or []:
        s = S.get(f.get("section"))
        m = menu_of(s) if s else ""
        ln = {k: len((f.get(k) or "").strip()) for k in FK}
        for k in FK:
            if not ln[k]:
                add(err, "bos", f, s, "karar metni boş: " + k)
        if ln["explanation"] and ln["scenario"] and ln["explanation"] < MIN_FE and ln["scenario"] < MIN_FS:
            add(err, "zayif", f, s, "karar açıklaması %d (< %d) ve senaryosu %d (< %d) karakter" % (ln["explanation"], MIN_FE, ln["scenario"], MIN_FS))
        for k in FK:
            if ln[k] > LONG[k]:
                add(warn, "uzun", f, s, "%s %d karakter (> %d)" % (k, ln[k], LONG[k]))
        opts = f.get("options") or []
        for o in opts:
            v = str(o.get("value"))
            e = oexp(o).strip()
            if not e:
                add(err, "bos", f, s, "seçenek açıklaması boş", v)
            elif len(e) < MIN_OE:
                add(err, "zayif", f, s, "seçenek açıklaması %d karakter (< %d)" % (len(e), MIN_OE), v)
            elif len(e) > LONG["opt"]:
                add(warn, "uzun", f, s, "seçenek açıklaması %d karakter (> %d)" % (len(e), LONG["opt"]), v)
            for k in ("scenario", "example"):
                if not (o.get(k) or "").strip():
                    add(err, "bos", f, s, "seçenek metni boş: " + k, v)
            if english_label(o.get("label")) and not o.get("sdTr") and SDTR_OK.get((f.get("id"), v)) != o.get("label"):
                add(warn, "sdtr", f, s, "İngilizce görünen seçenek adında Türkçe not (sdTr) yok: %s" % o.get("label"), v)
        sd = f.get("sd")
        if m in BOX_MENUS and not sd:
            add(err, "kutu", f, s, "sade kutusu (Basitçe / Emin değilseniz / Kim karar verir?) yok")
        if sd:
            if not (sd.get("s") or "").strip() or not (sd.get("u") or "").strip() or sd.get("w") not in WHO:
                add(err, "kutu", f, s, "sade kutusu eksik: s / u boş ya da w geçersiz (%r)" % sd.get("w"))
            for k in ("s", "u"):
                if len(sd.get(k) or "") > LONG[k]:
                    add(warn, "uzun", f, s, "sade kutusu %s %d karakter (> %d)" % (k, len(sd[k]), LONG[k]))
            rec = [str(o.get("label", "")).replace("(önerilen)", "").strip() for o in opts if "(önerilen)" in str(o.get("label", ""))]
            u = (sd.get("u") or "").lower()
            cut = lambda r: re.split(r":| \(| / ", r)[0].strip()
            if rec and u and not any(r and (r.lower() in u or cut(r).lower() in u) for r in rec):
                add(warn, "oneri", f, s, "«Emin değilseniz» önerilen seçeneği anmıyor: " + " / ".join(rec))

    # </script ve <!-- : önce ham metinde ara (hızlı), bulunursa yolu göster
    low = raw.lower()
    if any(b in low for b in BAD):
        for p, v in walk(d):
            lv = v.lower()
            for b in BAD:
                if b in lv:
                    m = re.match(r"fields\[(\d+)\]", p)
                    f = (d.get("fields") or [])[int(m.group(1))] if m else None
                    yer = "DATA › " + (f"{menu_of(S[f['section']])} › {f.get('label', '')} ({f.get('id')})" if f and f.get("section") in S else p)
                    err.append({"tur": "html", "yer": yer, "id": p, "neden": "metinde %s var" % b})

    G = d.get("glossary") or []
    seen, alias = set(), set()
    for g in G:
        gid = g.get("id")
        if not gid or gid in seen or not (g.get("t") or "").strip() or not (g.get("d") or "").strip():
            err.append({"tur": "sozluk", "yer": "Terimler Sözlüğü", "id": str(gid), "neden": "kimlik boş / tekrar ya da ad / tanım boş"})
        seen.add(gid)
        for a in [g.get("t") or ""] + list(g.get("a") or []):
            alias.add(a.rstrip("~").strip().lower())

    cand = Counter()
    for f in d.get("fields") or []:
        for k in FK:
            for a in re.findall(r"\b[A-Z][A-Z0-9]{1,5}\b", f.get(k) or ""):
                if a.lower() not in alias and a not in ACR_SKIP and not a.isdigit():
                    cand[a] += 1
    return {"hata": err, "uyari": warn, "bilgi": {"aday": cand.most_common()},
            "ozet": {"karar": len(d.get("fields") or []), "kutulu": sum(1 for f in d.get("fields") or [] if f.get("sd")),
                     "terim": len(G), "hata": len(err), "uyari": len(warn), "aday": len(cand)}}


def report(r, mx=40):
    out = []
    o = r["ozet"]
    out.append("Sade dil denetimi: %d hata, %d uyarı · %d karar, %d sade kutulu, %d terim · sözlük adayı %d kısaltma"
               % (o["hata"], o["uyari"], o["karar"], o["kutulu"], o["terim"], o["aday"]))
    for name, L in (("HATA", r["hata"]), ("UYARI", r["uyari"])):
        if not L:
            continue
        c = Counter(x["tur"] for x in L)
        out.append("%s (%s):" % (name, ", ".join("%s %d" % kv for kv in sorted(c.items()))))
        for x in (L if not mx else L[:mx]):
            out.append("  [%s] %s (%s): %s" % (x["tur"], x["yer"], x["id"], x["neden"]))
        if mx and len(L) > mx:
            out.append("  … %d satır daha (--max 0 ile hepsi)" % (len(L) - mx))
    if r["bilgi"]["aday"]:
        out.append("BİLGİ — sözlükte olmayan kısaltmalar (geçiş sayısı): " + ", ".join("%s %d" % kv for kv in r["bilgi"]["aday"][:25]))
    return "\n".join(out)


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    mx = 40
    if "--max" in argv:
        k = argv.index("--max")
        mx = int(argv[k + 1])
        args = [a for a in args if a != argv[k + 1]]
    path = args[0] if args else os.path.join(ROOT, "web-proje-gelistirme.html")
    try:
        r = audit(path)
    except Exception as e:
        print("HATA (denetle.py): %s" % e, file=sys.stderr)
        return 2
    if "--json" in argv:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        print(report(r, mx))
    return 1 if r["hata"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
