// cortex.onurkenar.com — ana sayfa ve ayrı veri dosyaları önceden sıkıştırılmış olarak sunulur.
// Neden (2026-11-07): 22 MB'lık index.html'i Cloudflare her istekte anlık sıkıştırırken saniyede ~6 KB'a düşüyordu
// (sıkıştırmasız 116 KB/s, karşılaştırma cdnjs 1,3 MB/s). yayinla.sh yayın sırasında index.html.br ve
// index.html.gz üretir, src/etag.js'e içerik özetini yazar; bu Worker tarayıcının desteklediği sürümü
// olduğu gibi (encodeBody: "manual") gönderir, ETag ile değişmeyen sayfada 304 döner.
// 2026-12-16 (Performans Faz 2): skill dizini, skill kataloğu ve departman akışları yayında ayrı dosyalardır
// (veri_bol.py: /data/<ad>.<md5 ilk 12>.json + .br / .gz). Ad içerikten türediği için dosya değişmez: uzun önbellek
// (immutable), aynı önceden sıkıştırma ve kenar önbelleği. Sayfa bunları ilk boyamadan sonra arka planda indirir.
// Diğer bütün yollar statik dosya olarak (ASSETS) sunulur; güvenlik başlıkları public/_headers ile aynı tutulmalı.
import { ETAG } from "./etag.js";

const SEC = {
  "X-Content-Type-Options": "nosniff",
  "Referrer-Policy": "strict-origin-when-cross-origin",
  "Content-Security-Policy": "frame-ancestors 'none'",
  "X-Frame-Options": "DENY",
  "Permissions-Policy": "camera=(), microphone=(self), geolocation=()",
  "Strict-Transport-Security": "max-age=31536000",
};
const DATA_RE = /^\/data\/[A-Za-z]+\.[0-9a-f]{12}\.json$/;

// Önceden sıkıştırılmış dosyayı gönderir. file: Worker'ın okuyacağı ham yol (.br / .gz eki eklenir), tag: ETag gövdesi,
// type / cacheControl: yanıt başlıkları. Kenar önbelleği anahtarı tag'i taşır; her yayında kendiliğinden yenilenir.
async function sendPre(request, env, ctx, file, tag0, type, cacheControl) {
  const url = new URL(request.url);
  if (request.method !== "GET" && request.method !== "HEAD") {
    return new Response("Method Not Allowed", { status: 405, headers: { Allow: "GET, HEAD", ...SEC } });
  }
  // Cloudflare Worker'a Accept-Encoding'i normalleştirilmiş verir; istemcinin gerçek başlığı cf.clientAcceptEncoding'te.
  const ae = (request.cf && request.cf.clientAcceptEncoding) ?? request.headers.get("Accept-Encoding") ?? "";
  const enc = /\bbr\b/i.test(ae) ? "br" : /\bgzip\b/i.test(ae) ? "gzip" : "";
  const tag = `"${tag0}${enc ? "-" + enc : ""}"`;
  const h = new Headers(SEC);
  h.set("Content-Type", type);
  // no-transform: Cloudflare yanıtı açıp yeniden sıkıştırmasın (yoksa hazır .br yerine anlık sıkıştırma yapıp ETag'i siliyordu).
  h.set("Cache-Control", cacheControl);
  h.set("ETag", tag);
  h.set("Vary", "Accept-Encoding");
  const inm = request.headers.get("If-None-Match");
  if (inm && inm.split(",").map((s) => s.trim().replace(/^W\//, "")).includes(tag)) {
    return new Response(null, { status: 304, headers: h });
  }
  if (enc) h.set("Content-Encoding", enc);
  const send = (body) => new Response(request.method === "HEAD" ? null : body, { status: 200, headers: h, encodeBody: enc ? "manual" : "automatic" });
  // Kenar önbelleği: statik dosya deposu büyük dosyayı ~200 KB/s veriyordu; hazır sürüm PoP önbelleğinde tutulur.
  // Saklanan gövde ham bayttır (Content-Encoding'siz).
  const cache = caches.default;
  const key = new Request(`${url.origin}/__cortex-cache/${tag0}/${enc || "identity"}`);
  const hit = await cache.match(key);
  if (hit) return send(hit.body);
  const src = file + (enc === "br" ? ".br" : enc === "gzip" ? ".gz" : "");
  const r = await env.ASSETS.fetch(new Request(new URL(src, url.origin), { method: "GET" }));
  if (!r.ok) return null;
  const [a, b] = r.body.tee();
  ctx.waitUntil(cache.put(key, new Response(b, { headers: { "Content-Type": "application/octet-stream", "Cache-Control": "public, max-age=31536000, immutable" } })).catch(() => {}));
  return send(a);
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const p = url.pathname;
    if (p === "/" || p === "/index.html") {
      const r = await sendPre(request, env, ctx, "/index.html", ETAG, "text/html; charset=utf-8", "public, max-age=0, must-revalidate, no-transform");
      return r || env.ASSETS.fetch(request);
    }
    if (DATA_RE.test(p)) {
      // ad = data/<ad>.<özet>.json → kenar önbelleği anahtarı için "data-<ad>.<özet>"
      const r = await sendPre(request, env, ctx, p, "data-" + p.slice(6, -5), "application/json; charset=utf-8", "public, max-age=31536000, immutable, no-transform");
      if (r) return r;
      return new Response("Not Found", { status: 404, headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store", ...SEC } });
    }
    return env.ASSETS.fetch(request);
  },
};
