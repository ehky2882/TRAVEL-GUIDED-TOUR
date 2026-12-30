"""Writes the clean and TTS-safe .md and .txt for all 52 tours into ../scripts, plus README and coordinates.tsv.
Edit the t*.py modules (text), respell.py (pronunciation) or sources.py, then run: python3 build.py"""
import importlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import TOURS
from respell import RESPELL
from sources import SRC
MODS = [("Stay","t1_stay"),("Dine","t2_dine"),("Drink","t3_drink"),("Shop","t4_shop"),("Visit","t5_visit"),("Observe","t6_observe")]
CAT = {}
for c, m in MODS:
    n = len(TOURS); importlib.import_module(m)
    for t in TOURS[n:]: CAT[t["slug"]] = c
OUT = os.path.join(os.path.dirname(HERE), "scripts"); os.makedirs(OUT, exist_ok=True)
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
two = lambda n: ONES[n] if n < 20 else TENS[n//10] + ("" if n % 10 == 0 else "-" + ONES[n % 10])
def num(n): return two(n) if n < 100 else ONES[n//100] + " hundred" + ("" if n % 100 == 0 else " and " + two(n % 100))
def year(y):
    if 2000 <= y <= 2009: return "two thousand" + ("" if y == 2000 else " and " + ONES[y-2000])
    hi, lo = divmod(y, 100)
    return two(hi) + (" hundred" if lo == 0 else " oh " + ONES[lo] if lo < 10 else " " + two(lo))
def say(t):
    t = re.sub(r"\bExpo 58\b", "Expo fifty-eight", t)
    t = re.sub(r"\b(1[0-9]{3}|20[0-9]{2})\b", lambda m: year(int(m[1])), t)
    return re.sub(r"(?<![\w])\d{1,3}(?![\w])", lambda m: num(int(m[0])), t)
KEYS = sorted(RESPELL, key=len, reverse=True)
PAT = re.compile(r"(?<![\w-])(" + "|".join(re.escape(k) for k in KEYS) + r")(?![\w-])")
def tts(text):
    used = {}
    def sub(m): used[m[1]] = RESPELL[m[1]]; return RESPELL[m[1]]
    t = PAT.sub(sub, text.replace("[beat]", ""))
    t = say(t)
    t = re.sub(r"(?<=\w)-(?=\w)", " ", t).replace('"', "").replace(" — ", ", ").replace(":", ",")
    t = re.sub(r"(^|[.!?]\s+|\n)([a-z])", lambda m: m[1] + m[2].upper(), t)
    t = re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"
    bad = re.findall(r".{0,15}(?:[\[\]<>*#_0-9\-—]|\b[A-Z]{2,}\b|[^\x00-\x7f’]).{0,10}", t)
    if bad: print("  CHECK", bad)
    return t, used
rows = []
for t in TOURS:
    clean = say(t["body"]) + "\n"; safe, used = tts(t["body"]); s = t["slug"]; w = len(clean.split())
    p = lambda e, x: open(f"{OUT}/{s}{e}", "w").write(x)
    secs = round(w/155*60/10)*10
    md = (f"# {t['title']} — {t['subtitle']}\n\n**Address:** {t['address']} · **Coordinate (WGS-84):** {t['coord']} · "
          f"**Length:** {w} words, about {secs//60}:{secs%60:02d}\n\n---\n\n{clean}\n---\n\n## Sources read before writing\n\n")
    md += "\n".join(f"- [{SRC[k][0]}]({SRC[k][1]})" for k in t["sources"])
    md += f"\n\n## Fact-check notes\n\n{t['notes']}\n\n## Pronunciation (used in the TTS version)\n\n| Word | Respelled as |\n|---|---|\n"
    md += "\n".join(f"| {a} | {b} |" for a, b in sorted({t['title']: t['tts_title'], **used}.items())) + "\n"
    p(".txt", clean); p(".md", md); p("_TTS.txt", safe); p("_TTS.md", f"# {t['tts_title']}\n\n{safe}")
    rows.append((CAT[s], s, t["title"], t["coord"], t["address"], w))
with open(os.path.join(HERE, "..", "coordinates.tsv"), "w") as f:
    f.write("category\tslug\tgoogle_maps_name\tlat\tlng\taddress\n")
    for c, s, n, xy, a, w in rows: f.write(f"{c}\t{s}\t{n}\t{xy.replace(', ', chr(9))}\t{a}\n")
R = """# Brussels batch 1: 52 single-stop audio tours

Staged scripts, no audio or images yet, not wired into the catalogue. Each place is its own tour, with four files in
`scripts/`: `<slug>.txt` (clean), `<slug>.md` (clean, with address, coordinate, sources, notes and pronunciation),
`<slug>_TTS.txt` and `<slug>_TTS.md` (respelled, no `[beat]`). The files are generated: edit `tools/` and run
`python3 tools/build.py`. `coordinates.tsv` has every pin (Google Maps, WGS-84).

## Check before recording

- Hôtel Espérance now sells daytime rooms only, not overnight stays.
- CBR Building already exists in the catalogue as a link pin (a place question for the owner).
- Mix Brussels and Royale Belge are the same building; Bozar, BNP Paribas Fortis and Galerie Ravenstein are neighbours.
- La Fleur en Papier Doré reopened in 2023 after a bankruptcy: confirm it is trading.
- Cité Moderne is under restoration, planned to 2032.
- Directions on the pavement were written from maps, photographs and published descriptions, and need a listen on site.
- Some connecting details (nearby walks, well-known local lore) are general knowledge rather than from the listed pages.

"""
R += "| # | Category | Tour | Coordinate | Words |\n|---|---|---|---|---|\n" + "\n".join(f"| {i} | {c} | [{n}](scripts/{s}.md) | {xy} | {w} |" for i,(c,s,n,xy,a,w) in enumerate(rows,1)) + "\n"
open(os.path.join(HERE, "..", "README.md"), "w").write(R)
print(len(rows), "tours", min(r[5] for r in rows), max(r[5] for r in rows), "words")
