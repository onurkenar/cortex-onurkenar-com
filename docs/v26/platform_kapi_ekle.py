# -*- coding: utf-8 -*-
"""Satış › platform kapı soruları — Faz 1 (2026-12-16, kullanıcı kararları K1–K4 ve onaylanan yerleşim tablosu).

Her platform türü için Satış'ta önce bir Evet / Hayır kapı sorusu (select: yes / no — öneri desteği için) sorulur; Evet denen
türün aktif / planlanan listeleri, platform bölümleri ve Ortak Bilgiler › Dijital Hesaplar'daki adres kutuları açılır.

Satış menüsü (yeni = *; grup sırası NAVS / navAfter zinciriyle):
  Pazar Yerleri            si_sellers  Pazaryeri Mağazalarım: si_mp_use* → si_mp_active / si_mp_planned (showIf si_mp_use=yes)
  İlan ve Hizmet Portalları si_portals* İlan ve Hizmet Portallarım: si_cls_use* (showIfAny = cls_gorunur kuralı, alanlardan
                           kapıya taşınır) → si_cls_active / si_cls_planned (si_sellers'tan taşınır; showIf si_cls_use=yes)
  Freelancer Platformları* si_freelance* Freelancer Platformlarım: si_fl_sell* → si_fl_active* / si_fl_planned*
  Online Eğitim Platformları* si_edu* Online Eğitim Platformlarım: si_edu_use* → si_edu_active* / si_edu_planned*
  Özel Ders ve Mentorluk*  si_tutoring* Özel Ders ve Mentorluk Platformlarım: si_tut_use* → si_tut_active* / si_tut_planned*
  İşe Alım Platformları*   si_hiring* İşe Alım Platformlarım: si_job_use* → si_job_active* / si_job_planned*;
                           si_fl_hire* → si_flh_active* / si_flh_planned* (freelancer bulma; amaç başına ayrı liste — kullanıcı kararı)
Ortak Bilgiler: oc_marketplaces / oc_classifieds / oc_jobboards / oc_eduplatforms / oc_tutoring kapı = yes iken, oc_freelance
si_fl_sell veya si_fl_hire = yes iken görünür; kutular yalnız AKTİF platformda (showWhen; freelancer'da iki aktif listeden biri),
"Diğer" kutusu kapı Evet iken (otherWhen = kapı). Önerilen kapılar: si_mp_use / si_cls_use ← planlanan listelerin bugünkü
öneri kaynakları; si_edu_use ← modules_extra lms; si_tut_use ← sector education | modules_extra consulting; si_fl_sell ← sector
professional | tech; si_job_use ← modules_extra career. Kaydı olan projenin taşınması, §34 koruması, notlar: docs/v26/v26-mp.js.

Kullanım: python3 -I docs/v26/platform_kapi_ekle.py <html> [--undo]. Geri alma kaydı DATA.platGateKit (özgün sıra, kodlar,
değişen / eklenen bölüm, alan ve rehber nesneleri); --undo DATA'yı birebir geri alır; tekrar çalıştırınca önce geri alır.
SIRA: veri zincirinin sonunda, cls_gorunur_ekle.py'den sonra."""
import copy, json, os, sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
PATH = args[0] if args else "web-proje-gelistirme.html"
KIT = "platGateKit"
MARK = "const DATA="
HERE = os.path.dirname(os.path.abspath(__file__))
AG_CH = "poz:satis:08.04/kanal-satislari/kanal-satis-yoneticisi"
AG_HR = "poz:insan-kaynaklari:ise-alim-ve-yetenek-kazanimi/ise-alim-takim-lideri/ise-alim-uzmani"
YES = lambda g: [{"field": g, "in": ["yes"]}]


def O(v, label, expl, scen, ex, rd):
    return {"value": v, "label": label, "explanation": expl, "scenario": scen, "example": ex, "ruleDetail": rd}


def gate(fid, sid, label, en, expl, rule, scen, ex, yes, no, agents):
    """yes / no: (etiket, açıklama, senaryo, örnek, kural eki)"""
    return {"id": fid, "section": sid, "label": label, "en": en, "type": "select", "agents": agents, "explanation": expl,
            "rule": rule, "scenario": scen, "example": ex, "options": [O("yes", *yes), O("no", *no)]}


