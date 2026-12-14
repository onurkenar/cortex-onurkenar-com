# -*- coding: utf-8 -*-
"""Sürüm yenilikleri (2026-12-14, kullanıcı isteği: "güncelleme ile birlikte gelen yenilikleri de bu ekranda göster").
Kayıt: yayin/yenilikler.json — [{v:"26.59", tarih:"2026-12-14", commit:"<kısa hash>", notlar:["…", …]}, …] (en yenisi başta).
Notlar git commit başlıklarından türer: bir önceki kaydın commit'inden HEAD'e kadar, "Yayın:" ve "Merge" ile başlayanlar
hariç. Elle not yazmak için yayından önce YENILIKLER="madde 1 | madde 2" ortam değişkeni (commit başlıklarının yerine geçer).
Kullanım:
  python3 -I yenilikler.py ekle <surum.json> <yenilikler.json> <önceki sürüm>   (yayinla.sh; sürüm değiştiyse kayıt ekler)
  python3 -I yenilikler.py gecmis <yenilikler.json>                            (geçmişi git kayıtlarından bir kez kurar)"""
import json, os, re, subprocess, sys, time
def git(*a):
    return subprocess.run(["git"] + list(a), capture_output=True, text=True, check=True).stdout
def temiz(s):  # geliştiriciye yönelik parantez içleri ("(HTML ve CLAUDE.md)", "(kaynaklar)", "(v26-initfix)") atılır
    return re.sub(r"\s*\((?:HTML|CLAUDE\.md|kaynaklar|v26-)[^)]*\)", "", s).strip()
def skip(s):
    return not s.strip() or re.match(r"(Yayın|Merge)\b", s)
def load(p):
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []
def save(p, L):
    json.dump(L, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
cmd = sys.argv[1]
if cmd == "gecmis":
    P = sys.argv[2]
    rows = [l.split("\t", 3) for l in git("log", "--reverse", "--format=%h\t%ad\t%s", "--date=short").splitlines()]
    L, buf = [], []
    for h, d, s in rows:
        m = re.search(r"sürüm kaydı v?(\d+\.\d+)", s)
        if m:
            L.append({"v": m.group(1), "tarih": d, "commit": h, "notlar": buf or ["Küçük düzeltmeler ve iyileştirmeler"]})
            buf = []
        elif not skip(s) and L is not None:
            buf.append(temiz(s))
    L.reverse(); save(P, L); print("yenilikler: %d sürüm kaydı yazıldı (son v%s)" % (len(L), L[0]["v"] if L else "—"))
elif cmd == "ekle":
    J, P, prev = sys.argv[2], sys.argv[3], sys.argv[4]
    v = json.load(open(J, encoding="utf-8"))["surum"]
    L = load(P)
    if v == prev or any(e["v"] == v for e in L):
        print("yenilikler: v%s için yeni kayıt yok" % v); sys.exit(0)
    try:
        head = git("rev-parse", "--short", "HEAD").strip()
    except Exception:  # git yoksa yayın durmasın
        head = ""
    elle = [x.strip() for x in os.environ.get("YENILIKLER", "").split("|") if x.strip()]
    if elle:
        notes = elle
    else:
        since = L[0]["commit"] if L else ""
        rng = (since + "..HEAD") if since else "-20"
        try:
            notes = [temiz(s) for s in reversed(git("log", "--format=%s", rng).splitlines()) if not skip(s)]
        except Exception:
            notes = []
    L.insert(0, {"v": v, "tarih": time.strftime("%Y-%m-%d"), "commit": head, "notlar": notes or ["Küçük düzeltmeler ve iyileştirmeler"]})
    save(P, L); print("yenilikler: v%s — %d madde" % (v, len(L[0]["notlar"])))
