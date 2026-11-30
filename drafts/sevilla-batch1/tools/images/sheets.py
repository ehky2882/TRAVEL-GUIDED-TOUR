"""Download all previews (no Gemini) and build labelled review sheets for my own look."""
import json, os, sys, io, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
R = sys.argv[1]; UA = "AtlasCatalog/1.0 (image sourcing; github.com/ehky2882/TRAVEL-GUIDED-TOUR)"
c = json.load(open(f"{R}/cands.json")); os.makedirs(f"{R}/prev", exist_ok=True); os.makedirs(f"{R}/sheets", exist_ok=True)
def dl(job):
    n, i, x = job; p = f"{R}/prev/{n}-{i:03d}.jpg"
    if os.path.exists(p): x["prev"] = p; return
    url = x["dl"]
    if x["src"] == "Unsplash": url = url.replace("&w=1600", "&w=900")
    if x["src"] == "Pexels": url = url.replace("w=1600", "w=900")
    for k in range(4):
        try:
            if x["src"] == "Public domain": time.sleep(1.6)
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as f: b = f.read()
            im = Image.open(io.BytesIO(b)).convert("RGB"); im.thumbnail((900, 900)); im.save(p, "JPEG", quality=82)
            x["prev"] = p; return
        except Exception as e: time.sleep(3 * (k + 1)); x["err"] = str(e)[:80]
jobs = [(n, i, x) for n, d in c.items() for i, x in enumerate(d["cands"])]
pd = [j for j in jobs if j[2]["src"] == "Public domain"]; rest = [j for j in jobs if j[2]["src"] != "Public domain"]
with ThreadPoolExecutor(10) as ex: list(ex.map(dl, rest))
for j in pd: dl(j)
json.dump(c, open(f"{R}/cands.json", "w"), indent=1)
font = ImageFont.load_default(size=28)
TW, TH, COLS, PER = 360, 270, 5, 25
for n, d in sorted(c.items()):
    xs = [(i, x) for i, x in enumerate(d["cands"]) if x.get("prev")]
    for s in range(0, len(xs), PER):
        chunk = xs[s:s + PER]; rows = (len(chunk) + COLS - 1) // COLS
        sheet = Image.new("RGB", (COLS * TW, rows * TH), "white"); dr = ImageDraw.Draw(sheet)
        for k, (i, x) in enumerate(chunk):
            im = Image.open(x["prev"]); im.thumbnail((TW - 6, TH - 6))
            ox, oy = (k % COLS) * TW, (k // COLS) * TH; sheet.paste(im, (ox + 3, oy + 3))
            dr.rectangle([ox + 3, oy + 3, ox + 60, oy + 36], fill="yellow"); dr.text((ox + 6, oy + 4), str(i), fill="black", font=font)
        sheet.save(f"{R}/sheets/{n}-{s // PER}.jpg", quality=70)
print("sheets", len(os.listdir(f"{R}/sheets")), "errors", sum(1 for _, _, x in jobs if not x.get("prev")))
