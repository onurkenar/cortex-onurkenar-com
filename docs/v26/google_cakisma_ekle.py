#!/usr/bin/env python3
"""Google kararları ↔ başka menülerdeki kararlar — çakışma bağlantıları (2026-12-15, kullanıcı isteği: proje geneli çakışma
taraması, Tablo 1 › 1, 4, 5; "Pazar yeri mağazaları kategorisi" oturumunun görev metni). Düzen katmanının (2026-12-03)
yöntemi: kararlar silinmez / taşınmaz, menü, grup ve sıra değişmez; yalnız bağlantı (OV_REL), uyarı (conflicts → GR_EXTRA) ve öneri.

1) docs/v26/v26-overlap.js (kaynak) — OV_REL'e üç çift, conflicts()'e 10–12. maddeler; HTML'deki <script id="v26-overlap"> bloğu
   kaynaktan yerinde yenilenir (duzen_ekle.py'nin JS adımıyla aynı; DATA adımı çalıştırılmaz — zincirin ortasındadır).
2) gg_cm_mode'a öneri: consent_mode "Google Consent Mode v2" → temel / gelişmiş, "Yok" → "Google etiketi kullanılmayacak"
   (docs/google/kaynak.py + google.json + DATA; google_ekle.py yeniden çalışınca aynısını üretir).
Tekrar çalıştırılabilir: uygulanmış madde atlanır. Kullanım: python3 -I docs/v26/google_cakisma_ekle.py <html> [overlap.js yolu]
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
REC = {"field": "consent_mode", "map": {"Google Consent Mode v2": ["basic", "advanced"], "None": ["none"]}}

JS_EDITS = [
    ('   Kaynak docs/v26/v26-overlap.js → docs/v26/duzen_ekle.py */',
     '   2026-12-15 (proje geneli çakışma taraması, Tablo 1 › 1, 4, 5): Onay Modu (consent_mode ↔ gg_cm_mode), dönüşüm olayları\n'
     '   (mk_conversions kaynak ↔ gg_ga4_events; tek “Eksik bilgi” uyarısı) ve Google İşletme Profili (gbp ↔ gg_services / gg_gbp_settings) —\n'
     '   docs/v26/google_cakisma_ekle.py.\n'
     '   Kaynak docs/v26/v26-overlap.js → docs/v26/duzen_ekle.py */'),
    (' ["commit_standard","commit_scopes","Commit mesaj biçimi"],\n',
     ' ["commit_standard","commit_scopes","Commit mesaj biçimi"],\n'
     ' ["consent_mode","gg_cm_mode","Onay Modu (Consent Mode)"],["mk_conversions","gg_ga4_events","Dönüşüm olayları ve GA4 olayları"],["gbp","gg_gbp_settings","Google İşletme Profili"],\n'),
    (' return W}\n(window.GR_EXTRA=window.GR_EXTRA||[]).push(conflicts);',
     ' // 10. Onay Modu: KVKK › Onay Modu (üst karar) ↔ Google › Onay Modu Türü (ayrıntı). Temel / gelişmiş seçilince üst karar\n'
     ' //  zaten türetmeyle (derive) v2 olur; türetme haritasında “none” yok, üst karar eski v2 değerinde kalabilir — o durum uyarılır.\n'
     ' if(on("consent_mode")&&on("gg_cm_mode")&&st("consent_mode")==="Google Consent Mode v2"&&st("gg_cm_mode")==="none")\n'
     '  pair("consent_mode","gg_cm_mode",C,"Onay Modu kararı çelişiyor","KVKK, Çerez ve Açık Rıza Yönetimi › Onay Modu “Google Consent Mode v2”, ama Google › Onay Modu Türü “Google etiketi kullanılmayacak”. Google etiketi yoksa üst kararı “Yok” ya da “Projeye özel çözüm” yapın; varsa temel ya da gelişmiş modu seçin.");\n'
     ' // 11. Dönüşüm olayları (kaynak Pazarlama › Dönüşüm Olayları) ↔ GA4 olayları — tek uyarı, sayacı bir artırır\n'
     ' if(on("mk_conversions")&&on("gg_ga4_events")){const M={form:["lead"],phone:["call"],whatsapp:["whatsapp"],email:["email"],download:["download"],purchase:["ecommerce"],event_register:["event_register","signup"]};\n'
     '  let miss=arr("mk_conversions").filter(v=>M[v]&&!M[v].some(x=>has("gg_ga4_events",x)));\n'
     '  if(miss.length)W.push({id:"gg_ga4_events",flag:"mk_conversions",k:"Eksik bilgi",t:"GA4\'te karşılığı olmayan dönüşüm olayı",m:"Pazarlama › Dönüşüm Olayları\'nda seçili "+miss.map(v=>"“"+lb("mk_conversions",v)+"”").join(", ")+" Google › GA4 › Ölçülecek Olaylar ve Anahtar Etkinlikler\'de yok; bu dönüşümler GA4\'te ölçülmez. “Öneriyi uygula” eksikleri ekler."})}\n'
     ' // 12. Google İşletme Profili: SEO › Yerel SEO ↔ Google › Kurulacak Google Servisleri\n'
     ' if(FI.gbp&&shown(FI.gbp)&&st("gbp")===false&&on("gg_services")&&has("gg_services","gbp"))pair("gbp","gg_services",C,"İşletme Profili kararı çelişiyor","Yerel SEO › Google Business Profile “Hayır”, ama Google › Kurulacak Google Servisleri\'nde Google İşletme Profili seçili (İşletme Profili Asgari Ayarları da bu yüzden açık). Profil açılacaksa Yerel SEO kararını “Evet” yapın; açılmayacaksa Google servislerinden çıkarın.");\n'
     ' return W}\n(window.GR_EXTRA=window.GR_EXTRA||[]).push(conflicts);'),
]


def edit_js(path):
    t = open(path, encoding="utf-8").read()
    n = 0
    for old, new in JS_EDITS:
        if new in t:
            continue
        assert t.count(old) == 1, f"v26-overlap.js: {t.count(old)} ≠ 1: {old[:70]}"
        t = t.replace(old, new)
        n += 1
    if n:
        open(path, "w", encoding="utf-8").write(t)
    return t.strip(), n


def edit_sources():
    n = 0
    kp = os.path.join(ROOT, "docs/google/kaynak.py")
    t = open(kp, encoding="utf-8").read()
    old = '{"id": "gg_cm_mode", "label": "Onay Modu Türü", "en": "Consent Mode Type", "type": "select", "showIf": SV("gtm", "ga4", "ads"),\n'
    new = old + '  "recommend": ' + json.dumps(REC, ensure_ascii=False) + ',\n'
    if new not in t:
        assert t.count(old) == 1
        open(kp, "w", encoding="utf-8").write(t.replace(old, new))
        n += 1
    jp = os.path.join(ROOT, "docs/google/google.json")
    raw = open(jp, encoding="utf-8").read()
    d = json.loads(raw)
    assert json.dumps(d, ensure_ascii=False, indent=1) == raw

    def walk(o):
        if isinstance(o, dict):
            if o.get("id") == "gg_cm_mode" and "showIf" in o:
                yield o
            for v in o.values():
                yield from walk(v)
        elif isinstance(o, list):
            for v in o:
                yield from walk(v)
    L = list(walk(d))
    assert len(L) == 1
    f = L[0]
    if f.get("recommend") != REC:
        assert "recommend" not in f
        items = list(f.items())
        k = [x for x, _ in items].index("showIf") + 1
        f.clear()
        f.update(items[:k] + [("recommend", REC)] + items[k:])
        open(jp, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1))
        n += 1
    return n


def main():
    hp = sys.argv[1]
    jsp = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "v26-overlap.js")
    js, nj = edit_js(jsp)
    assert "</script" not in js.lower() and "<!--" not in js
    ns = edit_sources() if len(sys.argv) <= 2 else 0
    h = open(hp, encoding="utf-8").read()
    i = h.index("const DATA=") + len("const DATA=")
    D, end = json.JSONDecoder().raw_decode(h, i)
    assert json.dumps(D, ensure_ascii=False) == h[i:end]
    f = [x for x in D["fields"] if x["id"] == "gg_cm_mode"][0]
    nd = 0
    if f.get("recommend") != REC:
        assert "recommend" not in f
        items = list(f.items())
        k = [x for x, _ in items].index("showIf") + 1
        f.clear()
        f.update(items[:k] + [("recommend", REC)] + items[k:])
        nd = 1
    assert any(o["value"] == "Google Consent Mode v2" for o in [x for x in D["fields"] if x["id"] == "consent_mode"][0]["options"])
    new = json.dumps(D, ensure_ascii=False)
    assert "</script" not in new.lower() and "<!--" not in new
    h = h[:i] + new + h[end:]
    pat = re.compile(r'<script id="v26-overlap">\n.*?\n</script>', re.S)
    assert len(pat.findall(h)) == 1, "v26-overlap bloğu yok"
    h = pat.sub(lambda m: '<script id="v26-overlap">\n' + js + '\n</script>', h)
    open(hp, "w", encoding="utf-8").write(h)
    print(f"v26-overlap.js: {nj} yama, kaynak: {ns}, DATA: {nd}, blok yenilendi")


if __name__ == "__main__":
    main()
