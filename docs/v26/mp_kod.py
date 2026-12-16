#!/usr/bin/env python3
"""10. Satış › Pazar Yerleri — kod tarafı (2026-12-15; veri mp_ekle.py).

- <style id="v26-mp"> ve <script id="v26-mp"> (docs/v26/v26-mp.{css,js}) v26-mobile'dan önce; varsa yerinde yenilenir.
- Kaldırılan / değişen alan kimliklerinin koddaki karşılıkları (HTML'de beklenen sayıda; kaynakta geçiyorsa):
  satış oyun kitabı AUD_SEC (Pazar yeri kitlesi artık si_sellers'a bağlı değil), MCP önerisi (Amazon'da satış → aktif pazar yeri
  Amazon), Yapılacaklar (İleride değerlendirilecek → planlanan pazar yeri, 6 ayda bir), Satış dashboard açıklaması ve
  Dokümantasyon paragrafı (yedi grup).
Tekrar çalıştırılabilir. sal_menu_kod.py'den SONRA. Kullanım: python3 -I docs/v26/mp_kod.py web-proje-gelistirme.html
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = []


def add(srcs, old, new, n=1):
    P.append((srcs, old, new, n))


G5 = "Hedef Müşteri & Segmentler, Satış İstihbaratı, Kitleye Özel Satış Kanalları, Satış Operasyonu, Satış Destek & Firma Profilleri"
G7 = "Hedef Müşteri & Segmentler, Satış İstihbaratı, Kitleye Özel Satış Kanalları, Pazar Yerleri, İlan ve Hizmet Portalları, Satış Operasyonu, Satış Destek & Firma Profilleri"
add(("v26-sales.js",), 'AUD_SEC={b2c:"si_b2c",b2g:"si_b2g",channel:"si_channel",marketplace:"si_sellers",nonprofit:"si_donors"}',
    'AUD_SEC={b2c:"si_b2c",b2g:"si_b2g",channel:"si_channel",nonprofit:"si_donors"}')
add(("v26-mcp-rec.js",), '["mk_amz_sell",["yes"],["amazon-selling-partner"]]', '["si_mp_active",["amazon"],["amazon-selling-partner"]]')
add(("v26-todo.js",), '"mk_amz_sell|later":"6m"', '"si_mp_planned|amazon":"6m"')
add(("v26-todo.js",), '"mk_etsy_sell|later":"6m"', '"si_mp_planned|etsy":"6m","si_mp_planned|ebay":"6m"')
G11 = ("Hedef Müşteri & Segmentler, Satış İstihbaratı, Kitleye Özel Satış Kanalları, Pazar Yerleri, İlan ve Hizmet Portalları, Freelancer Platformları, "
       "Online Eğitim Platformları, Özel Ders ve Mentorluk, İşe Alım Platformları, Satış Operasyonu, Satış Destek & Firma Profilleri")
# 2026-12-16 platform kapı soruları (platform_kapi_ekle.py): yedi → on bir grup. Sıra önemli: önce yedi → on bir, sonra beş → on bir
# (eski HTML'de "beş" varsa ikinci girdi uygular, güncel HTML'de atlanır).
add(("sal_menu_kod.py",), "kararlar beş grupta: ' + GRPS + ')", "kararlar on bir grupta: ' + GRPS + ')")
add(("sal_menu_kod.py",), "kararlar yedi grupta: ' + GRPS + ')", "kararlar on bir grupta: ' + GRPS + ')")
add((), "kararlar yedi grupta: " + G7 + ")", "kararlar on bir grupta: " + G11 + ")")
add((), "kararlar beş grupta: " + G5 + ")", "kararlar on bir grupta: " + G11 + ")")
add(("sal_menu_kod.py",), 'GRPS = "' + G5 + '"', 'GRPS = "' + G11 + '"')
add(("sal_menu_kod.py",), 'GRPS = "' + G7 + '"', 'GRPS = "' + G11 + '"')
add(("v26-area-dash.js", "sal_menu_kod.py"), "tüketici, kamu, bayi, pazar yeri ve bağışçı satışı;",
    "tüketici, kamu, bayi ve bağışçı satışı; pazar yeri mağazaları (Trendyol, Hepsiburada, Amazon …) ile ilan ve hizmet portalları;")


def put(s, tag, idv, body, anchor):
    m = re.search(r'<%s id="%s">.*?</%s>\n' % (tag, idv, tag), s, flags=re.S)
    blk = '<%s id="%s">\n%s\n</%s>\n' % (tag, idv, body, tag)
    if m:
        return s[:m.start()] + blk + s[m.end():]
    assert s.count(anchor) == 1, anchor
    return s.replace(anchor, blk + anchor)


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
        if files == ("sal_menu_kod.py",):
            pass
        elif new in rest and old not in rest.replace(new, ""):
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
    js = open(os.path.join(HERE, "v26-mp.js"), encoding="utf-8").read().strip()
    css = open(os.path.join(HERE, "v26-mp.css"), encoding="utf-8").read().strip()
    for t in (js, css):
        assert "</script" not in t.lower() and "<!--" not in t
    tail = put(tail, "style", "v26-mp", css, '<style id="v26-mobile">') if '<style id="v26-mobile">' in tail else tail
    head = put(head, "style", "v26-mp", css, '<style id="v26-mobile">') if '<style id="v26-mobile">' in head else head
    tail = put(tail, "script", "v26-mp", js, '<script id="v26-mobile">')
    for sp, t in srcs.items():
        open(sp, "w", encoding="utf-8").write(t)
    open(path, "w", encoding="utf-8").write(head + data + tail)
    print(f"uygulandı: {done}, zaten uygulanmış: {skip}, kaynak dosya: {len(srcs)}")


if __name__ == "__main__":
    main()
