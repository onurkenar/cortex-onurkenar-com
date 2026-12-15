#!/usr/bin/env python3
"""Yıllık plan › Bağlantı ve Dijital PR Planı › "Bağlantı Kuralları" (vp_link_rules) → "Bağlantı Kazanımı Kuralları"
(2026-12-15, proje geneli çakışma taraması Tablo 2 › 1: Pazarlama › Sosyal Medya › "Bağlantı Kuralı" (mk_links, paylaşımlarda
UTM'li site bağlantısı) ile adı neredeyse aynıydı, anlamı farklı).

Yalnız ad: label, en ve bölüm açıklamasındaki ifade. Karar kimliği, seçenek değerleri, kural metni ("Bağlantı kazanımında:
{labels}."), menü / grup / sıra ve kayıtlı seçimler değişmez.
HTML'de yalnız DATA satırına dokunur; kaynakları (docs/veri-plan/veri-plan.json, kaynak.py) da aynı biçimde yamar
(--yalniz-html ile atlanır). Tekrar çalıştırılırsa uygulanmış madde atlanır.
Kullanım: python3 -I docs/veri-plan/baglanti_ad_ekle.py web-proje-gelistirme.html [--undo] [--yalniz-html]
"""
import json, os, sys

PAIRS = [
    ("Bağlantı Kuralları", "Bağlantı Kazanımı Kuralları"),
    ("Link Rules", "Link Acquisition Rules"),
    ("aylık ve yıllık hedefler, Google bağlantı kuralları, takip ve bütçe",
     "aylık ve yıllık hedefler, bağlantı kazanımı kuralları (Google bağlantı spam politikası ve örtülü reklam), takip ve bütçe"),
]
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = [os.path.join(HERE, "veri-plan.json"), os.path.join(HERE, "kaynak.py")]


def patch(text, undo, where):
    n = 0
    for old, new in PAIRS:
        a, b = (new, old) if undo else (old, new)
        if text.count(b) == 1 and text.count(a) == 0:
            continue  # zaten uygulanmış
        assert text.count(a) == 1, f"{where}: {text.count(a)} ≠ 1: {a}"
        text = text.replace(a, b)
        n += 1
    return text, n


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    undo = "--undo" in sys.argv
    path = args[0] if args else "web-proje-gelistirme.html"
    html = open(path, encoding="utf-8").read()
    i = html.index("const DATA=")
    j = html.index("\n", i)
    data, n = patch(html[i:j], undo, "DATA")
    k = len("const DATA=")
    obj, end = json.JSONDecoder().raw_decode(data[k:])
    assert json.dumps(obj, ensure_ascii=False) == data[k:k + end], "DATA serileştirmesi birebir değil"
    f = next(x for x in obj["fields"] if x["id"] == "vp_link_rules")
    assert f["label"] == (PAIRS[0][0] if undo else PAIRS[0][1])
    open(path, "w", encoding="utf-8").write(html[:i] + data + html[j:])
    msg = [f"DATA: {n}"]
    if "--yalniz-html" not in sys.argv:
        for sp in SOURCES:
            t, m = patch(open(sp, encoding="utf-8").read(), undo, os.path.basename(sp))
            if sp.endswith(".json"):
                json.loads(t)
            else:
                compile(t, sp, "exec")
            open(sp, "w", encoding="utf-8").write(t)
            msg.append(f"{os.path.basename(sp)}: {m}")
    print(("geri alındı" if undo else "uygulandı") + " — " + ", ".join(msg))


if __name__ == "__main__":
    main()
