#!/usr/bin/env python3
"""10. Satış menüsü — ad ve gruplar, kod yamaları (2026-12-15; veri tarafı sal_menu_ekle.py, yapı vp_menu_kod.py'nin eşi).

- Menü adı "Satış İstihbaratı" → "Satış": modül şeridi, çekmece düğmesi, alan etiketleri (AREA_LB, dashboard, Yapılacaklar,
  Adım Adım Kılavuz, Dışa Aktar), Proje Kuralları başlığı, Claude / pazarlama promptu başlığı "SATIŞ", talimat fazı "Satış",
  başka menülerdeki menü yolları ("Satış › …"), Dokümantasyon paragrafı.
- salRuleGroups S sırasına (KIND) bağlanır: menüdeki navAfter (Potansiyel Müşteri Adayları → Soğuk Erişim Dizileri'nin arkası)
  kural / prompt sırasını değiştirmez.
- Bölüm başlığının üst satırı ve sol menü grubunun aria-label'ı "Satış · <grup>"; Yapılacaklar'da grup başlıkları (GRP) ve NAVS
  sırası; alan dashboard açıklaması gruplara göre.
HTML'de beklenen sayıda geçmeyen eski metin hatadır; kaynak dosyada yalnız geçiyorsa değiştirilir (bazı v26 kaynakları HTML'deki
bloktan geride). Tekrar çalıştırılırsa yeni metin zaten varsa o madde atlanır. sal_menu_ekle.py ile birlikte; diğer menü
kod betiklerinden SONRA çalıştırın.
Kullanım: python3 -I docs/v26/sal_menu_kod.py web-proje-gelistirme.html
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = []  # (kaynak dosyalar, eski, yeni, HTML'de beklenen sayı)


def add(srcs, old, new, n=1):
    P.append((srcs, old, new, n))


GRPS = "Hedef Müşteri & Segmentler, Satış İstihbaratı, Kitleye Özel Satış Kanalları, Pazar Yerleri, İlan ve Hizmet Portalları, Freelancer Platformları, Online Eğitim Platformları, Özel Ders ve Mentorluk, İşe Alım Platformları, Satış Operasyonu, Satış Destek & Firma Profilleri"
# ---- ana betik ----
add((), 'ca==="sales"?"Satış İstihbaratı":', 'ca==="sales"?"Satış":')
add((), '<h2 class="areaHead">Satış İstihbaratı</h2>', '<h2 class="areaHead">Satış</h2>')
add((), 'g.a==="dataplan"?"Yıllık Plan · ":', 'g.a==="dataplan"?"Yıllık Plan · ":g.a==="sales"?"Satış · ":')
add((), 'AREA(s)==="dataplan"?"Yıllık Plan · ":', 'AREA(s)==="dataplan"?"Yıllık Plan · ":AREA(s)==="sales"?"Satış · ":')
add(("v26-salesmenu-core.js",), 'function salRuleGroups(){return areaS("sales")', 'function salRuleGroups(){return S.filter(s=>KIND(s)==="sales")')
add(("v26-salesmenu-core.js",), '"\\n\\nSATIŞ İSTİHBARATI VE DIŞA DÖNÜK SATIŞ\\n"', '"\\n\\nSATIŞ\\n"')
add(("v26-area-dash.js",), 'sales:"Satış İstihbaratı",linkedin', 'sales:"Satış",linkedin', 2)
# ---- Dokümantasyon ----
add((), '<p><b>Satış İstihbaratı</b> (modül şeridinde 10. menü) dışa dönük B2B satışı bir arada tutar:',
    '<p><b>Satış</b> (modül şeridinde; kararlar on bir grupta: ' + GRPS + ') dışa dönük satışı bir arada tutar:')
add((), 'Kararlar Proje Kuralları’nda <b>Satış İstihbaratı</b> başlığı altında', 'Kararlar Proje Kuralları’nda <b>Satış</b> başlığı altında')
add((), '“SATIŞ İSTİHBARATI VE DIŞA DÖNÜK SATIŞ” bölümünde', '“SATIŞ” bölümünde')
add((), '“Satış istihbaratı ve dışa dönük satış” fazında', '“Satış” fazında')
# ---- v26 blokları (kaynak + HTML) ----
add(("v26.js",), '["sales","Satış İstihbaratı","goArea(\'sales\')"]', '["sales","Satış","goArea(\'sales\')"]')
add(("v26.js",), 'mod("Satış İstihbaratı",', 'mod("Satış",')
add(("v26.js",), '"Satış İstihbaratı\'nı aç"', '"Satış\'ı aç"')
add(("v26.js", "v26-downloads.js", "v26-todo.js"), '["sales","Satış İstihbaratı"]', '["sales","Satış"]', 3)
add(("v26-prompt-md.js",), 't:"Satış istihbaratı ve dışa dönük satış"', 't:"Satış"')
add(("v26-nav-numbers.js",), '10 Satış İstihbaratı, 11 LinkedIn', '10 Satış, 11 LinkedIn')
add(("v26-downloads.js",), 'Rakipler, Satış İstihbaratı, LinkedIn', 'Rakipler, Satış, LinkedIn')
add(("v26-downloads.js",), 'd:"Satış İstihbaratı kararları:', 'd:"Satış kararları:')
add(("v26-downloads.js",), 'areaRow(["sales"],"Satış İstihbaratı")', 'areaRow(["sales"],"Satış")')
add(("v26-todo.js", "v26-guide.js"), 'sh:"Satış İstihbaratı"', 'sh:"Satış"')
add(("v26-todo.js", "v26-guide.js"), '"Satış İstihbaratı kararları",cnt(', '"Satış kararları",cnt(')
add(("v26-todo.js", "v26-guide.js"), 'sales:["11","Satış İstihbaratı"]', 'sales:["11","Satış"]')
add(("v26-todo.js",), '(a==="audit"||a==="meta"||a==="google"||a==="dataplan")?GRP(s):"");',
    '(a==="audit"||a==="meta"||a==="google"||a==="dataplan"||a==="sales")?GRP(s):"");')
add(("v26-todo.js",), 'if((by.meta||by.google||by.dataplan)&&typeof NAVS==="function"){', 'if((by.meta||by.google||by.dataplan||by.sales)&&typeof NAVS==="function"){')
add(("v26-todo.js",), '["google","meta","dataplan"].forEach(a=>{if(!by[a])return;', '["google","meta","dataplan","sales"].forEach(a=>{if(!by[a])return;')
add(("v26-rivals.js",), '"Hedef hesap (Satış İstihbaratı)"', '"Hedef hesap (Satış)"')
add(("v26-rivals.js",), 'kişisel veri kuralları Satış İstihbaratı › Aday', 'kişisel veri kuralları Satış › Aday')
add(("v26-salesmenu.js",), '"➜  Satış İstihbaratı"', '"➜  Satış"')
add(("v26-salesmenu.js",), 'Pazarlama promptuna SATIŞ İSTİHBARATI VE DIŞA DÖNÜK SATIŞ eklenir.', 'Pazarlama promptuna SATIŞ eklenir.')
add(("v26-sales.js",), 'Kaynak: 10. Satış İstihbaratı kararları.', 'Kaynak: Satış kararları.')
add(("v26-sales.js",), 'let W=[],t="Satış İstihbaratı";', 'let W=[],t="Satış";')
add(("v26-linkedin.js",), '"Uygun müşteri profili (Satış İstihbaratı)"', '"Uygun müşteri profili (Satış)"')
add(("v26-dataplan.js",), '10. Satış İstihbaratı › Öncelik Puanı Kuralı', 'Satış › Öncelik Puanı Kuralı')
add(("v26-linkedin-related.js",), 't:"Satış İstihbaratı › Sales Navigator', 't:"Satış › Sales Navigator')
add(("v26-linkedin-related.js",), "Satış İstihbaratı'nda.\"", "Satış menüsünde.\"")
add(("v26-ai-related.js",), 'Pazarlama ve Satış İstihbaratı › Yapay zekâ', 'Pazarlama ve Satış › Yapay zekâ')
add(("v26-area-dash.js",), ' sales:"İdeal müşteri profili ve hedef hesaplar, satın alma sinyalleri, aday bulma araçları ve soğuk erişim kuralları, veri zenginleştirme ve doğrulama, soğuk erişim dizileri ve ölçüm, potansiyel müşteri adayları ve firmanın şirket / dizin profilleri."',
    ' sales:"Hedef kitleler ve ideal müşteri profili; satın alma sinyalleri, aday bulma araçları ve veri zenginleştirme; tüketici, kamu, bayi ve bağışçı satışı; pazar yeri mağazaları (Trendyol, Hepsiburada, Amazon …) ile ilan ve hizmet portalları; soğuk erişim dizileri ve potansiyel müşteri adayları; satış oyun kitabı ve firmanın şirket / dizin profilleri."')


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "web-proje-gelistirme.html"
    html = open(path, encoding="utf-8").read()
    i = html.index("const DATA=")
    j = html.index("\n", i)
    head, data, tail = html[:i], html[i:j], html[j:]
    srcs = {}
    done = skip = 0
    for files, old, new, n in P:
        rest = head + tail
        if new in rest and old not in rest.replace(new, ""):
            skip += 1
        else:
            c = rest.count(old)
            assert c == n, f"HTML: {c} ≠ {n}: {old[:90]}"
            head, tail = head.replace(old, new), tail.replace(old, new)
            done += 1
        for sf in files:
            sp = os.path.join(HERE, sf)
            t = srcs.get(sp) or open(sp, encoding="utf-8").read()
            if old in t.replace(new, ""):
                srcs[sp] = t.replace(old, new)
    for sp, t in srcs.items():
        open(sp, "w", encoding="utf-8").write(t)
    open(path, "w", encoding="utf-8").write(head + data + tail)
    print(f"uygulandı: {done}, zaten uygulanmış: {skip}, kaynak dosya: {len(srcs)}")


if __name__ == "__main__":
    main()
