"""Phase 1: collect candidate metadata from Unsplash, Pexels, Commons (PD/CC0 only).
Usage: python3 -I search.py <outdir>"""
import json, os, sys, time, re, urllib.request, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from venues_img import V
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UK, PK = os.environ["UNSPLASH_KEY"], os.environ["PEXELS_KEY"]
UA = "AtlasCatalog/1.0 (image sourcing; contact via github.com/ehky2882/TRAVEL-GUIDED-TOUR)"
def get(url, headers=None):
    r = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(r, timeout=40) as f:
        return json.load(f), dict(f.headers)
def big(w, h): return w and h and min(w, h) >= 900 and max(w, h) >= 1200
def text_ok(tokens, *texts):
    if tokens is None: return True
    t = " ".join(x or "" for x in texts).lower().replace("-", " ")
    return any(k in t for k in tokens)
res = json.load(open(f"{OUT}/cands.json")) if os.path.exists(f"{OUT}/cands.json") else {}
for num, slug, title, queries, tokens, desc, alike in V:
    if num in res and res[num].get("done"): continue
    c = []; seen = set()
    if num in os.environ.get("LOOSE","").split(","): tokens = None
    loose = tokens is None
    uq = [] if os.environ.get("SKIP_U") else (queries if loose else queries[:1])
    for q in uq:
        qq = q if re.search(r"sevill|seville", q, re.I) else q + " Seville"
        try:
            d, h = get("https://api.unsplash.com/search/photos?" + urllib.parse.urlencode({"query": qq, "per_page": 30}),
                       {"Authorization": f"Client-ID {UK}"})
            print("unsplash left", h.get("X-Ratelimit-Remaining") or h.get("x-ratelimit-remaining"), file=sys.stderr)
        except Exception as e:
            print(num, "unsplash ERR", e, file=sys.stderr); d = {"results": []}
        for p in d["results"]:
            tags = " ".join(t.get("title", "") for t in p.get("tags", []))
            if p["id"] in seen: continue
            seen.add(p["id"])
            if not big(p["width"], p["height"]): continue
            if not text_ok(tokens, p.get("description"), p.get("alt_description"), p.get("slug"), tags): continue
            c.append(dict(src="Unsplash", id=p["id"], w=p["width"], h=p["height"], by=p["user"]["name"],
                          page=p["links"]["html"], dl=p["urls"]["raw"] + "&w=1600&q=80&fm=jpg",
                          track=p["links"]["download_location"],
                          text=(p.get("description") or "") + " | " + (p.get("alt_description") or "") + " | " + tags))
    for q in queries:
        qq = q if re.search(r"sevill|seville", q, re.I) else q + " Seville"
        try:
            d, _ = get("https://api.pexels.com/v1/search?" + urllib.parse.urlencode({"query": qq, "per_page": 40}),
                       {"Authorization": PK})
        except Exception as e:
            print(num, "pexels ERR", e, file=sys.stderr); d = {"photos": []}
        for p in d.get("photos", []):
            k = f"px{p['id']}"
            if k in seen: continue
            seen.add(k)
            if not big(p["width"], p["height"]): continue
            if not text_ok(tokens, p.get("alt"), p.get("url")): continue
            c.append(dict(src="Pexels", id=str(p["id"]), w=p["width"], h=p["height"], by=p["photographer"],
                          page=p["url"], dl=p["src"]["original"] + "?auto=compress&cs=tinysrgb&w=1600",
                          text=(p.get("alt") or "") + " | " + p["url"]))
    for q in ([] if os.environ.get("SKIP_C") else queries[:2]):
        qq = re.sub(r"\s*(Seville|Sevilla)\s*", " ", q).strip() + " Sevilla"
        time.sleep(1.6)
        try:
            d, _ = get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
                "action": "query", "format": "json", "generator": "search", "gsrsearch": qq + " filetype:bitmap",
                "gsrnamespace": 6, "gsrlimit": 40, "prop": "imageinfo",
                "iiprop": "url|size|extmetadata", "iiurlwidth": 1600}))
        except Exception as e:
            print(num, "commons ERR", e, file=sys.stderr); d = {}
        for pg in (d.get("query", {}).get("pages", {}) or {}).values():
            ii = (pg.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
            lic = (md.get("License", {}).get("value") or "").lower()
            if not (lic.startswith("pd") or lic.startswith("cc0")): continue
            k = pg["title"]
            if k in seen: continue
            seen.add(k)
            if not big(ii.get("width"), ii.get("height")): continue
            dsc = re.sub("<[^>]+>", " ", md.get("ImageDescription", {}).get("value", ""))[:400]
            if not text_ok(tokens, pg["title"], dsc): continue
            artist = re.sub("<[^>]+>", "", md.get("Artist", {}).get("value", "")).strip()[:60] or "Wikimedia Commons"
            c.append(dict(src="Public domain", id=pg["title"], w=ii["width"], h=ii["height"], by=artist,
                          page=ii.get("descriptionurl"), dl=ii.get("thumburl"), text=pg["title"] + " | " + dsc))
    res[num] = dict(slug=slug, title=title, cands=c, done=True)
    print(num, slug, len(c), {s: sum(1 for x in c if x["src"] == s) for s in ("Unsplash", "Pexels", "Public domain")}, flush=True)
    json.dump(res, open(f"{OUT}/cands.json", "w"), indent=1)