def plist(fid, sid, label, en, g, opts, kind, agents, planned=False, extra=""):
    """Aktif / planlanan platform listesi. opts: [(değer, ad)]; kind: 'pazar yeri' gibi tür adı."""
    if planned:
        expl = (f"Hesap ya da profil açılması planlanan {kind} platformları. Planlanan platformun adres kutusu Ortak Bilgiler'de açılmaz; "
                f"hesap açılınca aktif listesine taşınır. Bir platform aynı anda hem aktif hem planlanan olamaz.{extra}")
        rule = f"Planlanan {kind} platformları: {{labels}}. Hesap açılmadan bu platformlar marka adına anılmaz ve sitede bağlantı verilmez."
        scen = f"Henüz hesabı olmayan ama açılması düşünülen {kind} platformları varsa."
        ex = "Bir platform önümüzdeki dönem için planlanan olarak seçilir; hesap açılınca aktif listesine alınır."
        ol = lambda v, n: O(v, n, f"{n} hesabı ya da profili planlanıyor.", f"{n}'da hesap açılması düşünülüyorsa.",
                            f"{n} planlanan olarak seçilir; hesap açılınca aktif listesine taşınır.",
                            f"{n} hesabı açılmadan marka adına anılmaz; hesap açılınca aktif listesine taşınır.")
    else:
        expl = (f"Firmanın bugün hesabı ya da profili açık olan {kind} platformları. Seçilen her platformun adres kutusu Ortak Bilgiler › "
                f"Dijital Hesaplar'da açılır. Bir platform aynı anda hem aktif hem planlanan olamaz.{extra}")
        rule = f"Aktif hesabı olan {kind} platformları: {{labels}}. Hesap ve profil adresleri yalnız Ortak Bilgiler › Dijital Hesaplar'dan alınır; listede olmayan platform hesabı marka adına anılmaz."
        scen = f"{kind[0].upper() + kind[1:]} platformlarında bugün açık hesabınız ya da profiliniz varsa."
        ex = "Açık hesabı olan platformlar seçilir; her birinin adres kutusu Ortak Bilgiler'de açılır."
        ol = lambda v, n: O(v, n, f"{n}'da açık hesap ya da profil.", f"{n}'da hesabınız ya da profiliniz açıksa.",
                            f"{n} seçilince Ortak Bilgiler › Dijital Hesaplar'da {n} adres kutusu açılır.",
                            f"{n} hesabının adresi Ortak Bilgiler › Dijital Hesaplar'dan alınır; profildeki marka adı, tanıtım ve iletişim bilgileri Ortak Bilgiler'le aynı tutulur.")
    return {"id": fid, "section": sid, "label": label, "en": en, "type": "multiselect", "agents": agents, "showIf": YES(g),
            "explanation": expl, "rule": rule, "scenario": scen, "example": ex, "options": [ol(v, n) for v, n in opts]}


FL = [("upwork", "Upwork"), ("fiverr", "Fiverr"), ("freelancer", "Freelancer.com"), ("bionluk", "Bionluk"), ("toptal", "Toptal"),
      ("malt", "Malt"), ("contra", "Contra"), ("peopleperhour", "PeoplePerHour"), ("behance", "Behance"), ("dribbble", "Dribbble")]
EDU = [("udemy", "Udemy"), ("boenstitu", "Boenstitü"), ("unicourse", "Unicourse"), ("youthall_akademi", "Youthall Akademi"),
       ("techcareer", "Techcareer.net"), ("skillshare", "Skillshare"), ("domestika", "Domestika"), ("coursera", "Coursera"),
       ("linkedinlearning", "LinkedIn Learning"), ("teachable", "Teachable"), ("thinkific", "Thinkific"), ("kajabi", "Kajabi"),
       ("podia", "Podia"), ("gumroad", "Gumroad")]
TUT = [("ozeldersalani", "Özel Ders Alanı"), ("mentural", "Mentural")]
JOB = [("kariyernet", "kariyer.net"), ("yenibiris", "Yenibiris"), ("secretcv", "Secretcv"), ("elemannet", "Eleman.net"),
       ("indeed", "Indeed"), ("glassdoor", "Glassdoor"), ("youthall", "Youthall")]
# oc alanı → (kapı alanları, aktif listeler, platform listesi)
OC = {"oc_jobboards": (["si_job_use"], ["si_job_active"], JOB, "İşe Alım Platformlarım'da aktif iş ilanı portallarını seçin"),
      "oc_freelance": (["si_fl_sell", "si_fl_hire"], ["si_fl_active", "si_flh_active"], FL, "Freelancer Platformlarım'da aktif freelancer platformlarını seçin"),
      "oc_eduplatforms": (["si_edu_use"], ["si_edu_active"], EDU, "Online Eğitim Platformlarım'da aktif online eğitim platformlarını seçin"),
      "oc_tutoring": (["si_tut_use"], ["si_tut_active"], TUT, "Özel Ders ve Mentorluk Platformlarım'da aktif platformları seçin")}

