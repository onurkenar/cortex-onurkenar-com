#!/usr/bin/env python3
"""FreshSignal seçeneği (2026-12-24). Yalnız DATA; yeni alan yok, mevcut seçimler değişmez.

  mk_prospect_tools ("Kullanılmayacak"tan önce) ve si_signal_sources (Resmî Gazete'den sonra) kararlarına "freshsignal"
  seçeneği; kaynağı mk_prospect_tools olan öneri haritalarına (soğuk erişim kuralları, dışlama, doğrulama) Apollo.io ile
  aynı liste. Olgular freshsignal.net/tr'den (2026-12-24); fiyat ve üstünlük iddiası yok.
Sıra: eko_ekle.py'den sonra gelen bütün veri katmanlarının arkasında; geri almada onlardan (sade_dil, eko …) önce.

Kullanım:  python3 -I freshsignal_ekle.py [html] [--undo]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
HTML = ARGS[0] if ARGS else os.path.join(HERE, "..", "..", "web-proje-gelistirme.html")
UNDO = "--undo" in sys.argv
V = "freshsignal"

TOOL = {"value": V, "label": "FreshSignal",
  "explanation": "Şirket takibi, firma ve yetkili bulma, e-posta ve teklif araçlarını bir arada sunar: konum ve sektöre göre firma bulunur, mevcut yetkili ve iletişim bilgileri incelenir (her şirkette iletişim bilgisi bulunmayabilir), toplu e-posta ile soğuk e-posta ve takip mesajları gönderilir, teklif hazırlanır ve tedarikçiden teklif istenir. Sitesine göre şirket kayıtları kapsamı Türkiye ve Birleşik Krallık'tır (freshsignal.net/tr, 2026-12-24).",
  "scenario": "Türkiye'deki ya da Birleşik Krallık'taki firmalara satış yapılacaksa ve aday bulma, ilk e-posta teması ile teklif aynı araçtan yürütülecekse.",
  "example": "Satış ekibi hedef ildeki ve sektördeki firmaları listeler, yetkili bilgisi bulunanlara bağlı kurumsal posta kutusundan ilk e-postayı ve takip mesajını gönderir, yanıt verene teklif hazırlar.",
  "ruleDetail": "FreshSignal'den alınan firma ve yetkili bilgisi CRM'e “Kaynak: FreshSignal” ve tarih etiketiyle yazılır; araçtan gönderilen toplu ve soğuk e-postalar Aday Verisi ve Soğuk Erişim Kuralları'na uyar, aydınlatma bağlantısı ve ret yolu içerir.",
  "links": [{"name": "freshsignal.net", "url": "https://freshsignal.net/tr"}]}

SIGNAL = {"value": V, "label": "FreshSignal (izlenen şirket gelişmeleri)",
  "explanation": "Takibe alınan şirketlerdeki gelişmeleri (yatırım duyurusu, konkordato ve iflas ilanı, haber ve resmî duyuru) kaynak bağlantısı ve yayın tarihiyle derleyip bildirir; sitesinde ilan.gov.tr, Resmî Gazete, KAP ve EKAP da kaynaklar arasındadır. KAP, EKAP ve Resmî Gazete seçenekleri o kaynağı doğrudan izlemek içindir; bu seçenek gelişmeleri izlenen şirket bazında derlenmiş almak içindir. Kapsam şirkete ve kaynağa göre değişir (freshsignal.net/tr, 2026-12-24).",
  "scenario": "Belirli müşteri, aday ya da tedarikçi şirketler izlenecekse ve her resmî kaynağı ayrı ayrı taramak istenmiyorsa.",
  "example": "Takip listesindeki bir firmanın yeni tesis yatırımı duyurusu satış temsilcisine görev olur; bir başka firmanın konkordato ilanı açık teklifin ödeme koşullarını yeniden değerlendirtir.",
  "ruleDetail": "Takip edilen hedef hesapların gelişmeleri haftalık gözden geçirilir; işlem yapılacak gelişme asıl kaynağından teyit edilir ve bağlantısı ile tarihi hesap kaydına yazılır; konkordato ve iflas ilanı satış fırsatı değil ticari risk olarak değerlendirilir.",
  "links": [{"name": "freshsignal.net", "url": "https://freshsignal.net/tr"}]}

# (alan, seçenek, komşu seçenek, komşunun önüne mi)
ADD = [("mk_prospect_tools", TOOL, "none", True), ("si_signal_sources", SIGNAL, "resmi_gazete", False)]
RECS = ["mk_prospect_rules", "si_icp_exclude", "si_verify"]

s = open(HTML, encoding="utf-8", newline="").read()
assert s.count("const DATA=") == 1
a = s.index("const DATA=") + len("const DATA=")
D, b = json.JSONDecoder().raw_decode(s, a)
assert json.dumps(D, ensure_ascii=False) == s[a:b] or json.dumps(D, ensure_ascii=False, separators=(",", ":")) == s[a:b], "DATA serileştirmesi beklenenden farklı"
compact = json.dumps(D, ensure_ascii=False) != s[a:b]
ids = [f["id"] for f in D["fields"]]
for t in [x[0] for x in ADD] + RECS:
    assert ids.count(t) == 1, t
F = {f["id"]: f for f in D["fields"]}
state = [sum(o["value"] == V for o in F[fid]["options"]) for fid, *_ in ADD]
assert state in ([0, 0], [1, 1]), "freshsignal yarım uygulanmış: %r" % state
if (state == [1, 1]) != UNDO:
    print("freshsignal " + ("uygulanmamış" if UNDO else "zaten uygulanmış") + "; değişiklik yok."); sys.exit(0)

for fid, opt, near, before in ADD:
    O = F[fid]["options"]
    if UNDO:
        assert O.count(opt) == 1, fid + " seçeneği kaynakla aynı değil"
        O.remove(opt)
    else:
        v = [o["value"] for o in O]
        assert v.count(near) == 1, fid + " / " + near
        O.insert(v.index(near) + (0 if before else 1), opt)

src = [f["id"] for f in D["fields"]
       for r in ([f["recommend"]] if isinstance(f.get("recommend"), dict) else f.get("recommend") or [])
       if r["field"] == "mk_prospect_tools"]
assert sorted(src) == sorted(RECS), "öneri haritaları beklenenden farklı: %r" % src
for t in RECS:
    rec = F[t]["recommend"]
    r, = [x for x in ([rec] if isinstance(rec, dict) else rec) if x["field"] == "mk_prospect_tools"]
    if UNDO:
        assert r["map"].pop(V) == r["map"]["apollo"], t
    else:
        assert V not in r["map"], t
        r["map"][V] = list(r["map"]["apollo"])

out = json.dumps(D, ensure_ascii=False, separators=(",", ":") if compact else None)
assert "</script" not in out and "<!--" not in out
open(HTML, "w", encoding="utf-8", newline="").write(s[:a] + out + s[b:])
print("freshsignal " + ("kaldırıldı" if UNDO else "eklendi") + ": " + HTML)
