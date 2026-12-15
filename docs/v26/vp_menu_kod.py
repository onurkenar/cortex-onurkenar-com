#!/usr/bin/env python3
"""Yıllık İçerik & Reklam Planı menüsü — gruplar, kod yamaları (2026-12-15; veri tarafı vp_menu_ekle.py, yapı google_menu_kod.py'nin eşi).

- vpRuleGroups (YILLIK PLAN kuralları, Claude / pazarlama promptu, plan dosyası) S sırasına (KIND) bağlanır: menüdeki
  navAfter (Ortaklık ve Tavsiye Programı → Mevcut Müşteri ve Sadakat Planı'nın arkası) kural / prompt sırasını değiştirmez.
- Bölüm başlığının üst satırı ve sol menü grubunun aria-label'ı "Yıllık Plan · <grup>" (gruplar menü adını taşımadığı için).
- Yapılacaklar'da grup başlıkları (GRP) ve menü sırası (NAVS); alan dashboard açıklaması gruplara göre.
Ana betik yalnız HTML'de (vpRuleGroups ayrıca kaynağı v26-dataplan-core.js'te); v26 blokları hem kaynakta hem HTML'de aynı
metinle yamanır. Tekrar çalıştırılırsa yeni metin zaten varsa o madde atlanır. google_menu_kod.py'den SONRA çalıştırın.
Kullanım: python3 -I docs/v26/vp_menu_kod.py web-proje-gelistirme.html
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = []  # (kaynak dosya ya da None, eski, yeni, beklenen sayı)


def add(src, old, new, n=1):
    P.append((src, old, new, n))


# ---- ana betik ----
add("v26-dataplan-core.js", 'function vpRuleGroups(){return areaS("dataplan")', 'function vpRuleGroups(){return S.filter(s=>KIND(s)==="dataplan")')
add(None, 'AREA(s)==="google"?"Google · ":"")+(GRP(s)||"Proje yapılandırması")', 'AREA(s)==="google"?"Google · ":AREA(s)==="dataplan"?"Yıllık Plan · ":"")+(GRP(s)||"Proje yapılandırması")')
add(None, 'g.a==="google"?"Google · ":"")+g.t)', 'g.a==="google"?"Google · ":g.a==="dataplan"?"Yıllık Plan · ":"")+g.t)')

# ---- v26 blokları (kaynak + HTML) ----
add("v26-todo.js", '(a==="audit"||a==="meta"||a==="google")?GRP(s):"");', '(a==="audit"||a==="meta"||a==="google"||a==="dataplan")?GRP(s):"");')
add("v26-todo.js", ' /* 2026-12-15: 5. Google ve 6. Meta menü sırası (NAVS) */ if((by.meta||by.google)&&typeof NAVS==="function"){',
    ' /* 2026-12-15: Google, Meta ve Yıllık plan menü sırası (NAVS) */ if((by.meta||by.google||by.dataplan)&&typeof NAVS==="function"){')
add("v26-todo.js", '["google","meta"].forEach(a=>{if(!by[a])return;', '["google","meta","dataplan"].forEach(a=>{if(!by[a])return;')
add("v26-area-dash.js", 'dataplan:"Yıllık içerik ve reklam planı: geçmiş 16 ayın Search Console, GA4 ve Google Ads verisiyle satın alma niyetli kelime fırsatları, rakip içerik açığı, haftalık ve aylık blog / sosyal medya planı, Meta ve Google reklam planı; seçimlerden uygulama promptları üretilir.",',
    'dataplan:"Yıllık içerik ve reklam planı: kapsam, hedefler ve kampanya takvimi; geçmiş 16 ayın Search Console, GA4 ve Google Ads verisiyle satın alma niyetli kelime fırsatları ve rakip içerik açığı; içerik ve bağlantı planı; reklam kanalları ve kreatif üretimi; müşteri, sadakat ve tavsiye; bütçe, bölge ve dil; artış ve açılış sayfası testleri; marka bilinirliği; takip, onay, riskler ve uygulama promptları.",')

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "web-proje-gelistirme.html"
    html = open(path, encoding="utf-8").read()
    i = html.index("const DATA=")
    j = html.index("\n", i)
    head, data, tail = html[:i], html[i:j], html[j:]
    srcs = {}
    done = skip = 0
    for src, old, new, n in P:
        rest = head + tail
        if new in rest and (old not in new or rest.count(new) == n):
            skip += 1
            continue
        c = rest.count(old)
        assert c == n, f"HTML: {c} ≠ {n}: {old[:90]}"
        assert old not in data
        if old in head:
            assert head.count(old) == n
            head = head.replace(old, new)
        else:
            assert tail.count(old) == n
            tail = tail.replace(old, new)
        for sf in ([src] if isinstance(src, str) else list(src or ())):
            sp = os.path.join(HERE, sf)
            t = srcs.get(sp) or open(sp, encoding="utf-8").read()
            if new in t and (old not in new or t.count(new) == (n if isinstance(src, str) else 1)):
                continue
            k = n if isinstance(src, str) else 1
            assert t.count(old) == k, f"{sf}: {t.count(old)} ≠ {k}: {old[:90]}"
            srcs[sp] = t.replace(old, new)
        done += 1
    for sp, t in srcs.items():
        open(sp, "w", encoding="utf-8").write(t)
    open(path, "w", encoding="utf-8").write(head + data + tail)
    print(f"uygulandı: {done}, zaten uygulanmış: {skip}, kaynak dosya: {len(srcs)}")


if __name__ == "__main__":
    main()