BASE_SEC = {"icon": "⊞", "group": "Satış", "area": "marketing", "sub": "sales"}
NEW_SEC = [
    ("si_portals", "İlan ve Hizmet Portallarım", "My Classifieds & Service Portals", "İlan ve Hizmet Portalları", "mk_mp_ebay",
     "Emlak, taşıt, ikinci el ve hizmet portallarında (sahibinden.com, Hepsiemlak, arabam.com, Armut …) hesap kullanılıp kullanılmadığını, hangi portallarda aktif hesabınız olduğunu ve hangilerinin planlandığını belirler; bölüm yalnız proje türü, sektör ya da modüller ilan veya hizmet işine işaret ediyorsa görünür, seçilen portalların kararları Satış menüsünde açılır"),
    ("si_freelance", "Freelancer Platformlarım", "My Freelance Platforms", "Freelancer Platformları", "mk_mp_letgo",
     "Markanın ya da ekibin freelancer platformlarında (Upwork, Fiverr, Bionluk …) hizmet satıp satmadığını, hangi platformlarda aktif profil olduğunu ve hangilerinin planlandığını belirler; freelancer platformlarından serbest çalışan bulmak İşe Alım Platformlarım bölümündedir"),
    ("si_edu", "Online Eğitim Platformlarım", "My Online Course Platforms", "Online Eğitim Platformları", "si_freelance",
     "Kurs ve eğitim içeriğinin online eğitim platformlarında (Udemy, Coursera, Teachable …) satılıp satılmadığını, hangi platformlarda aktif hesap olduğunu ve hangilerinin planlandığını belirler"),
    ("si_tutoring", "Özel Ders ve Mentorluk Platformlarım", "My Tutoring & Mentoring Platforms", "Özel Ders ve Mentorluk", "si_edu",
     "Özel ders ya da mentorluk hizmetinin bu hizmete özel platformlarda (Özel Ders Alanı, Mentural …) verilip verilmediğini, hangi platformlarda aktif profil olduğunu ve hangilerinin planlandığını belirler"),
    ("si_hiring", "İşe Alım Platformlarım", "My Hiring Platforms", "İşe Alım Platformları", "si_tutoring",
     "Personel alımı için iş ilanı portallarının (kariyer.net, Indeed, Glassdoor …) ve proje bazlı serbest çalışan bulmak için freelancer platformlarının kullanılıp kullanılmadığını, hangi platformlarda aktif hesap olduğunu ve hangilerinin planlandığını belirler"),
]
GUIDES = {
    "si_portals": {"purpose": "Bu bölüm ilan ve hizmet portallarında (emlak, taşıt, ikinci el, hizmet) hesap kullanılıp kullanılmadığını tek soruyla belirler. Evet denince aktif ve planlanan portal listeleri açılır; aktif seçilen portalın adres kutusu Ortak Bilgiler › Dijital Hesaplar'da, seçilen portalların kararları Satış › İlan ve Hizmet Portalları'nda açılır. Soru yalnız proje türü, sektör ya da modüller ilan veya hizmet işine işaret ediyorsa görünür.",
                   "criteria": ["Bugün hesabı açık olan bütün portallar aktif olarak seçildi mi?", "Planlanan portallar için hazırlık kararları verildi mi?", "Aynı portal hem aktif hem planlanan olarak seçilmedi mi?"],
                   "pitfalls": ["Hesabı kapanan portalı aktif listesinde bırakmak.", "Portal adresini Ortak Bilgiler'e girmeyip yalnız burada seçmek."], "resources": []},
    "si_freelance": {"purpose": "Bu bölüm markanın ya da ekibin freelancer platformlarında hizmet satıp satmadığını belirler. Evet denince aktif ve planlanan platform listeleri açılır; aktif seçilen platformun profil adresi kutusu Ortak Bilgiler › Dijital Hesaplar'da açılır. Freelancer platformlarından serbest çalışan bulmak ayrı bir amaçtır ve İşe Alım Platformlarım bölümünde sorulur.",
                     "criteria": ["Hizmet satılan bütün platformlar aktif olarak seçildi mi?", "Profillerdeki hizmet adları, fiyat aralığı ve teslim süreleri sitedekiyle tutarlı mı?", "Aynı platform hem aktif hem planlanan olarak seçilmedi mi?"],
                     "pitfalls": ["Platformun kurallarına aykırı biçimde müşteriyi platform dışı iletişime ya da ödemeye yönlendirmek.", "Kapanan profili aktif listesinde bırakmak."], "resources": []},
    "si_edu": {"purpose": "Bu bölüm kurs ve eğitim içeriğinin online eğitim platformlarında satılıp satılmadığını belirler. Evet denince aktif ve planlanan platform listeleri açılır; aktif seçilen platformun eğitmen ya da okul adresi kutusu Ortak Bilgiler › Dijital Hesaplar'da açılır. Kendi sitenizdeki eğitim modülü (LMS) Kararlar › İş Modülleri'ndedir.",
               "criteria": ["Kursların satıldığı bütün platformlar aktif olarak seçildi mi?", "Platformdaki kurs adları, kapsamı ve fiyatları sitedekiyle tutarlı mı?", "Aynı platform hem aktif hem planlanan olarak seçilmedi mi?"],
               "pitfalls": ["Platformun içerik ve fiyat kurallarını kontrol etmeden aynı kursu her yerde aynı biçimde yayınlamak.", "Kapanan hesabı aktif listesinde bırakmak."], "resources": []},
    "si_tutoring": {"purpose": "Bu bölüm özel ders ya da mentorluk hizmetinin bu hizmete özel platformlarda verilip verilmediğini belirler. Evet denince aktif ve planlanan platform listeleri açılır; aktif seçilen platformun profil adresi kutusu Ortak Bilgiler › Dijital Hesaplar'da açılır.",
                    "criteria": ["Profili açık olan bütün platformlar aktif olarak seçildi mi?", "Profillerdeki ders konuları, ücretler ve uygunluk bilgisi sitedekiyle tutarlı mı?"],
                    "pitfalls": ["Kapanan profili aktif listesinde bırakmak."], "resources": []},
    "si_hiring": {"purpose": "Bu bölüm işe alım için kullanılan dış platformları iki ayrı soruyla belirler: personel alımı için iş ilanı portalları ve proje bazlı serbest çalışan bulmak için freelancer platformları. Evet denen amacın aktif ve planlanan listeleri açılır; aktif seçilen platformun adres kutusu Ortak Bilgiler › Dijital Hesaplar'da açılır. Freelancer platformlarında hizmet satmak ayrı bir amaçtır ve Freelancer Platformlarım bölümünde sorulur.",
                  "criteria": ["İlan verilen bütün iş ilanı portalları aktif olarak seçildi mi?", "Freelancer bulmak için kullanılan platformlar ayrı listede seçildi mi?", "Aynı platform aynı amaç için hem aktif hem planlanan olarak seçilmedi mi?"],
                  "pitfalls": ["İş ilanında aday kişisel verilerinin nasıl işleneceğini (aydınlatma metni) belirtmemek.", "Kapanan şirket sayfasını aktif listesinde bırakmak."], "resources": []},
}

NO_COMMON = "önceden girilen seçimler ve adresler silinmez."


