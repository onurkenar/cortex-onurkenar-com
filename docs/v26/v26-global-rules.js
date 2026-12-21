/* Proje Geneli Kurallar — G2 + G2a (2026-12-01, kullanıcının "Cortex Geliştirme Talimatı" dokümanı; veri tarafı
   docs/v3-moduller/parca_kurallar.py → v3_ekle.py, bölüm global_rules, alanlar gr_*).
   Bu blok bayrakları diğer kararlara uygular — veri değiştirmez, kayıtlı seçimi silmez (§34):
   1) HIDE: kurala aykırı seçenek kartı gizlenir ve seçilemez; önceden seçilmişse görünür kalır, kırmızı işaretlenir, kurallardan
      (Proje Kuralları, Claude promptu, JSON kuralları, talimat dosyası) çıkarılır ve kararda "Proje kuralıyla çelişiyor" kutusu çıkar.
      SMS yasakken SMS Pazarlaması "Evet" ise SMS bölümünün bütün kuralları çıkarılır.
   2) FORCE: kural gereği zorunlu seçenek kilitlenir; hedef karar verilmişse ocSync'te state'e eklenir (verilmemişse dokunulmaz,
      tutarlılık katmanındaki LN ile aynı ilke).
   3) ADD: ilgili kararların kuralına cümle eklenir (ör. sıkı yalıtımda Tamamlanma Kontrolleri'ne kiracılar arası erişim testi).
   4) WARN: gizlenmeyen ama kuralla çelişen seçim ya da eksik zorunlu karar için uyarı kutusu.
   5) G2a: üst şeritte "Çelişkiler (n)" sayacı (bu blok + tutarlılık katmanının cfList'i); tıklayınca liste ve "Karara git".
   Kaynak docs/v26/v26-global-rules.{js,css} → docs/v26/proje_kurallari_ekle.py */
(function(){
const G="global_rules";
const st=id=>state[id];
const arr=id=>Array.isArray(state[id])?state[id]:[];
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)};
const has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v};
const smsBan=()=>on("gr_sms_policy")&&st("gr_sms_policy")==="banned";
const expBan=()=>on("gr_data_export")&&/^banned/.test(st("gr_data_export")||"");
const expExc=v=>st("gr_data_export")==="banned_with_exceptions"&&on("gr_export_exceptions")&&arr("gr_export_exceptions").includes(v);
const ten=()=>on("gr_tenant_isolation")?st("gr_tenant_isolation"):"";
const nid=()=>on("gr_national_id")?st("gr_national_id"):"";
const cons=v=>on("gr_consent_marketing")&&arr("gr_consent_marketing").includes(v);
const glab=id=>{let f=FI[id];return f?String(lab(f,st(id))).replace(/\s*\(önerilen\)/g,""):""};
const glabs=id=>{let f=FI[id];return f?arr(id).map(v=>String(lab(f,v)).replace(/\s*\(önerilen\)/g,"")).join(", "):""};

/* 1) Gizlenen seçenekler */
const HIDE=[
 {flag:"gr_sms_policy",on:smsBan,m:()=>"SMS Kullanımı “Kullanılmaz (hiçbir akışta)”",
  opts:[["nt_channels","sms"],["ei_delivery","sms"],["sv_channels","sms"],["member_2fa_methods","SMS"],["approval_channels","sms"],["gr_otp_channel","sms"],["mk_evt_channels","sms"],["mk_measure_scope","sms"],["mk_sms_on",true]]},
 {flag:"gr_data_export",on:expBan,m:()=>"Veri Dışa Aktarma “"+glab("gr_data_export")+"”",opts:[["approval_audit","export"],["webhook_payload","full"]]},
 /* B14 (2026-12-01): hizmet pazar yerinde listeleme ücreti ilan modülündedir */
 {flag:"mp_model",on:()=>on("mp_model")&&st("mp_model")==="services",m:()=>"Pazar Yeri Modeli “"+glab("mp_model")+"” (listeleme ücreti ilan modülünde ayrıdır)",opts:[["mp_fees","listing"]]},
 /* B7 (2026-12-01): açık CDN yasakken Google Fonts CDN'i seçilemez */
 {flag:"cdn_third_party",on:()=>on("cdn_third_party")&&st("cdn_third_party")==="self",m:()=>"Açık CDN Kaynakları “"+glab("cdn_third_party")+"”",opts:[["brand_font_source","GoogleCDN"]]},
 {flag:"gr_data_export",on:()=>expBan()&&!expExc("self_dsr_2fa"),m:()=>"Veri Dışa Aktarma “"+glab("gr_data_export")+"” — “Verilerimi indir” yalnız Dışa Aktarma İstisnaları'nda KVKK başvurusu seçiliyken kullanılabilir",opts:[["member_account_features","DataExport"]]},
 {flag:"gr_national_id",on:()=>nid()==="not_collected",m:()=>"T.C. Kimlik Numarası “Toplanmaz”",opts:[["member_signup_fields","TCKN"]]}];
