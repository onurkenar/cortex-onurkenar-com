"""Proje geneli çakışma taraması — karar adı ve açıklama revizyonları (2026-12-15, kullanıcı isteği; Tablo 1 / 7, 9, 10 ve
Tablo 2 / 3, 4, 6). Karar kimlikleri, kayıtlar, menü, grup ve sıra değişmez.
Kullanım: python3 -I docs/v26/ad_cakisma_ekle.py <html> [--undo]
1) DATA: OPS'taki metin değişiklikleri (karar adı / en / açıklama / kural / senaryo / örnek). Her değişiklik eski metni tam olarak
   bulur (alan değeri ya da değerin içinde tam bir kez geçen parça); geri alma kaydı DATA.nameRevKit (özgün değerler).
   Betik her çalıştırmada önce kendi kaydını geri alır; --undo yalnız geri alır (DATA birebir eski hâline döner).
2) <script id="v26-overlap"> ve <script id="v26-consistency"> bloklarını bu klasördeki kaynaklardan yeniler (bağlantılar, onay
   kanalı uyarısı, bilgi notu ve yüzey uyarılarındaki yeni ad bu kaynaklardadır; --undo blokları değiştirmez).
SIRA: veri zincirinin sonunda (docs/proje-ozu/ozu_ekle.py'den sonra). Daha önceki bir veri betiği yeniden çalıştırılacaksa önce bu
betik --undo ile geri alınır."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
hp = sys.argv[1]
UNDO = "--undo" in sys.argv[2:]
h = open(hp, encoding="utf-8").read()
MARK = "const DATA="
assert h.count(MARK) == 1
i = h.index(MARK) + len(MARK)
D, end = json.JSONDecoder().raw_decode(h, i)
FI = {f["id"]: f for f in D["fields"]}
KIT = "nameRevKit"

LH_ADD = " Otomatik puan ölçümüdür (performans, erişilebilirlik, teknik kalite, temel SEO); içerik bazlı SEO kontrolleri Yayın Öncesi SEO Kalite Kapısı'ndadır."
SG_ADD = " İçerik bazlı kontroldür (başlık, meta açıklama, tekil adres, görsel alternatif metni gibi her içeriğin kendi SEO alanları); performans, erişilebilirlik ve teknik kalite puanları Lighthouse Kalite Kapısı'nda otomatik ölçülür."
# (karar, anahtar, eski parça, yeni parça) — eski parça None ise anahtar yoksa eklenir
OPS = [
    # Tablo 1 / 7 — yüzey
    ("design_surface_treatment", "label", "Yüzey İşleme", "Kart ve Panel Yüzey Karakteri"),
    ("design_surface_treatment", "en", "Surface Treatment", "Card & Panel Surface Character"),
    # Tablo 1 / 10 — yayın öncesi kalite kapısı
    ("lighthouse", "explanation", "kalite kontrolü olarak kullanılıp kullanılmayacağını belirler.", "kalite kontrolü olarak kullanılıp kullanılmayacağını belirler." + LH_ADD),
    ("seo_gate", "explanation", "şart koşan kalite kontrol adımıdır.", "şart koşan kalite kontrol adımıdır." + SG_ADD),
    # Tablo 2 / 3 — işletmenizin büyüklüğü
    ("company_size", "label", "Firma Büyüklüğü", "İşletmenizin Büyüklüğü"),
    ("company_size", "en", "Company Size", "Your Company Size"),
    ("company_size", "rule", "Firma büyüklüğü: {label}.", "İşletmenin büyüklüğü: {label}."),
    ("gr_team_phase", "explanation", "Firma Büyüklüğü kararından türetilir", "İşletmenizin Büyüklüğü kararından türetilir"),
    ("gr_team_phase", "example", "Firma Büyüklüğü “Tek kişi” seçildi", "İşletmenizin Büyüklüğü “Tek kişi” seçildi"),
    # Tablo 2 / 4 — nötr renk karakteri
    ("brand_neutral", "label", "Nötr Renkler (Metin, Zemin, Kenarlık)", "Nötr Renk Karakteri (Metin, Zemin, Kenarlık)"),
    ("brand_neutral", "explanation", "aslında nötr tonlardır.", "aslında nötr tonlardır. Nötr grinin renk kodu Ortak Bilgiler › Renk Paleti'ndedir."),
    ("brand_neutral", "rule", "Nötr renk paleti: {label}.", "Nötr renk karakteri: {label}."),
    # Tablo 2 / 6 — proje hedefleri
    ("project_goals", "label", "Hedefler", "Proje Hedefleri"),
    ("project_goals", "en", "Goals", "Project Goals"),
    ("project_goals", "explanation", "Hedefler, hangi sayfanın", "Proje hedefleri, hangi sayfanın"),
    ("project_success", "scenario", "Hedefler belirlendiyse", "Proje Hedefleri belirlendiyse"),
]


def undo():
    kit = D.pop(KIT, None)
    if not kit:
        return 0
    for fid, key, orig, new in reversed(kit["orig"]):
        f = FI[fid]
        assert f.get(key) == new, ("geri alma: değer değişmiş", fid, key)
        if orig is None:
            del f[key]
        else:
            f[key] = orig
    return len(kit["orig"])


n_undo = undo()
log = []
if not UNDO:
    for fid, key, old, new in OPS:
        f = FI[fid]
        v = f.get(key)
        assert isinstance(v, str), (fid, key)
        if v == old:
            nv = new
        else:
            assert v.count(old) == 1, (fid, key, v.count(old), old)
            nv = v.replace(old, new)
        log.append([fid, key, v, nv])
        f[key] = nv
    D[KIT] = {"note": "Karar adı / açıklama revizyonları (2026-12-15); docs/v26/ad_cakisma_ekle.py", "orig": log}

data = json.dumps(D, ensure_ascii=False)
assert "</script" not in data.lower() and "<!--" not in data
h = h[:i] + data + h[end:]

if not UNDO:
    for bid, fn in (("v26-overlap", "v26-overlap.js"), ("v26-consistency", "v26-consistency.js")):
        js = open(os.path.join(HERE, fn), encoding="utf-8").read().strip()
        assert "</script" not in js.lower() and "<!--" not in js
        pat = re.compile(r'(<script id="' + bid + r'">)(.*?)(</script>)', re.S)
        assert len(pat.findall(h)) == 1, bid
        h = pat.sub(lambda m: m.group(1) + "\n" + js + "\n" + m.group(3), h, count=1)

open(hp, "w", encoding="utf-8").write(h)
print(("geri alındı " if UNDO else "uygulandı ") + "(önceki kayıt geri alındı: %d, yeni: %d)" % (n_undo, len(log)))