def build_fields(FI):
    rec_from = lambda fid: [{"field": m["field"], "map": {k: ["yes"] for k in m["map"]}} for m in copy.deepcopy(FI[fid].get("recommend") or [])]
    F = []
    F.append(gate("si_mp_use", "si_sellers", "Pazar Yerlerinde Satış", "Marketplace Selling",
                  "Başka şirketlerin pazar yerlerinde (Trendyol, Hepsiburada, Amazon …) mağazayla satış yapılıp yapılmadığını ya da planlanıp planlanmadığını belirler. Evet seçilince aktif ve planlanan pazar yeri listeleri, seçilen pazar yerlerinin bölümleri ve Ortak Bilgiler › Dijital Hesaplar'daki mağaza adresi kutuları açılır.",
                  "Pazar yerlerinde satış: {label}.",
                  "Ürünlerinizi kendi sitenizin dışında pazar yerlerinde de satıyorsanız ya da satmayı planlıyorsanız Evet.",
                  "Bir giyim markası bir pazar yerinde mağaza açtığı için Evet seçer; yalnız kendi sitesinden hizmet satan bir firma Hayır seçer.",
                  ("Evet — pazar yerlerinde satış yapıyoruz ya da planlıyoruz", "Aktif ve planlanan pazar yeri listeleri açılır.", "En az bir pazar yerinde mağaza varsa ya da açılacaksa.", "Bir pazar yerinde mağaza açık, bir başkası planlanıyor.",
                   "Pazar yeri mağazaları Pazaryeri Mağazalarım'daki aktif / planlanan listelerine göre yönetilir; mağaza adresleri Ortak Bilgiler › Dijital Hesaplar'dan alınır."),
                  ("Hayır — pazar yerlerinde satış yok", "Pazar yeri listeleri, bölümleri ve mağaza adresi kutuları gizlenir; " + NO_COMMON, "Satış yalnız kendi sitenizden ya da başka kanallardan yapılıyorsa.", "Yalnız kendi sitesinden satış yapan bir firma.",
                   "Marka pazar yerlerinde mağaza açmaz; sitede ve içeriklerde pazar yeri mağazası anılmaz."), [AG_CH]))
    F[-1]["recommend"] = rec_from("si_mp_planned")
    g = gate("si_cls_use", "si_portals", "İlan ve Hizmet Portallarında Hesap", "Classifieds & Service Portal Use",
             "Emlak, taşıt, ikinci el ya da hizmet portallarında (sahibinden.com, Hepsiemlak, arabam.com, Armut …) ilan veren ya da hizmet veren hesabınız olup olmadığını belirler. Soru yalnız proje türü, sektör ya da modüller ilan veya hizmet işine işaret ediyorsa görünür. Evet seçilince aktif / planlanan portal listeleri, seçilen portalların kararları ve Ortak Bilgiler › Dijital Hesaplar'daki adres kutuları açılır.",
             "İlan ve hizmet portallarında hesap: {label}.",
             "Emlak ofisi, oto galeri, ikinci el satıcısı ya da hizmet veren bir işletme ilanlarını veya hizmetini portallarda da yayınlıyorsa Evet.",
             "Bir emlak ofisi emlak portallarında ofis hesabı olduğu için Evet seçer.",
             ("Evet — ilan ya da hizmet portallarında hesabımız var ya da açılacak", "Aktif ve planlanan portal listeleri açılır.", "En az bir portalda hesap varsa ya da açılacaksa.", "Bir emlak portalında ofis hesabı açık.",
              "İlan ve hizmet portalı hesapları İlan ve Hizmet Portallarım'daki aktif / planlanan listelerine göre yönetilir; adresler Ortak Bilgiler › Dijital Hesaplar'dan alınır."),
             ("Hayır — ilan ve hizmet portalı kullanılmıyor", "Portal listeleri, kararları ve adres kutuları gizlenir; " + NO_COMMON, "İlan ya da hizmet portalında hesap yoksa.", "Yalnız kendi sitesinden ilan yayınlayan bir firma.",
              "Marka ilan ve hizmet portallarında hesap açmaz; sitede ve içeriklerde portal hesabı anılmaz."), [AG_CH])
    g["recommend"] = rec_from("si_cls_planned")
    F.append(g)
    F.append(gate("si_fl_sell", "si_freelance", "Freelancer Platformlarında Hizmet Satışı", "Selling Services on Freelance Platforms",
                  "Markanın ya da ekibin freelancer platformlarında (Upwork, Fiverr, Bionluk …) hizmet satıp satmadığını belirler. Evet seçilince aktif / planlanan platform listeleri ve Ortak Bilgiler › Dijital Hesaplar'daki profil adresi kutuları açılır. Freelancer platformlarından serbest çalışan bulmak ayrı sorudur: İşe Alım Platformlarım.",
                  "Freelancer platformlarında hizmet satışı: {label}.",
                  "Ajans, stüdyo ya da serbest çalışan ekip hizmetini freelancer platformlarında da satıyorsa ya da portfolyo yayınlıyorsa Evet.",
                  "Bir tasarım stüdyosu bir freelancer platformunda ajans profiliyle iş aldığı için Evet seçer.",
                  ("Evet — freelancer platformlarında hizmet satıyoruz ya da satacağız", "Hizmet satışı için aktif ve planlanan platform listeleri açılır.", "En az bir freelancer platformunda hizmet profili varsa ya da açılacaksa.", "Bir freelancer platformunda ajans profili açık.",
                   "Freelancer platformu profilleri Freelancer Platformlarım'daki aktif / planlanan listelerine göre yönetilir; profil adresleri Ortak Bilgiler › Dijital Hesaplar'dan alınır."),
                  ("Hayır — freelancer platformlarında hizmet satılmıyor", "Hizmet satışı listeleri gizlenir; " + NO_COMMON, "Hizmet yalnız kendi kanallarınızdan satılıyorsa.", "Müşterileriyle doğrudan çalışan bir danışmanlık firması.",
                   "Marka freelancer platformlarında hizmet satmaz; sitede ve içeriklerde freelancer platformu profili anılmaz."), [AG_CH]))
    F[-1]["recommend"] = [{"field": "sector", "map": {"professional": ["yes"], "tech": ["yes"]}}]
    F.append(plist("si_fl_active", "si_freelance", "Aktif Freelancer Platformları (Hizmet Satışı)", "Active Freelance Platforms (Selling)", "si_fl_sell", FL, "freelancer (hizmet satışı)", [AG_CH]))
    F.append(plist("si_fl_planned", "si_freelance", "Planlanan Freelancer Platformları (Hizmet Satışı)", "Planned Freelance Platforms (Selling)", "si_fl_sell", FL, "freelancer (hizmet satışı)", [AG_CH], True))
    F.append(gate("si_edu_use", "si_edu", "Online Eğitim Platformlarında Satış", "Selling on Online Course Platforms",
                  "Kurs, ders ya da dijital eğitim içeriğinin online eğitim platformlarında (Udemy, Coursera, Teachable …) satılıp satılmadığını belirler. Evet seçilince aktif / planlanan platform listeleri ve Ortak Bilgiler › Dijital Hesaplar'daki eğitmen ya da okul adresi kutuları açılır.",
                  "Online eğitim platformlarında satış: {label}.",
                  "Eğitim, kurs ya da atölye içeriği kendi sitenizin dışında online eğitim platformlarında da satılıyorsa ya da satılacaksa Evet.",
                  "Bir eğitim firması kurslarını bir online eğitim platformunda da yayınladığı için Evet seçer.",
                  ("Evet — online eğitim platformlarında satış yapıyoruz ya da planlıyoruz", "Aktif ve planlanan platform listeleri açılır.", "En az bir platformda eğitmen hesabı ya da okul varsa ya da açılacaksa.", "Bir platformda eğitmen profili açık.",
                   "Online eğitim platformu hesapları Online Eğitim Platformlarım'daki aktif / planlanan listelerine göre yönetilir; adresler Ortak Bilgiler › Dijital Hesaplar'dan alınır."),
                  ("Hayır — online eğitim platformu kullanılmıyor", "Platform listeleri ve adres kutuları gizlenir; " + NO_COMMON, "Eğitim satılmıyorsa ya da yalnız kendi sitenizden satılıyorsa.", "Eğitim içeriği satmayan bir firma.",
                   "Marka online eğitim platformlarında kurs satmaz; sitede ve içeriklerde platform hesabı anılmaz."), [AG_CH]))
    F[-1]["recommend"] = [{"field": "modules_extra", "map": {"lms": ["yes"]}}]
    F.append(plist("si_edu_active", "si_edu", "Aktif Online Eğitim Platformları", "Active Online Course Platforms", "si_edu_use", EDU, "online eğitim", [AG_CH]))
    F.append(plist("si_edu_planned", "si_edu", "Planlanan Online Eğitim Platformları", "Planned Online Course Platforms", "si_edu_use", EDU, "online eğitim", [AG_CH], True))
    F.append(gate("si_tut_use", "si_tutoring", "Özel Ders ve Mentorluk Platformlarında Profil", "Tutoring & Mentoring Platform Use",
                  "Özel ders ya da mentorluk hizmetinin bu hizmete özel platformlarda (Özel Ders Alanı, Mentural …) verilip verilmediğini belirler. Evet seçilince aktif / planlanan platform listeleri ve Ortak Bilgiler › Dijital Hesaplar'daki profil adresi kutuları açılır.",
                  "Özel ders ve mentorluk platformlarında profil: {label}.",
                  "Eğitmen, öğretmen ya da danışman özel ders veya mentorluk hizmetini bu platformlarda da sunuyorsa Evet.",
                  "Bir dil eğitmeni bir özel ders platformunda öğretmen profili olduğu için Evet seçer.",
                  ("Evet — özel ders ya da mentorluk platformunda profilimiz var ya da açılacak", "Aktif ve planlanan platform listeleri açılır.", "En az bir platformda profil varsa ya da açılacaksa.", "Bir özel ders platformunda öğretmen profili açık.",
                   "Özel ders ve mentorluk platformu profilleri Özel Ders ve Mentorluk Platformlarım'daki aktif / planlanan listelerine göre yönetilir; adresler Ortak Bilgiler › Dijital Hesaplar'dan alınır."),
                  ("Hayır — özel ders ve mentorluk platformu kullanılmıyor", "Platform listeleri ve adres kutuları gizlenir; " + NO_COMMON, "Özel ders ya da mentorluk hizmeti verilmiyorsa ya da yalnız kendi kanallarınızdan veriliyorsa.", "Özel ders vermeyen bir firma.",
                   "Marka özel ders ve mentorluk platformlarında profil açmaz; sitede ve içeriklerde platform profili anılmaz."), [AG_CH]))
    F[-1]["recommend"] = [{"field": "sector", "map": {"education": ["yes"]}}, {"field": "modules_extra", "map": {"consulting": ["yes"]}}]
    F.append(plist("si_tut_active", "si_tutoring", "Aktif Özel Ders ve Mentorluk Platformları", "Active Tutoring & Mentoring Platforms", "si_tut_use", TUT, "özel ders ve mentorluk", [AG_CH]))
    F.append(plist("si_tut_planned", "si_tutoring", "Planlanan Özel Ders ve Mentorluk Platformları", "Planned Tutoring & Mentoring Platforms", "si_tut_use", TUT, "özel ders ve mentorluk", [AG_CH], True))
    F.append(gate("si_job_use", "si_hiring", "İş İlanı Portallarında Hesap", "Job Board Accounts",
                  "Personel alımı için iş ilanı portallarında (kariyer.net, Indeed, Glassdoor …) firma hesabı ya da şirket sayfası olup olmadığını belirler. Evet seçilince aktif / planlanan portal listeleri ve Ortak Bilgiler › Dijital Hesaplar'daki adres kutuları açılır.",
                  "İş ilanı portallarında hesap: {label}.",
                  "Firma personel alımında iş ilanı portallarını kullanıyorsa ya da şirket sayfası yayınlıyorsa Evet.",
                  "Bir firma açık pozisyonlarını bir iş ilanı portalında yayınladığı için Evet seçer.",
                  ("Evet — iş ilanı portallarında hesabımız var ya da açılacak", "Aktif ve planlanan portal listeleri açılır.", "En az bir iş ilanı portalında firma hesabı varsa ya da açılacaksa.", "Bir iş ilanı portalında firma sayfası açık.",
                   "İş ilanı portalı hesapları İşe Alım Platformlarım'daki aktif / planlanan listelerine göre yönetilir; adresler Ortak Bilgiler › Dijital Hesaplar'dan alınır. İlanlarda adaylara kişisel verilerin işlenmesine ilişkin aydınlatma yapılır."),
                  ("Hayır — iş ilanı portalı kullanılmıyor", "Portal listeleri ve adres kutuları gizlenir; " + NO_COMMON, "İşe alım iş ilanı portalları dışındaki yollarla yapılıyorsa.", "Personel alımını yalnız kendi sitesinin kariyer sayfasından yapan bir firma.",
                   "Marka iş ilanı portallarında hesap açmaz; sitede ve içeriklerde portal hesabı anılmaz."), [AG_HR]))
    F[-1]["recommend"] = [{"field": "modules_extra", "map": {"career": ["yes"]}}]
    F.append(plist("si_job_active", "si_hiring", "Aktif İş İlanı Portalları", "Active Job Boards", "si_job_use", JOB, "iş ilanı", [AG_HR]))
    F.append(plist("si_job_planned", "si_hiring", "Planlanan İş İlanı Portalları", "Planned Job Boards", "si_job_use", JOB, "iş ilanı", [AG_HR], True))
    F.append(gate("si_fl_hire", "si_hiring", "Freelancer Platformlarından Serbest Çalışan Bulma", "Hiring on Freelance Platforms",
                  "Freelancer platformlarından proje bazlı serbest çalışan bulunup bulunmadığını belirler. Evet seçilince serbest çalışan bulmak için aktif / planlanan platform listeleri ve Ortak Bilgiler › Dijital Hesaplar'daki profil adresi kutuları açılır. Freelancer platformlarında hizmet satmak ayrı sorudur: Freelancer Platformlarım.",
                  "Freelancer platformlarından serbest çalışan bulma: {label}.",
                  "Firma tasarım, yazılım, çeviri gibi işleri freelancer platformlarındaki serbest çalışanlara veriyorsa Evet.",
                  "Bir firma çeviri işleri için bir freelancer platformunda müşteri hesabıyla serbest çalışan bulduğu için Evet seçer.",
                  ("Evet — freelancer platformlarından serbest çalışan buluyoruz ya da bulacağız", "Serbest çalışan bulmak için aktif ve planlanan platform listeleri açılır.", "En az bir freelancer platformunda müşteri hesabıyla iş veriliyorsa ya da verilecekse.", "Bir freelancer platformunda müşteri hesabı açık.",
                   "Freelancer platformlarında verilen işlerde sözleşme, ödeme ve iletişim platformun kurallarına göre yürütülür; serbest çalışana verilen kişisel veriler ve gizli bilgiler işin gerektirdiğiyle sınırlı tutulur."),
                  ("Hayır — freelancer platformlarından serbest çalışan bulunmuyor", "Serbest çalışan bulma listeleri gizlenir; " + NO_COMMON, "Serbest çalışanlarla doğrudan ya da başka yollarla çalışılıyorsa.", "İşleri kendi ekibiyle yapan bir firma.",
                   "Marka freelancer platformlarından serbest çalışan bulmaz."), [AG_HR]))
    F.append(plist("si_flh_active", "si_hiring", "Aktif Freelancer Platformları (Serbest Çalışan Bulma)", "Active Freelance Platforms (Hiring)", "si_fl_hire", FL, "freelancer (serbest çalışan bulma)", [AG_HR]))
    F.append(plist("si_flh_planned", "si_hiring", "Planlanan Freelancer Platformları (Serbest Çalışan Bulma)", "Planned Freelance Platforms (Hiring)", "si_fl_hire", FL, "freelancer (serbest çalışan bulma)", [AG_HR], True))
    return F