function hidden(id){let o=[];HIDE.forEach(h=>{if(!h.on())return;h.opts.forEach(([f,v])=>{if(f===id)o.push({v,h})})});return o}
const isHidden=(id,v)=>hidden(id).some(x=>x.v===v);

/* 2) Zorunlu seçenekler */
const FORCE=[
 {flag:"gr_national_id",on:()=>nid()==="encrypted_field",f:"db_encryption",v:"field_level",m:"T.C. kimlik numarası şifreli alanda saklanır"},
 {flag:"gr_national_id",on:()=>nid()==="encrypted_field",f:"db_encryption",v:"blind_index",m:"şifreli kimlik numarasında arama karma indeksiyle yapılır"},
 {flag:"gr_consent_marketing",on:()=>cons("double_optin_marketing"),f:"ml_subscription",v:"double_optin",m:"pazarlama listesinde çift onay zorunlu"},
 {flag:"gr_consent_marketing",on:()=>cons("iys_required"),f:"ml_subscription",v:"iys_sync",m:"ticari ileti izinleri İYS'ye kaydedilir"},
 /* B38 (2026-12-01): personel erişimi Cloudflare Access üzerinden → Zero Trust zorunlu */
 {flag:"staff_gateway",on:()=>on("staff_gateway")&&st("staff_gateway")==="cloudflare_access",f:"panel_admin_hardening",v:"zero_trust",m:"personel erişimi Cloudflare Access (Zero Trust) üzerinden"},
 /* B6 (2026-12-01): panelden marka değişikliği onaya tabi → Onaya Tabi İşlemler'de sistem ayarı zorunlu */
 {flag:"brand_admin_controls",on:()=>on("brand_admin_controls")&&has("brand_admin_controls","approval"),f:"approval_scope",v:"settings",m:"panelden marka değişikliği onaya tabi"}];
const forced=(id,v)=>FORCE.find(x=>x.f===id&&x.v===v&&x.on());
function forceSync(){FORCE.forEach(x=>{let t=FI[x.f];if(!x.on()||!t||!shown(t)||!isset(t))return;let a=arr(x.f);if(a.includes(x.v))return;
 let ex=v=>!!(opts(t).find(o=>o.value===v)||{}).exclusive,b=a.filter(v=>!ex(v)).concat([x.v]);state[x.f]=opts(t).map(o=>o.value).filter(v=>b.includes(v)).concat(b.filter(v=>!opts(t).some(o=>o.value===v)))})}

/* 3) Kurala eklenen cümleler */
const ADD=[
 {f:"definition_done",on:()=>ten()==="strict",t:()=>"Kiracılar arası erişim testi zorunludur: bir kiracının oturumuyla başka kiracının kayıtları istenir ve erişim her uçta reddedilmelidir (Proje Geneli Kurallar)."},
 {f:"crm_scoring",on:()=>/^(standard|strict)$/.test(ten())&&has("crm_scoring","dedupe"),t:()=>"Mükerrer kayıt tespiti ve birleştirme yalnız aynı kiracı içinde yapılır."},
 {f:"panel_data_isolation",on:()=>on("gr_isolation_layers"),t:()=>"Yalıtım katmanları: "+glabs("gr_isolation_layers")+" (Proje Geneli Kurallar)."},
 {f:"panel_data_isolation",on:expBan,t:()=>"Veri dışa aktarma Proje Geneli Kurallar'daki yasak ve istisnalara tabidir."},
 {f:"ei_delivery",on:expBan,t:()=>"Fatura indirme Proje Geneli Kurallar'daki veri dışa aktarma yasağı ve istisnalarına tabidir."},
 {f:"cert_display",on:expBan,t:()=>"Belge indirme Proje Geneli Kurallar'daki veri dışa aktarma yasağı ve istisnalarına tabidir."},
 {f:"member_login_methods",on:()=>has("member_login_methods","PhoneOTP")&&on("gr_otp_channel"),t:()=>"Telefonla girişte kod "+glabs("gr_otp_channel")+" kanalından gönderilir."},
 {f:"member_2fa_methods",on:()=>on("gr_otp_channel"),t:()=>"Kodla ikinci adımda kod "+glabs("gr_otp_channel")+" kanalından gönderilir."},
 {f:"ei_buyer",on:()=>nid()==="encrypted_field",t:()=>"T.C. kimlik numarası Proje Geneli Kurallar'daki şifreli alan kuralıyla saklanır ve maskelenir."},
 {f:"il_privacy",on:()=>nid()==="encrypted_field",t:()=>"T.C. kimlik numarası Proje Geneli Kurallar'daki şifreli alan kuralıyla saklanır ve maskelenir."},
 {f:"crm_lead_sources",on:()=>on("gr_consent_marketing"),t:()=>"Proje geneli izin kuralları: "+glabs("gr_consent_marketing")+"."},
 {f:"ml_subscription",on:()=>on("gr_consent_marketing"),t:()=>"Proje geneli izin kuralları: "+glabs("gr_consent_marketing")+"."},
 {f:"member_consents",on:()=>on("gr_consent_marketing"),t:()=>"Proje geneli izin kuralları: "+glabs("gr_consent_marketing")+"."},
 /* B17 (2026-12-01): webhook yükü yalnız kimlikse API kuralı da bunu söyler */
 {f:"panel_api_access",on:()=>on("webhook_payload")&&st("webhook_payload")==="ids_only",t:()=>"Webhook yükü kişisel veri içermez; yalnız olay türü ve kayıt kimliği gönderilir, ayrıntı yetkili API çağrısıyla alınır (Pazarlama Otomasyonu › Webhook Yükü)."}];

