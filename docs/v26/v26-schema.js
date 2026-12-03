/* v26-schema — seçenek grup süzgeçleri veriden (2026-11-29, kullanıcı isteği: "Schema türleri için gerekli geliştirmeleri
   detaylı şekilde yap, verilen kararlara göre türler seçilebilmeli").
   DATA.optGroups {alan id: {anahtar: [ad, [değerler]]}} V26'nın OPT_GROUPS tablosuna (window.OPT_GROUPS — V26 betiği kapalı
   kapsamda olduğu için docs/schema/schema_ekle.py o satıra kanca ekler) eklenir (Proje Türü'ndeki gibi çipler).
   Alanda recommend varsa başa dinamik "Kararlarınıza uygun" süzgeci eklenir: değerleri her çizimde alanın recommend
   kaynaklarından (görünür ve verilmiş kararlar) hesaplanır — recNote ile aynı eşleme. Yalnız görünüm; veri, kural ve kayıt
   değişmez. Test kancası: window.optRec(alan id). */
(function () {
  var OG = window.OPT_GROUPS;
  if (!OG || typeof OG !== "object" || !DATA.optGroups) return;
  function recVals(f) {
    var out = [];
    [].concat(f.recommend || []).forEach(function (m) {
      var src = FI[m.field];
      if (!src || !shown(src)) return;
      var sv = state[m.field];
      (Array.isArray(sv) ? sv : [sv]).forEach(function (k) {
        (m.map[k] || []).forEach(function (x) {
          if (out.indexOf(x) < 0 && opts(f).some(function (o) { return o.value === x; })) out.push(x);
        });
      });
    });
    return out;
  }
  Object.keys(DATA.optGroups).forEach(function (fid) {
    var f = FI[fid], src = DATA.optGroups[fid], g = {};
    if (!f) return;
    if (f.recommend) Object.defineProperty(g, "rec", { enumerable: true, get: function () { return ["Kararlarınıza uygun", recVals(f)]; } });
    Object.keys(src).forEach(function (k) { g[k] = src[k]; });
    OG[fid] = g;
  });
  window.optRec = function (fid) { return FI[fid] ? recVals(FI[fid]) : []; };
})();
/* ---- Tür bilgisi satırı (2026-12-03, kullanıcı isteği: "her türün yanına kısa açıklama ve ipucu ekle: hangi türün alt türü olduğu ve
   Google'da zengin sonuç desteği"). Seçenekteki schemaInfo {up, g yes / limited / no, gn not, tip} kartta açıklamanın altına
   çizilir (docs/schema/kaynak.py › SX). Kart sırası opts(f) sırasıdır (V26 optFilter ile aynı eşleme). Yalnız görünüm; kural,
   prompt ve kayıt değişmez. Metin kartın textContent'ine girdiği için seçenek araması "LocalBusiness" yazınca alt türleri de bulur. */
(function () {
  if (window.SX_CORE) return; window.SX_CORE = 1;
  var GL = { yes: "Google: destekleniyor", limited: "Google: kısıtlı", no: "Google: zengin sonuç yok" };
  if (!document.getElementById("v26-schema-css")) {
    var st = document.createElement("style"); st.id = "v26-schema-css";
    st.textContent = ".sxInfo{margin:8px 0 2px;display:flex;flex-wrap:wrap;gap:5px;align-items:center;font-size:12px;line-height:1.35}" +
      ".sxInfo .sxUp,.sxInfo .sxG{display:inline-block;padding:2px 7px;border-radius:999px;border:1px solid var(--line,#dfe3ea);background:var(--surface,#fff);color:var(--muted,#5b6472);white-space:normal}" +
      ".sxInfo .sxG.yes{border-color:#9fd5b3;background:#ecf8f0;color:#1d6b3a}.sxInfo .sxG.limited{border-color:#efd48f;background:#fff8e6;color:#7a5600}.sxInfo .sxG.no{border-color:#d9dde4;background:#f4f5f7;color:#5b6472}" +
      ".sxInfo .sxTip{flex-basis:100%;color:var(--text,#1f2630)}.sxInfo .sxTip b{font-weight:700}" +
      "[data-theme=dark] .sxInfo .sxG.yes{background:#123222;border-color:#2c6b45;color:#9be0b4}[data-theme=dark] .sxInfo .sxG.limited{background:#33280c;border-color:#7a5f1c;color:#f0cf7c}[data-theme=dark] .sxInfo .sxG.no{background:#1e232b;border-color:#3a414c;color:#aab3c0}";
    document.head.appendChild(st);
  }
  function infoHtml(x) {
    var g = GL[x.g] ? '<span class="sxG ' + x.g + '">' + E(GL[x.g] + (x.gn ? " — " + x.gn : "")) + "</span>" : "";
    var up = x.up, t = up, also = "";
    if (up.indexOf("özelliği") < 0) {
      var m = up.match(/\s*\(ayrıca ([^)]+)\)\s*$/); if (m) { also = m[1]; up = up.slice(0, m.index); }
      var P = up.split(" › "); t = (P.length > 1 ? P[P.length - 2] : "Thing") + " alt türü" + (also ? " · ayrıca " + also.split(" › ").pop() : "");
    }
    return '<div class="sxInfo"><span class="sxUp" title="' + E("schema.org: Thing › " + x.up) + '">' + E(t) + "</span>" + g +
      (x.tip ? '<span class="sxTip"><b>İpucu:</b> ' + E(x.tip) + "</span>" : "") + "</div>";
  }
  function deco() {
    try {
      document.querySelectorAll('.field[data-field-id]').forEach(function (fe) {
        var f = FI[fe.getAttribute("data-field-id")]; if (!f || !Array.isArray(f.options)) return;
        var L = opts(f); if (!L.some(function (o) { return o && o.schemaInfo; })) return;
        fe.querySelectorAll(":scope .options > .option").forEach(function (el, k) {
          var o = L[k]; if (!o || !o.schemaInfo || el.querySelector(":scope > .sxInfo")) return;
          var p = el.querySelector(":scope > p"); var d = document.createElement("div"); d.innerHTML = infoHtml(o.schemaInfo);
          (p || el.querySelector(":scope > b")).insertAdjacentElement("afterend", d.firstChild);
        });
      });
    } catch (e) {}
  }
  var _rf = renderFields; renderFields = function () { var r = _rf.apply(this, arguments); deco(); return r; };
  if (typeof refreshField === "function") { var _rfi = refreshField; refreshField = function () { var r = _rfi.apply(this, arguments); deco(); return r; }; }
  window.sxDeco = deco;
})();