# metin değişiklikleri: (tür, kimlik, anahtar yolu, eski, yeni)
TEXT = [("sections", "mk_sales_portals", ["desc"], "Pazaryeri Mağazalarım'da en az bir", "İlan ve Hizmet Portallarım'da en az bir")]
for fid in ("mk_sahibinden", "mk_hepsiemlak", "mk_arabam", "mk_emlakjet", "mk_armut"):
    TEXT.append(("fields", fid, ["scenario"], "Pazaryeri Mağazalarım'da", "İlan ve Hizmet Portallarım'da"))
TEXT.append(("fields", "oc_classifieds", ["jump", "text"], "Pazaryeri Mağazalarım'da aktif ilan", "İlan ve Hizmet Portallarım'da aktif ilan"))
SELLERS_DESC = ("Başka şirketlerin pazar yerlerinde (Trendyol, Hepsiburada, Amazon …) satış yapılıp yapılmadığını, hangi pazar yerlerinde aktif mağazanız olduğunu ve hangilerinin planlandığını belirler; "
                "seçilen pazar yerlerinin bölümleri Satış menüsünde açılır. İlan ve hizmet portalları İlan ve Hizmet Portallarım bölümündedir. Kendi pazar yerinize satıcı çekmek (satıcı kazanımı) bu bölümde değil, Satış İstihbaratı akışındadır")
