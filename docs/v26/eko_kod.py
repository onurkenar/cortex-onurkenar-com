#!/usr/bin/env python3
"""10. Satış — Kurumsal Ekosistem Kaynakları ve sicil takibi (2026-12-16), KOD tarafı. Veri: docs/v26/eko_ekle.py.
Yalnız v26-overlap.js OV_REL ("İlgili kararlar" kartı, iki kararda da; yalnız görünüm): kaynak dosyaya ve HTML'deki kopyasına
aynı birebir değişiklik (eski metin tam 1 kez). --undo geri alır, --html-only kaynak dosyaya dokunmaz.
 - si_eco_sources ↔ si_signal_sources (fuar: aday kaynağı / zamanlama sinyali ayrımı), si_seller_sources (satıcı adayı kaynakları)
 - si_reg_sources ↔ si_signal_sources (Ticaret Sicili Gazetesi, oda duyuruları)
 - si_reg_filter ↔ si_icp_fit; si_reg_flow ↔ si_icp_exclude, si_accounts, si_steps
Kullanım: python3 -I docs/v26/eko_kod.py web-proje-gelistirme.html [--undo] [--html-only]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
HTML_ONLY = "--html-only" in sys.argv
path = args[0] if args else "web-proje-gelistirme.html"
FN = "v26-overlap.js"
A = ' ["mk_listen_report","vp_aw_metrics","Marka anmaları ve ses payı"],'
NEW = (' ["si_eco_sources","si_signal_sources","Fuar katılımcı listeleri (aday kaynağı burada, fuar takvimi sinyali orada)"],'
       '["si_eco_sources","si_seller_sources","Satıcı adayı kaynakları (pazar yeri; dernek, oda ve fuar)"],\n'
       ' ["si_reg_sources","si_signal_sources","Ticaret Sicili Gazetesi ve oda yeni kayıt duyuruları (genel sinyal kaynağı)"],'
       '["si_reg_filter","si_icp_fit","Uygun müşteri ölçütleri (ICP eşleşmesi)"],\n'
       ' ["si_reg_flow","si_icp_exclude","Hedef dışı firmalar (ayıklama)"],["si_reg_flow","si_accounts","Hedef hesap listesine ekleme"],'
       '["si_reg_flow","si_steps","Karşılama / tanışma dizisinin adımları"],\n')
OLD, NEW = A, NEW + A


def sub(text, where):
    a, b = (NEW, OLD) if UNDO else (OLD, NEW)
    if text.count(b) == 1 and text.count(a) == b.count(a):
        return text  # zaten uygulanmış / geri alınmış
    assert text.count(a) == 1, (where, text.count(a))
    return text.replace(a, b)


if not HTML_ONLY:
    p = os.path.join(HERE, FN)
    t = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(sub(t, FN))
h = open(path, encoding="utf-8").read()
i = h.index("const DATA=")
j = h.index("\n", i)
rest = sub(h[:i] + "\x00DATA\x00" + h[j:], "html")
head, tail = rest.split("\x00DATA\x00")
open(path, "w", encoding="utf-8").write(head + h[i:j] + tail)
print("kod geri alındı" if UNDO else "kod uygulandı")