/* 3b) SMS yasakken kural metnindeki SMS anlatımı yasağa uydurulur (yalnız çıktı; veri değişmez) */
const SMS_TXT={
 member_login_methods:[["Telefon + SMS kodu","Telefon + tek kullanımlık kod"],["SMS kodu 6 haneli","Kod 6 haneli"],["SMS metni","Kod mesajı"]],
 member_password_reset:[["E-posta veya SMS ile tek kullanımlık kod","e-posta ya da Tek Kullanımlık Kod Kanalı'ndaki kanaldan gönderilen tek kullanımlık kod"],["SMS ile gönderilen kod metninde","Kod metninde"]],
 sv_channels:[["işlemsel e-posta / SMS altyapısı","işlemsel e-posta altyapısı"]],
 nt_templates:[["SMS'te düz metin","diğer kanallarda düz metin"]],
 member_consents:[["e-posta ve SMS için ayrı sorulacak","her kanal için ayrı sorulacak"]],
 mp_compliance:[["e-posta ya da SMS ile","e-posta ile"]],
 gr_otp_channel:[["SMS ile aynı risk kontrolleri","SIM değişikliği ve numara taşıma gibi telefon şebekesi risk kontrolleri"]]};
const SMS_NOTE={member_login_methods:{PhoneOTP:"SMS kullanılmaz: kod Tek Kullanımlık Kod Kanalı kararındaki kanaldan gider."},member_password_reset:{Code:"SMS kullanılmaz: kod e-posta ya da Tek Kullanımlık Kod Kanalı'ndan gider."}};

/* 4) Gizlenmeyen çelişkiler ve eksik zorunlu kararlar */
/* G7 — Ekip aşaması ve iki kişi kuralları (2026-12-01). Ekip Aşaması "Tek kişi" iken iki kişi gerektiren kurallar promptta iki parça
   çıkar: tek kişilik dönemde geçerli olan (Tek Kişilik Dönemde Yerine Geçen Kontroller) ve "ekibe geçince açılacak kural".
   TWO_F: kuralın tamamı iki kişi gerektirir (4 Göz Onay modülü kararları); TWO_O: yalnız o seçenek (çoklu seçimde seçenek kuraldan
   ayrılır, tek seçimde bütün kural); TWO_RE: başka kurallarda ve notlarda iki kişi gerektiren cümleler cümle düzeyinde taşınır ("4 Göz modülü etkinse" gibi
   atıflar ve tek başına "break-glass" sayılmaz; yalnız açıkça iki kişi / ikinci onay / en az bir onay isteyen cümleler).
   Doğrudan Merge İzinli iken Kod Kalite Kapısı ve Branch Stratejisi'ndeki onay / PR zorunluluğu cümleleri "ekibe geçişte" bölümüne gider. */