SELLERS_PURPOSE = ("Bu bölüm başka şirketlerin pazar yerlerinde satış yapılıp yapılmadığını tek soruyla belirler. Evet denince aktif ve planlanan pazar yeri listeleri açılır; aktif seçilen pazar yerinin bölümü ve mağaza adresi kutusu açılır, planlanan pazar yerinin yalnız hazırlık bölümü açılır. "
                   "İlan ve hizmet portalları, freelancer, online eğitim, özel ders ve işe alım platformları kendi bölümlerinde aynı düzenle sorulur. Kendi pazar yerinizi kuruyorsanız satıcı kuralları Kararlar › İş Modülleri › Pazar Yeri Modülü'ndedir. "
                   "Kendi pazar yerinize satıcı çekmek (satıcı kazanımı) bu bölümün konusu değildir; Satış Hedef Kitleleri'nde seçilir ve Satış İstihbaratı bölümlerinde yürür.")


def main():
    html = open(PATH, encoding="utf-8").read()
    i = html.index(MARK) + len(MARK)
    D, end = json.JSONDecoder().raw_decode(html[i:])
    assert json.dumps(D, ensure_ascii=False) == html[i:i + end], "DATA serileştirmesi birebir değil"
    S, Fl, G = D["sections"], D["fields"], D["sectionGuides"]
    kit = D.pop(KIT, None)
    if kit:
        cs, cf = {s["id"]: s for s in S}, {f["id"]: f for f in Fl}
        S[:] = [copy.deepcopy(kit["sec"][x]) if x in kit["sec"] else cs[x] for x in kit["sec_order"]]
        Fl[:] = [copy.deepcopy(kit["fld"][x]) if x in kit["fld"] else cf[x] for x in kit["fld_order"]]
        for s in S:
            s["code"] = kit["codes"][s["id"]]
        for gid, g in kit["guides"].items():
            if g is None:
                G.pop(gid, None)
            else:
                G[gid] = g
        old = dict(G)
        G.clear()
        G.update({k: old[k] for k in kit["gorder"]})
    if UNDO:
        open(PATH, "w", encoding="utf-8").write(html[:i] + json.dumps(D, ensure_ascii=False) + html[i + end:])
        print("geri alındı")
        return
    origS, origF = copy.deepcopy(S), copy.deepcopy(Fl)
    kit = {"version": "2026-12-16", "guides": {}, "gorder": list(G.keys())}

    def gsave(gid):
        if gid not in kit["guides"]:
            kit["guides"][gid] = copy.deepcopy(G.get(gid))
    SI = {s["id"]: s for s in S}
    FI = {f["id"]: f for f in Fl}
    agents = {x for d in json.load(open(os.path.join(os.path.dirname(HERE), "ajan-kaydi", "AGENT_REGISTRY.json"), encoding="utf-8"))["definitions"] for x in d.get("implementations", [])}
    assert "clsVisKit" in D, "önce cls_gorunur_ekle.py"
    for x in ("si_sellers", "mk_mp_ebay", "mk_sales_portals", "mk_mp_letgo", "si_donors"):
        assert x in SI, x
    assert SI["mk_sales_portals"]["navAfter"] == "mk_mp_ebay" and SI["mk_mp_letgo"]["navAfter"] == "mk_sales_portals"
    assert not any(n in SI for n, *_ in NEW_SEC)
    # 1) yeni bölümler (veride si_sellers'tan hemen sonra; menüde navAfter zinciriyle)
    k = next(n for n, s in enumerate(S) if s["id"] == "si_sellers")
    blk = []
    for sid, name, en, grp, after, desc in NEW_SEC:
        sec = dict({"id": sid, "code": "", "name": name, "desc": desc, "en": en}, **BASE_SEC)
        sec.update({"navGroup": grp, "navAfter": after})
        if sid == "si_portals":
            sec["hideEmpty"] = True
        blk.append(sec)
        gsave(sid)
        G[sid] = copy.deepcopy(GUIDES[sid])
    S[k + 1:k + 1] = blk
    SI = {s["id"]: s for s in S}
    SI["mk_sales_portals"]["navAfter"] = "si_portals"
    SI["si_sellers"]["desc"] = SELLERS_DESC
    gsave("si_sellers")
    G["si_sellers"]["purpose"] = SELLERS_PURPOSE
    # 2) alanlar
    NEW = build_fields(FI)
    newf = {f["id"]: f for f in NEW}
    for fid in newf:
        assert fid not in FI, fid
    # portal kapısı: cls kuralı alanlardan kapıya; listeler si_portals'a, koşulları kapı
    rule = FI["si_cls_active"]["showIfAny"]
    assert FI["si_cls_planned"]["showIfAny"] == rule and not FI["si_cls_active"].get("showIf")
    newf["si_cls_use"]["showIfAny"] = copy.deepcopy(rule)
    for fid in ("si_cls_active", "si_cls_planned"):
        f = FI[fid]
        del f["showIfAny"]
        f["showIf"] = YES("si_cls_use")
        f["section"] = "si_portals"
    for fid in ("si_mp_active", "si_mp_planned"):
        assert not FI[fid].get("showIf") and not FI[fid].get("showIfAny"), fid
        FI[fid]["showIf"] = YES("si_mp_use")
    # yerleşim: si_sellers alanlarının başına si_mp_use; portal listeleri si_portals'ta kapıdan sonra; diğerleri arkaya
    Fl[:] = [f for f in Fl if f["id"] not in ("si_cls_active", "si_cls_planned")]
    a = next(n for n, f in enumerate(Fl) if f["id"] == "si_mp_active")
    Fl[a:a] = [newf["si_mp_use"]]
    last = max(n for n, f in enumerate(Fl) if f["section"] == "si_sellers")
    rest = [newf["si_cls_use"], FI["si_cls_active"], FI["si_cls_planned"]] + [f for f in NEW if f["id"] not in ("si_mp_use", "si_cls_use")]
    Fl[last + 1:last + 1] = rest
    FI = {f["id"]: f for f in Fl}
    # 3) Ortak Bilgiler
    f = FI["oc_marketplaces"]
    assert f.get("otherWhen") == ["si_mp_active", "si_mp_planned"] and not f.get("showIf")
    f["showIf"] = YES("si_mp_use")
    f["otherWhen"] = ["si_mp_use"]
    f = FI["oc_classifieds"]
    assert f.get("otherWhen") == ["si_cls_active", "si_cls_planned"] and not f.get("showIf")
    f["showIf"] = YES("si_cls_use")
    f["otherWhen"] = ["si_cls_use"]
    for oid, (gates, acts, plats, jt) in OC.items():
        f = FI[oid]
        assert not f.get("showIf") and not f.get("showIfAny") and not f.get("otherWhen") and not f.get("jump"), oid
        assert [a["k"] for a in f["accounts"]] == [v for v, _ in plats], (oid, [a["k"] for a in f["accounts"]])
        if len(gates) == 1:
            f["showIf"] = YES(gates[0])
        else:
            f["showIfAny"] = [YES(g) for g in gates]
        f["otherWhen"] = list(gates)
        f["jump"] = {"field": acts[0], "text": jt}
        for a in f["accounts"]:
            assert "showWhen" not in a and "when" not in a, (oid, a["k"])
            a["showWhen"] = {"field": acts[0], "value": a["k"]} if len(acts) == 1 else [{"field": x, "value": a["k"]} for x in acts]
    # 4) metinler
    for kind, oid, kp, old, new in TEXT:
        o = SI[oid] if kind == "sections" else FI[oid]
        t = o
        for x in kp[:-1]:
            t = t[x]
        assert t[kp[-1]].count(old) == 1, (oid, old)
        t[kp[-1]] = t[kp[-1]].replace(old, new)
    # 5) kodlar ve denetim
    for n, s in enumerate(S):
        s["code"] = "%02d" % n
    SI = {s["id"]: s for s in S}
    FI = {f["id"]: f for f in Fl}
    for f in Fl:
        assert f["section"] in SI, f["id"]
    for f in newf.values():
        for a in f["agents"]:
            assert a in agents, (f["id"], a)
        for k2 in ("label", "en", "type", "explanation", "scenario", "example", "rule"):
            assert f.get(k2), (f["id"], k2)
        for o in f["options"]:
            for k2 in ("value", "label", "explanation", "scenario", "example", "ruleDetail"):
                assert o.get(k2), (f["id"], o["value"], k2)
    for f in list(newf.values()) + [FI[x] for x in ("si_cls_active", "si_cls_planned", "si_mp_active", "si_mp_planned") + tuple(OC) + ("oc_marketplaces", "oc_classifieds")]:
        conds = list(f.get("showIf") or []) + [c for g in (f.get("showIfAny") or []) for c in g]
        for c in conds:
            g2 = FI[c["field"]]
            vals = [True, False] if g2["type"] == "boolean" else [o["value"] for o in g2.get("options") or []]
            assert all(v in vals for v in c["in"]), (f["id"], c)
        for rc in f.get("recommend") or []:
            assert rc["field"] in FI, (f["id"], rc)
            src = [o["value"] for o in FI[rc["field"]].get("options") or []]
            assert all(k3 in src for k3 in rc["map"]), (f["id"], rc)
            mine = [o["value"] for o in f.get("options") or []]
            assert all(x in mine for v in rc["map"].values() for x in v), (f["id"], rc)
        for a in f.get("accounts") or []:
            for w in ([a["showWhen"]] if isinstance(a.get("showWhen"), dict) else a.get("showWhen") or []):
                assert w["value"] in [o["value"] for o in FI[w["field"]]["options"]], (f["id"], w)
        if f.get("jump"):
            assert f["jump"]["field"] in FI
        for w in f.get("otherWhen") or []:
            assert w in FI
    seen, prev = set(), None
    for s in S:
        kk = (s.get("area"), s.get("group"))
        assert not (kk != prev and kk in seen), ("grup bölünmüş", kk, s["id"])
        seen.add(kk)
        prev = kk
    nowS, nowF = {s["id"]: s for s in S}, {f["id"]: f for f in Fl}
    nc = lambda o: {k2: v2 for k2, v2 in o.items() if k2 != "code"}
    kit["sec_order"] = [s["id"] for s in origS]
    kit["fld_order"] = [f["id"] for f in origF]
    kit["codes"] = {s["id"]: s["code"] for s in origS}
    kit["sec"] = {s["id"]: s for s in origS if s["id"] not in nowS or nc(nowS[s["id"]]) != nc(s)}
    kit["fld"] = {f["id"]: f for f in origF if f["id"] not in nowF or nowF[f["id"]] != f}
    D[KIT] = kit
    out = json.dumps(D, ensure_ascii=False)
    assert "</script" not in out.lower() and "<!--" not in out
    open(PATH, "w", encoding="utf-8").write(html[:i] + out + html[i + end:])
    print(f"uygulandı: {len(NEW_SEC)} yeni bölüm, {len(newf)} yeni alan, {len(OC) + 2} Ortak Bilgiler alanının koşulu")


if __name__ == "__main__":
    main()
