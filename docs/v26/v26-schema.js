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