const TWO_F=["approval_scope","approval_levels","approval_roles","approval_stage_mode"];
const TWO_O=[["backup_access","two_person"],["pr_policy","Required Review"],["break_glass","two_person"]];
const TWO_RE=/(\biki (kişi|yetkili|ayrı kişi|ayrı yetkili|süper ?yönetici|yönetici|onay)|ikinci (bir )?(kişi|onay|onaylayan|yetkili|göz)|en az (1|bir) onay|onaylı kod incelemesi|kendi (oluşturduğu|işlemini|son değiştirdiği)[^.]*onaylayamaz|maker[^.]*checker)/iu;
const PR_RE=/(en az (1|bir) onay|onaylı kod incelemesi|(pull request|PR)[^.]*zorunlu|doğrudan push[^.]*yasak|review zorunlu|kod incelemesi zorunlu)/iu;
const solo=()=>FI.gr_team_phase&&shown(FI.gr_team_phase)&&st("gr_team_phase")==="solo";
const fbOn=()=>FI.gr_solo_fallback&&shown(FI.gr_solo_fallback)&&arr("gr_solo_fallback").length>0;
const fbText=()=>{let f=FI.gr_solo_fallback;return fbOn()?arr("gr_solo_fallback").map(v=>(opts(f).find(o=>o.value===v)||{}).ruleDetail||lab(f,v)).join(" "):"yerine geçen kontrol seçilmedi (Proje Geneli Kurallar › Tek Kişilik Dönemde Yerine Geçen Kontroller); seçilene kadar iki kişi gerektiren işlem yapılmaz."};
const fbLabels=()=>fbOn()?glabs("gr_solo_fallback"):"yerine geçen kontrol seçilmedi";
const splitS=r=>String(r).split(/(?<=[.!?])\s+(?=[A-ZÇĞİÖŞÜ“"(])/u);
const twoSel=id=>TWO_O.filter(([f,v])=>f===id&&has(f,v)).map(x=>x[1]);
/* iki kişi gerektiren kararlar (uyarı ve kart etiketi için) */
/* kuralında ya da notunda iki kişi gerektiren cümle olan karar (seçili seçeneklerin ruleDetail'i dahil) */
function twoText(f){if(!f||/^gr_/.test(f.id)||!on(f.id))return false;let n=(state.fieldNotes||{})[f.id]||"";if(TWO_RE.test(n)||TWO_RE.test(f.rule||""))return true;
 return opts(f).some(o=>o.ruleDetail&&has(f.id,o.value)&&TWO_RE.test(o.ruleDetail))}
function twoItems(){let L=[];TWO_F.forEach(id=>{if(on(id))L.push(id)});TWO_O.forEach(([id,v])=>{if(on(id)&&has(id,v)&&!L.includes(id))L.push(id)});
 F.forEach(f=>{if(!L.includes(f.id)&&twoText(f))L.push(f.id)});return L}
const WARN=[
 {f:"gr_solo_fallback",flag:"gr_team_phase",on:()=>solo()&&!fbOn()&&twoItems().length>0,m:()=>"Ekip aşaması “Tek kişi”; iki kişi gerektiren "+twoItems().length+" karar var ("+twoItems().map(id=>FI[id].label).join(", ")+"). Tek kişilik dönemde yerlerine geçecek kontrolleri seçin."},
 {f:"mo_actions",flag:"gr_data_export",on:()=>expBan()&&on("mo_actions")&&has("mo_actions","webhook")&&!(on("webhook_payload")&&/^(ids_only|none)$/.test(st("webhook_payload"))),m:()=>"“Harici sisteme çağrı (webhook)” veriyi sistem dışına gönderir; Veri Dışa Aktarma “"+glab("gr_data_export")+"”. Webhook Yükü “Yalnız olay türü ve kimlikler” ya da “Gövdesiz bildirim” seçilmeli ya da webhook kaldırılmalı."},
 {f:"cdn_scope",flag:"gr_data_export",on:()=>expBan()&&on("cdn_scope")&&has("cdn_scope","downloads"),m:()=>"“Büyük indirme dosyaları” Veri Dışa Aktarma “"+glab("gr_data_export")+"” iken yalnız kişisel veri içermeyen herkese açık dosyalar (broşür, katalog) için kullanılabilir."},
 {f:"member_login_methods",flag:"gr_otp_channel",on:()=>on("member_login_methods")&&has("member_login_methods","PhoneOTP")&&FI.gr_otp_channel&&shown(FI.gr_otp_channel)&&!isset(FI.gr_otp_channel),m:()=>"“Telefon + kod” girişi seçili; kodun hangi kanaldan gideceği Tek Kullanımlık Kod Kanalı kararında seçilmeli."},
 {f:"gr_tenant_isolation",flag:"gr_tenant_isolation",on:()=>/^(standard|strict)$/.test(ten())&&on("panel_tenancy")&&st("panel_tenancy")==="single_org",m:()=>"Kiracı yalıtımı “"+glab("gr_tenant_isolation")+"” seçili ama Organizasyon ve Kiracı Modeli “Tek kurum”. Ya kiracı modeli çok organizasyonlu / çok kiracılı olmalı ya da yalıtım “Yok” seçilmeli."},
 {f:"db_encryption",flag:"gr_national_id",on:()=>nid()==="encrypted_field"&&FI.db_encryption&&shown(FI.db_encryption)&&(!isset(FI.db_encryption)||has("db_encryption","none")),m:()=>"T.C. kimlik numarası şifreli alanda saklanacak; Veritabanında Şifreleme kararında alan düzeyinde şifreleme ve karma indeksi seçilmeli."},
 {f:"db_key_mgmt",flag:"gr_national_id",on:()=>nid()==="encrypted_field"&&FI.db_key_mgmt&&shown(FI.db_key_mgmt)&&!isset(FI.db_key_mgmt),m:()=>"T.C. kimlik numarası şifreli alanda saklanacak; şifreleme anahtarının nasıl yönetileceği bu kararda seçilmeli."}];

/* başka bloklardan gelen uyarılar (2026-12-01, G3 Hizmet Kaydı): window.GR_EXTRA = [işlev → [{id, m, k?, t?}]] */
const extra=()=>(window.GR_EXTRA||[]).flatMap(fn=>{try{return fn()||[]}catch(e){return[]}}).map(c=>({flag:c.id,...c}));
function conflicts(){let L=[];
 HIDE.forEach(h=>{if(!h.on())return;h.opts.forEach(([id,v])=>{let f=FI[id];if(!f||!shown(f)||!has(id,v))return;L.push({id,flag:h.flag,m:"“"+String(f.type==="boolean"?(v?"Evet / Aktif":"Hayır"):lab(f,v)).replace(/\s*\(önerilen\)/g,"")+"” seçili; "+h.m()+". Seçenek kurallara alınmadı — kaldırın ya da kuralı değiştirin."})})});
 WARN.forEach(w=>{if(w.on())L.push({id:w.f,flag:w.flag,m:w.m()})});
 return L}

/* Kurallar */
const smsSecOff=f=>smsBan()&&f.section==="mk_sms"&&st("mk_sms_on")===true;
const _rule=rule;rule=function(f){if(!f)return _rule.apply(this,arguments);
 if(smsSecOff(f))return"";
 let bad=hidden(f.id).map(x=>x.v).filter(v=>has(f.id,v)),r;
 if(bad.length){if(f.type!=="multiselect")return"";let old=state[f.id],keep=old.filter(v=>!bad.includes(v));if(!keep.length)return"";state[f.id]=keep;try{r=_rule.apply(this,arguments)}finally{state[f.id]=old}}
 else r=_rule.apply(this,arguments);
 if(!r)return r;let x=ADD.filter(a=>a.f===f.id&&a.on()).map(a=>a.t());if(x.length)r=r.replace(/\s*$/,"")+" "+x.join(" ");
 if(smsBan()&&SMS_TXT[f.id])SMS_TXT[f.id].forEach(([a,b])=>{r=r.split(a).join(b)});return r};
window.grBaseRule=_rule;
/* G7 kural sarmalayıcısı */
const soloPart=t=>"Tek kişilik dönemde (ekip oluşana kadar) bunun yerine: "+fbText()+" Ekibe geçince açılacak kural: "+t;
function moveS(r,re,lead){let a=splitS(r),m=a.filter(x=>re.test(x)),k=a.filter(x=>!re.test(x));return m.length?[k.join(" "),m.join(" ")]:null}
const _r7=rule;rule=function(f){if(!f)return _r7.apply(this,arguments);
 let pr=(f.id==="quality_gate"||f.id==="branch_strategy")&&on("pr_policy")&&st("pr_policy")==="Direct Allowed";
 if(!solo()||/^gr_/.test(f.id)){let r=_r7.apply(this,arguments);if(r&&pr){let x=moveS(r,PR_RE);if(x)r=(x[0]?x[0]+" ":"")+"Ekibe geçişte (pull request ve kod incelemesi zorunlu olunca) açılacak kural: "+x[1]}return r}
 let os=twoSel(f.id);
 if(TWO_F.includes(f.id)||(os.length&&f.type!=="multiselect")){let r=_r7.apply(this,arguments);return r?soloPart(r):r}
 if(os.length){let old=state[f.id],keep=old.filter(v=>!os.includes(v)),r,det=os.map(v=>(opts(f).find(o=>o.value===v)||{}).ruleDetail||lab(f,v)).join(" ");
  state[f.id]=keep;try{r=keep.length?_r7.apply(this,arguments):""}finally{state[f.id]=old}
  if(r){let x=moveS(r,TWO_RE);if(x){r=x[0];det=x[1]+" "+det}}return (r?r.replace(/\s*$/,"")+" ":"")+soloPart(det)}
 let r=_r7.apply(this,arguments);if(!r)return r;let re=pr?new RegExp(TWO_RE.source+"|"+PR_RE.source,"iu"):TWO_RE,x=moveS(r,re);return x?(x[0]?x[0]+" ":"")+soloPart(x[1]):r};

/* Seçim */
const _sv=setv;setv=function(id,v){let f=FI[id];
 if(f&&isHidden(id,v)&&!has(id,v))return grFlash(id,v);
 if(f&&f.type==="multiselect"&&has(id,v)&&forced(id,v))return grFlash(id,v);
 return _sv.apply(this,arguments)};
function grFlash(id,v){let el=document.querySelector('.field[data-field-id="'+id+'"] .grWarn,.field[data-field-id="'+id+'"] .grLock[data-v="'+CSS.escape(String(v))+'"]');if(el){el.classList.remove("lnFlash");void el.offsetWidth;el.classList.add("lnFlash")}}

const _os=ocSync;ocSync=function(){let r=_os.apply(this,arguments);forceSync();return r};

/* Görünüm */
const path=f=>{let a=AREA(SI[f.section]),n=(window.NAV_NUM&&NAV_NUM.fld&&NAV_NUM.fld[f.id])||"";return (n?n+" ":"")+(AREA_LB[a]||"Kararlar")+" › "+SI[f.section].name+" › "+f.label};
const go=(id)=>{let f=FI[id];return f?`goToField('${f.section}','${f.id}')`:""};
function optEls(el,f){let os=[...el.querySelectorAll(":scope>.options>.option")],vals=f.type==="boolean"?[true,false]:opts(f).map(o=>o.value);return vals.map((v,i)=>[v,os[i]]).filter(x=>x[1])}
/* G10 (2026-12-01): uyarı kabulü — kabul edilen uyarı kararda ve sayaçta görünmez, "Kabul edilmiş riskler" listesine düşer.
   Anahtar: karar | ilgili karar | başlık + ileti (rakamlar # yapılır; durum değişip ileti değişirse uyarı yeniden çıkar).
   Kayıt state.ackWarn {anahtar:{d:tarih, m:ileti, id:karar}} — boşalınca silinir; kabul edilen risk kararın kuralına yazılır. */
const ackK=c=>[c.id,c.id2||c.flag||"",String(c.t||"")+String(c.m||"").replace(/\d+/g,"#").slice(0,160)].join("|");
const ackMap=()=>state.ackWarn&&typeof state.ackWarn==="object"?state.ackWarn:{};
const isAck=c=>!!ackMap()[ackK(c)];
const ackBtn=c=>`<button type="button" class="linkBtn grAckB" data-ack="${E(ackK(c))}" data-id="${E(c.id)}" data-m="${E(c.m)}" onclick="event.stopPropagation();grAck(this)">Riski kabul et</button>`;
function cfDeco(el,id){let cf=typeof window.cfList==="function"?window.cfList().filter(([x,y])=>x===id||y===id):[];if(!cf.length)return;
 el.querySelectorAll(":scope>.cfWarn:not(.grWarn)").forEach(b=>{let it=cf.find(([x,y,m])=>b.textContent.includes(String(m).slice(0,40)));if(!it)return;let c={id:it[0],id2:it[1]!==it[0]?it[1]:"",m:it[2]};
  if(isAck(c)){b.remove();return}if(!b.querySelector(".grAckB"))b.insertAdjacentHTML("beforeend"," "+ackBtn(c))})}
function deco(){let C=conflicts().concat(extra()).filter(c=>!isAck(c));document.querySelectorAll(".field[data-field-id]").forEach(el=>{let id=el.dataset.fieldId,f=FI[id];if(!f)return;
 el.querySelectorAll(":scope>.grWarn").forEach(x=>x.remove());
 let H=hidden(id),Fo=FORCE.filter(x=>x.f===id&&x.on()),SN=smsBan()&&SMS_NOTE[id];
 if(H.length||Fo.length||SN||el.querySelector(".grHide,.grBad,.grLock,.grNote"))optEls(el,f).forEach(([v,o])=>{o.querySelectorAll(":scope>.grLock,:scope>.grNote").forEach(x=>x.remove());
  if(SN&&SN[v])o.insertAdjacentHTML("beforeend",`<small class="grNote grInfo">${E(SN[v])}</small>`);
  let hd=H.some(x=>x.v===v),sel=has(id,v),fc=Fo.find(x=>x.v===v);
  o.classList.toggle("grHide",hd&&!sel);o.classList.toggle("grBad",hd&&sel);o.classList.toggle("grLocked",!!fc);
  if(hd&&sel)o.insertAdjacentHTML("beforeend",`<small class="grNote">Proje kuralına aykırı — kurallara alınmadı.</small>`);
  if(fc){o.setAttribute("aria-disabled","true");o.insertAdjacentHTML("beforeend",`<small class="grLock lnNote" data-v="${E(String(v))}">🔗 Proje Geneli Kurallar › ${E(FI[fc.flag].label)}: ${E(fc.m)} — burada zorunlu. <button type="button" class="linkBtn" onclick="event.stopPropagation();${go(fc.flag)}">Kuralı düzenle →</button></small>`)}
  else if(!o.classList.contains("lnLock"))o.removeAttribute("aria-disabled")});
 soloDeco(el,f);cfDeco(el,id);
 let mine=C.filter(c=>c.id===id);if(!mine.length)return;
 let html=mine.map(c=>`<div class="cfWarn grWarn" role="note"><b>⚠ ${E(c.t||"Proje kuralıyla çelişiyor")}</b> ${E(c.m)} ${c.flag!==id?`<button type="button" class="linkBtn" onclick="${go(c.flag)}">Kuralı düzenle →</button>`:""} ${ackBtn(c)}</div>`).join("");
 let ex=el.querySelector(":scope>.explain");if(ex)ex.insertAdjacentHTML("afterend",html);else el.insertAdjacentHTML("afterbegin",html)});
 counter()}

function soloDeco(el,f){el.querySelectorAll(".grSoloN").forEach(x=>x.remove());if(!solo()||/^gr_/.test(f.id))return;
 let t=`<small class="grNote grInfo grSoloN">Tek kişilik dönemde: ${E(fbLabels())} <button type="button" class="linkBtn" onclick="event.stopPropagation();${go("gr_solo_fallback")}">Düzenle →</button></small>`;
 let os=TWO_O.filter(x=>x[0]===f.id).map(x=>x[1]);if(os.length)optEls(el,f).forEach(([v,o])=>{if(os.includes(v))o.insertAdjacentHTML("beforeend",t)});
 let whole=TWO_F.includes(f.id)||(!os.length&&twoText(f))||(f.type!=="multiselect"&&twoSel(f.id).length);
 if(whole){let b=`<div class="cfWarn grWarn grSolo grSoloN" role="note"><b>👥 Tek kişilik dönem</b> Bu karardaki iki kişi gerektiren kural ekibe geçince açılır; şimdilik: ${E(fbLabels())}. <button type="button" class="linkBtn" onclick="${go("gr_solo_fallback")}">Yerine geçen kontrolleri düzenle →</button></div>`;
  let ex=el.querySelector(":scope>.explain");if(ex)ex.insertAdjacentHTML("afterend",b);else el.insertAdjacentHTML("afterbegin",b)}}

/* G2a — çelişki sayacı */
function rawConflicts(){let a=conflicts().map(c=>({id:c.id,flag:c.flag,m:c.m,k:"Proje kuralı"})).concat(extra().map(c=>({id:c.id,flag:c.flag,t:c.t,m:c.m,k:c.k||"Uyarı"})));
 let b=typeof window.cfList==="function"?window.cfList().map(([x,y,m])=>({id:x,id2:y!==x?y:"",m,k:"Çelişki"})):[];return a.concat(b)}
function allConflicts(){return rawConflicts().filter(c=>!isAck(c))}
function ackedList(){let M=ackMap();return Object.keys(M).map(k=>({key:k,...M[k]}))}
window.grAck=function(b){if(!requireProject())return;let k=b.dataset.ack,M={...ackMap()};let d=new Date(),p=n=>String(n).padStart(2,"0");
 M[k]={d:d.getFullYear()+"-"+p(d.getMonth()+1)+"-"+p(d.getDate()),m:b.dataset.m,id:b.dataset.id};state.ackWarn=M;save();renderRules();let f=FI[b.dataset.id];if(f&&typeof refreshField==="function"&&document.querySelector('.field[data-field-id="'+f.id+'"]'))refreshField(f.id)};
window.grUnack=function(k){if(!requireProject())return;let M={...ackMap()};delete M[k];if(Object.keys(M).length)state.ackWarn=M;else delete state.ackWarn;save();renderRules();let m=document.getElementById("grCfMenu");if(m&&!m.hidden)m.innerHTML=menuHtml()};
let ackBusy=0;const _rAck=rule;rule=function(f){let r=_rAck.apply(this,arguments);if(!r||!f)return r;let L=ackedList().filter(x=>x.id===f.id);if(!L.length||ackBusy)return r;ackBusy=1;try{let K=new Set(rawConflicts().map(ackK));L=L.filter(x=>K.has(x.key))}finally{ackBusy=0}
 return L.length?r.replace(/\s*$/,"")+" Kabul edilmiş risk ("+L.map(x=>x.d+": "+x.m).join(" · ")+").":r};
function counter(){let bt=document.getElementById("grCfBtn");if(!bt){let acts=document.querySelector("header .actions");if(!acts)return;
  acts.insertAdjacentHTML("afterbegin",`<button class="btn grCfBtn" id="grCfBtn" type="button" hidden aria-haspopup="dialog" aria-expanded="false" aria-controls="grCfMenu" onclick="grCfToggle()"></button>`);bt=document.getElementById("grCfBtn")}
 let n=allConflicts().length,a=ackedList().length;bt.hidden=!n&&!a;bt.classList.toggle("grCfOk",!n);bt.innerHTML=n?`⚠ <span class="grCfTxt">Çelişkiler</span> <span class="grCfN">${n}</span>`:`✓ <span class="grCfTxt">Kabul edilen riskler</span> <span class="grCfN">${a}</span>`;bt.setAttribute("aria-label",n?"Çelişkiler "+n:"Kabul edilen riskler "+a);bt.title=n?n+" karar proje kuralı ya da başka bir kararla çelişiyor":a+" uyarı kabul edildi";
 let m=document.getElementById("grCfMenu");if(m&&!m.hidden){if(n||a)m.innerHTML=menuHtml();else grCfClose()}}
function menuHtml(){let L=allConflicts(),A=ackedList();return `<div class="grCfHead"><b>Çelişkiler (${L.length})</b><button type="button" class="grCfX" aria-label="Kapat" onclick="grCfClose()">✕</button></div><ol class="grCfList">${L.map(c=>{let f=FI[c.id],g=c.id2&&FI[c.id2];return `<li><span class="grCfK">${E(c.k)}</span><b>${E(f?path(f):c.id)}</b>${g?`<span class="grCfAlso">ve ${E(path(g))}</span>`:""}<p>${E(c.m)}</p><button type="button" class="linkBtn" onclick="grCfClose();${go(c.id)}">Karara git →</button>${g?` <button type="button" class="linkBtn" onclick="grCfClose();${go(c.id2)}">Diğer karara git →</button>`:""} <button type="button" class="linkBtn" data-ack="${E(ackK(c))}" data-id="${E(c.id)}" data-m="${E(c.m)}" onclick="grAck(this);let m=document.getElementById('grCfMenu');if(m)m.innerHTML=menuHtml()">Riski kabul et</button></li>`}).join("")}</ol>${A.length?`<div class="grAckHead"><b>Kabul edilmiş riskler (${A.length})</b></div><ol class="grCfList grAckList">${A.map(x=>{let f=FI[x.id];return `<li><span class="grCfK">${E(x.d)}</span><b>${E(f?path(f):x.id)}</b><p>${E(x.m)}</p>${f?`<button type="button" class="linkBtn" onclick="grCfClose();${go(x.id)}">Karara git →</button> `:""}<button type="button" class="linkBtn" onclick="grUnack(${E(JSON.stringify(x.key))})">Geri al</button></li>`}).join("")}</ol>`:""}`}
window.grCfToggle=function(){let m=document.getElementById("grCfMenu");if(m&&!m.hidden)return grCfClose();
 if(!m){document.body.insertAdjacentHTML("beforeend",`<div id="grCfMenu" class="grCfMenu" role="dialog" aria-label="Çelişkiler" hidden></div>`);m=document.getElementById("grCfMenu")}
 m.innerHTML=menuHtml();m.hidden=false;let bt=document.getElementById("grCfBtn"),r=bt.getBoundingClientRect();m.style.top=(r.bottom+8)+"px";m.style.right=Math.max(8,innerWidth-r.right)+"px";bt.setAttribute("aria-expanded","true");m.querySelector("button")?.focus()};
window.grCfClose=function(){let m=document.getElementById("grCfMenu");if(m)m.hidden=true;let bt=document.getElementById("grCfBtn");if(bt)bt.setAttribute("aria-expanded","false")};
document.addEventListener("keydown",e=>{if(e.key==="Escape"){let m=document.getElementById("grCfMenu");if(m&&!m.hidden){grCfClose();document.getElementById("grCfBtn")?.focus()}}});
document.addEventListener("click",e=>{let m=document.getElementById("grCfMenu");if(m&&!m.hidden&&!m.contains(e.target)&&!e.target.closest("#grCfBtn"))grCfClose()});

const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);deco();return r};
const _rr=renderRules;renderRules=function(){let r=_rr.apply(this,arguments);deco();return r};
if(typeof refreshField==="function"){const _rfi=refreshField;refreshField=function(){let r=_rfi.apply(this,arguments);deco();return r}}
window.grSolo=solo;window.grTwoItems=twoItems;window.grConflicts=conflicts;window.grAllConflicts=allConflicts;window.grAcked=ackedList;window.grAckKey=ackK;window.grHidden=id=>hidden(id).map(x=>x.v);window.grForced=forced;
if(document.readyState!=="loading")setTimeout(deco,0);else document.addEventListener("DOMContentLoaded",()=>setTimeout(deco,0));
})();
