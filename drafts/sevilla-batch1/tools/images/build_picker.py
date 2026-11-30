"""Collect gate survivors (B and A both YES), download ~1600 px copies, write data.json for make-image-picker.py."""
import json, os, sys, io, urllib.request
from PIL import Image
R, OUT = sys.argv[1], sys.argv[2]
UA = "AtlasCatalog/1.0 (image sourcing; github.com/ehky2882/TRAVEL-GUIDED-TOUR)"
c = json.load(open(f"{R}/cands.json")); sl = json.load(open(f"{R}/shortlist.json"))
drop = json.load(open(f"{R}/drop.json")) if os.path.exists(f"{R}/drop.json") else {}
os.makedirs(f"{OUT}/img", exist_ok=True)
data, summary = [], []
for n in sorted(sl):
    d = c[n]; imgs = []; k = 0
    for i in sl[n]:
        x = d["cands"][i]
        if not (x.get("B") and x.get("A")) or i in drop.get(n, []): continue
        k += 1; code = f"{n}-{k}"; f = f"img/{code}.jpg"
        if not os.path.exists(f"{OUT}/{f}"):
            try:
                if x["src"] == "Public domain": b = open(x["prev"], "rb").read()
                else:
                    b = urllib.request.urlopen(urllib.request.Request(x["dl"], headers={"User-Agent": UA}), timeout=60).read()
                im = Image.open(io.BytesIO(b)).convert("RGB"); im.thumbnail((1600, 1600)); im.save(f"{OUT}/{f}", "JPEG", quality=84)
            except Exception as e:
                print("download failed", n, i, e); k -= 1; continue
        imgs.append(dict(code=code, f=f, w=x["w"], h=x["h"], lic={"Unsplash": "Unsplash", "Pexels": "Pexels"}.get(x["src"], "Public domain"),
                         credit=False, by=x["by"], src_page=x["page"], cand=i))
    summary.append((n, d["title"], len(imgs)))
    if imgs: data.append(dict(num=n, slug=d["slug"], title=d["title"], imgs=imgs))
json.dump(data, open(f"{OUT}/data.json", "w"), indent=1, ensure_ascii=False)
for s in summary: print(*s)
print("photos", sum(len(d["imgs"]) for d in data), "tours", len(data))
