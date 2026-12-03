# -*- coding: utf-8 -*-
"""G5 — matris alan tipinin ilk kullanımı (2026-12-01, Cortex Geliştirme Talimatı §G5 ve B29).
Üyelerde İki Adımlı Doğrulama (member_2fa) tek seçimden hesap türü × seviye matrisine döner. Seçenekler, değerleri ve
ruleDetail'leri aynıdır; kural her satır için ayrı cümle üretir ve seçilen seviyenin ruleDetail'ini hangi hesap türlerinde
geçerli olduğuyla ekler (talimatın kabul ölçütü: "member_2fa notundaki rol bazlı kurallar matristen otomatik üretiliyor").

Satırlar genel adlarla yazıldı (talimattaki örnek proje satırları: tenant_buyer → end_user, lister → provider,
company_owner_manager → org_admin, staff → staff). Eski tek değerli kayıt (ör. "StepUp") üç üye satırına kopyalanır
(mxMigrate); talimatın genel taşımasında yalnız lister satırı dolduruluyordu — öyle olsa eski kural "bütün üyeler" anlamını
kaybederdi. Personel satırı boş kalır (yönetim paneli personelinin MFA'sı Kimlik Doğrulama › MFA kararında)."""

PART = {
    'field_set': [
        {
            'field': 'member_2fa',
            'set': {
                'type': 'matrix',
                'explanation': 'Üyelerin parolaya ek ikinci bir doğrulama adımı kullanıp kullanmayacağını hesap türüne göre belirler: '
                               'her satırda o hesap türü için bir seviye seçin. “Kimlik Doğrulama & Güvenlik” bölümündeki MFA / 2FA seçimi '
                               'sistemin bu özelliği desteklemesini; bu alan ise hangi hesabın onu nasıl kullanacağını belirler. Projede '
                               'olmayan hesap türünün satırını boş bırakın.',
                'rule': 'Üye hesaplarında iki adımlı doğrulama hesap türüne göre uygulanır: {rows}.',
                'scenario': 'Hesabın ele geçirilmesi üyeye maddi veya itibar zararı verecekse ikinci doğrulama adımı en etkili korumadır; '
                            'zararın büyüklüğü hesap türüne göre değiştiği için seviye de hesap türüne göre seçilir.',
                'example': 'Bir ilan sitesinde alıcı iki adımlı doğrulamayı isterse açar; ilan veren fiyat ya da banka hesabı değiştirirken '
                           'kod girer; kurum yöneticisi ve platform personeli her girişte kod girer.',
                'options': [
                    {
                        "value": "Off",
                        "label": "Kullanılmayacak",
                        "explanation": "Üyeler yalnız seçilen giriş yöntemiyle giriş yapar. Düşük riskli içerik ve topluluk sitelerinde yeterli olabilir.",
                        "scenario": "Hesapta kişisel veri veya ödeme bilgisinin bulunmadığı, yalnız içerik okuma ve yorum yapılan düşük riskli siteler için.",
                        "example": "Bir hobi forumunda üyeler yalnız parolayla giriş yapar; hesap ayarlarında iki adımlı doğrulama seçeneği bulunmaz.",
                        "ruleDetail": "Bu hesap türünde ikinci doğrulama adımı sunulmayacak."
                    },
                    {
                        "value": "Optional",
                        "label": "Üyenin tercihine bağlı",
                        "explanation": "Üye isterse hesap ayarlarından iki adımlı doğrulamayı açar. Çoğu site için önerilen başlangıçtır.",
                        "scenario": "Üyelerin bir kısmının güvenliği önemsediği topluluk, e-ticaret ve SaaS projelerinde iyi bir başlangıçtır.",
                        "example": "Hesap ayarlarındaki “Güvenlik” sekmesinde “İki adımlı doğrulamayı aç” düğmesi bulunur; açan üye her girişte kod girer.",
                        "ruleDetail": "Hesap sahibi 2FA'yı hesap ayarlarından açıp kapatabilecek; kapatmak için yeniden kimlik doğrulaması istenecektir."
                    },
                    {
                        "value": "StepUp",
                        "label": "Hassas işlemlerde zorunlu",
                        "explanation": "Normal girişte istenmez; parola veya e-posta değiştirme, ödeme bilgisi, hesap silme gibi hassas işlemlerde ikinci doğrulama istenir.",
                        "scenario": "Normal kullanımda üyeyi yormadan para, kişisel veri veya hesap değişikliği gibi kritik anları korumak isteyen projeler için.",
                        "example": "Bir pazar yerinde satıcı ürünlerine kod girmeden bakar; banka hesabını değiştirmek istediğinde telefonuna gelen kodu girmesi gerekir.",
                        "ruleDetail": "E-posta/parola değişikliği, ödeme bilgisi, veri indirme ve hesap silme işlemlerinden önce ikinci doğrulama (step-up) istenecektir."
                    },
                    {
                        "value": "Required",
                        "label": "Her girişte zorunlu",
                        "explanation": "Her üye ilk girişte iki adımlı doğrulamayı kurmak zorundadır. Finans, sağlık, B2B ve hassas veri barındıran portallar için uygundur.",
                        "scenario": "Hesapların şirket, hasta veya müşteri adına hassas veriye eriştiği B2B, sağlık ve finans portalları için.",
                        "example": "Bir muhasebe portalına ilk kez giren müşteri, doğrulama uygulamasını kurup QR kodu okutmadan panele geçemez.",
                        "ruleDetail": "Hesap ilk girişte 2FA kurulumunu tamamlamadan üye alanına ya da panele erişemeyecek; kurulumda yedek kurtarma kodları verilecektir."
                    }
                ],
                'rowHead': 'Hesap türü',
                'mxNote': 'Boş bırakılan satır kurala yazılmaz; projede o hesap türü yoksa boş bırakın.',
                'rows': [
                    {'id': 'end_user', 'label': 'Son kullanıcı',
                     'desc': 'Hizmeti kullanan üye: alıcı, kiracı, müşteri, öğrenci.'},
                    {'id': 'provider', 'label': 'Hizmet / ilan veren üye',
                     'desc': 'Platformda ilan, ürün, teklif ya da içerik yayımlayan üye: satıcı, ilan sahibi, danışman, eğitmen.'},
                    {'id': 'org_admin', 'label': 'Kurum sahibi ve yöneticisi',
                     'desc': 'Kurum hesabını, çalışanlarını, yetkileri ve faturalamayı yöneten üye.'},
                    {'id': 'staff', 'label': 'Platform personeli',
                     'desc': 'Yönetim paneline giren çalışan; sistem düzeyindeki MFA kararı (Kimlik Doğrulama › MFA) ayrıca geçerlidir.'},
                ],
                'mxMigrate': ['end_user', 'provider', 'org_admin'],
            },
        },
    ],
}
