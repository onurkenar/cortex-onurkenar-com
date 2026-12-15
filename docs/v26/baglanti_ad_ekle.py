#!/usr/bin/env python3
"""mk_links kararının adını netleştirir (2026-12-15, çakışma taraması Tablo 2 › 1).

"Bağlantı Kuralı" (mk_links, Pazarlama › Sosyal Medya) ile Yıllık Plan'daki
"Bağlantı Kuralları" (vp_link_rules, bağlantı kazanımı) adları neredeyse aynıydı.
mk_links → "Paylaşımlarda Site Bağlantısı" (en: "Site Link in Posts"); kural metninin
başı da aynı adla başlar. Karar kimliği, seçenekler, menü, grup ve sıra değişmez.

Kullanım:
  python3 -I docs/v26/baglanti_ad_ekle.py <html>          # uygula (tekrar çalıştırılabilir)
  python3 -I docs/v26/baglanti_ad_ekle.py <html> --undo   # geri al
"""
import json
import sys

FID = "mk_links"
OLD = {"label": "Bağlantı Kuralı", "en": "Link Policy", "rule_head": "Bağlantı kuralı: {label}."}
NEW = {"label": "Paylaşımlarda Site Bağlantısı", "en": "Site Link in Posts",
       "rule_head": "Paylaşımlarda site bağlantısı: {label}."}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path, undo = sys.argv[1], "--undo" in sys.argv[2:]
    src, dst = (NEW, OLD) if undo else (OLD, NEW)
    s = open(path, encoding="utf-8").read()
    key = "const DATA="
    assert s.count(key) == 1, "DATA satırı tek değil"
    i = s.index(key) + len(key)
    data, end = json.JSONDecoder().raw_decode(s, i)
    assert json.dumps(data, ensure_ascii=False) == s[i:end], "serileştirme özgünle aynı değil"
    fs = [f for f in data["fields"] if f.get("id") == FID]
    assert len(fs) == 1, FID + " bulunamadı"
    f = fs[0]
    if f["label"] == dst["label"] and f["en"] == dst["en"] and f["rule"].startswith(dst["rule_head"]):
        print("zaten " + ("geri alınmış" if undo else "uygulanmış") + "; değişiklik yok")
        return
    assert f["label"] == src["label"], "beklenmeyen ad: " + f["label"]
    assert f["en"] == src["en"], "beklenmeyen en: " + f["en"]
    assert f["rule"].startswith(src["rule_head"]), "beklenmeyen kural başı: " + f["rule"][:60]
    f["label"], f["en"] = dst["label"], dst["en"]
    f["rule"] = dst["rule_head"] + f["rule"][len(src["rule_head"]):]
    out = json.dumps(data, ensure_ascii=False)
    for bad in ("</script", "<!--"):
        assert bad not in out, bad + " DATA'da"
    open(path, "w", encoding="utf-8").write(s[:i] + out + s[end:])
    print(("geri alındı" if undo else "uygulandı") + ": " + FID + " → " + dst["label"])


if __name__ == "__main__":
    main()
