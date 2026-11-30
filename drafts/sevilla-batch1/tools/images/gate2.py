"""Run Gate B then Gate A (two separate calls) on the shortlist only, paced for a 15 RPM quota.
A quota failure is never recorded as a verdict: the call waits and retries."""
import json, os, sys, time, base64, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from venues_img import V
from prompts import GA, GB
R = sys.argv[1]; GK = os.environ["GEMINI_KEY"]; MODEL = "gemini-3.5-flash-lite"
meta = {v[0]: v for v in V}
c = json.load(open(f"{R}/cands.json")); sl = json.load(open(f"{R}/shortlist.json"))
last = [0.0]
def ask(img, prompt):
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(img).decode()}},
                                    {"text": prompt}]}], "generationConfig": {"temperature": 0}}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={GK}"
    while True:
        wait = 4.3 - (time.time() - last[0])
        if wait > 0: time.sleep(wait)
        last[0] = time.time()
        try:
            r = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(r, timeout=90) as f: d = json.load(f)
            t = "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"]).strip().upper()
            return t.startswith("YES"), t[:20]
        except urllib.error.HTTPError as e:
            msg = e.read()[:200]
            if e.code == 429 and b"PerDay" in msg: raise SystemExit("DAILY QUOTA EXHAUSTED — stopping; verdicts so far are saved")
            time.sleep(30 if e.code == 429 else 5)
        except Exception: time.sleep(5)
for n, idx in sl.items():
    for i in idx:
        x = c[n]["cands"][i]
        if not x.get("prev"): print(n, i, "NO PREVIEW"); continue
        img = open(x["prev"], "rb").read()
        if "B" not in x: x["B"], x["Braw"] = ask(img, GB(meta[n][5], meta[n][6]))
        if x["B"] and "A" not in x: x["A"], x["Araw"] = ask(img, GA)
        print(n, i, x["src"], "B", x["B"], "A", x.get("A"), flush=True)
        json.dump(c, open(f"{R}/cands.json", "w"), indent=1)
