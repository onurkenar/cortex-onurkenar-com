#!/usr/bin/env python3
"""11. LinkedIn › LinkedIn Sayfası — kod yamaları (2026-12-15; veri tarafı linkedin_sayfa_ekle.py).

11. LinkedIn artık yalnız reklamları değil şirket sayfasını da (ürün / hizmet sayfaları, çalışan paylaşımları) kapsar:
- Claude ve pazarlama promptundaki bölüm başlığı "LINKEDIN REKLAMLARI" → "LINKEDIN"; LN_HEAD şirket sayfasını da anar.
- Talimat dosyasındaki faz "LinkedIn reklamları" → "LinkedIn" (görev metni şirket sayfası ayarlarını da anar).
- LinkedIn prompt kartındaki kapı uyarısı, alan dashboard'u açıklaması, "Bu nedir?" çıktı listesi ve Dokümantasyon metni.
Ana betik ve Dokümantasyon yalnız HTML'de; v26 blokları hem kaynakta (docs/v26/*.js) hem HTML'de aynı metinle yamanır.
Tekrar çalıştırılırsa yeni metin zaten varsa o madde atlanır. docs/linkedin/arayuz_ekle.py yeniden çalıştırılırsa bunu da yeniden çalıştırın.
Kullanım: python3 -I docs/v26/linkedin_sayfa_kod.py web-proje-gelistirme.html
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = []  # (kaynak dosya ya da None, eski, yeni)


def add(src, old, new):
    P.append((src, old, new))


CORE = "v26-linkedin-core.js"
add(CORE, '"\\n\\nLINKEDIN REKLAMLARI\\n"', '"\\n\\nLINKEDIN\\n"')
add(CORE, 'var LN_HEAD="Aşağıdaki kurallar LinkedIn reklamlarının (',
    'var LN_HEAD="Aşağıdaki kurallar LinkedIn şirket sayfasının (ürün ve hizmet sayfaları, çalışan paylaşımları) ve LinkedIn reklamlarının (')
add(CORE, "Campaign Manager'da yapılacak ayarları, panele erişimin yoksa",
    "Campaign Manager'da ve LinkedIn sayfasının yönetici görünümünde yapılacak ayarları, panele erişimin yoksa")
add(None, 'out.push({t:"LinkedIn reklamları",a:"Sitede LinkedIn',
    'out.push({t:"LinkedIn",a:"LinkedIn şirket sayfasındaki ürün / hizmet sayfası ve çalışan paylaşımı ayarlarını kontrol listesi olarak vermek; sitede LinkedIn')
add("v26-linkedin.js", "Bu menünün kararları LinkedIn seçilince açılır.",
    "Bu menünün reklam kararları LinkedIn seçilince açılır (LinkedIn Sayfası kararları Pazarlama › Sosyal Medya › Mecralar'da LinkedIn seçilince açılır).")
add("v26-area-dash.js", 'linkedin:"LinkedIn reklamları: hesap ve erişim,',
    'linkedin:"LinkedIn şirket sayfası (ürün ve hizmet sayfaları, çalışan paylaşımları) ve LinkedIn reklamları: hesap ve erişim,')
add("v26-whatis.js", 'linkedin:"LinkedIn reklam kuralları, LinkedIn reklam promptu',
    'linkedin:"LinkedIn kuralları (şirket sayfası ve reklamlar), LinkedIn reklam promptu')
add(None, '“LINKEDIN REKLAMLARI” bölümünde ve talimat dosyasının “LinkedIn reklamları” fazında',
    '“LINKEDIN” bölümünde ve talimat dosyasının “LinkedIn” fazında')
add(None, 'LinkedIn reklamlarını bir arada tutar: hesap ve erişim',
    'LinkedIn şirket sayfasını ve reklamlarını bir arada tutar: şirket sayfası (ürün ve hizmet sayfaları, çalışan paylaşımları), hesap ve erişim')


def patch(text, old, new, where):
    if text.count(new) and not text.count(old):
        return text, False
    assert text.count(old) == 1, f"{where}: eski metin {text.count(old)} kez: {old[:70]}"
    return text.replace(old, new), True


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "web-proje-gelistirme.html"
    h = open(path, encoding="utf-8").read()
    i = h.index("const DATA=")
    j = h.index("\n", i)
    head, data, tail = h[:i], h[i:j], h[j:]
    rest = head + "\0DATA\0" + tail
    srcs, n = {}, 0
    for src, old, new in P:
        assert "</script" not in new.lower() and "<!--" not in new
        rest, ch = patch(rest, old, new, "HTML")
        n += ch
        if src:
            sp = os.path.join(HERE, src)
            srcs.setdefault(sp, open(sp, encoding="utf-8").read())
            srcs[sp], _ = patch(srcs[sp], old, new, src)
    a, b = rest.split("\0DATA\0")
    open(path, "w", encoding="utf-8").write(a + data + b)
    for sp, t in srcs.items():
        open(sp, "w", encoding="utf-8").write(t)
    print(f"linkedin_sayfa_kod: {n} yeni yama, {len(P) - n} zaten uygulanmış")


if __name__ == "__main__":
    main()
