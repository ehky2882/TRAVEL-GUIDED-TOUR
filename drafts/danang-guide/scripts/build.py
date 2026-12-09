"""Write clean + TTS-safe .md and .txt for each tour in tours.py (or the module named on the command line,
e.g. `python3 build.py tours_bronx`)."""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MOD = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else "tours")
TOURS = MOD.TOURS

# A module may name its own output folder (e.g. tours_la writes to drafts/bourdain-la/).
OUT = getattr(MOD, "OUT", None) or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(OUT, exist_ok=True)
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()

def two(n):
    if n < 20: return ONES[n]
    return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])

def year(y):
    if 2000 <= y <= 2009: return "two thousand" + ("" if y == 2000 else " and " + ONES[y - 2000])
    hi, lo = divmod(y, 100)
    if lo == 0: return two(hi) + " hundred"
    return two(hi) + " " + ("oh " + ONES[lo] if lo < 10 else two(lo))

def tts(text, respell):
    t = text.replace("[beat]", "").replace("…", ",")
    t = re.sub(r"\b(1[0-9]{3}|20[0-9]{2})s\b", lambda m: year(int(m.group(1))).rsplit(" ", 1)[0] + " " +
               {"ten": "tens", "twenty": "twenties", "thirty": "thirties", "forty": "forties", "fifty": "fifties",
                "sixty": "sixties", "seventy": "seventies", "eighty": "eighties", "ninety": "nineties"}.get(
                   year(int(m.group(1))).rsplit(" ", 1)[1], year(int(m.group(1))).rsplit(" ", 1)[1]), t)
    t = re.sub(r"\b(1[0-9]{3}|20[0-9]{2})\b", lambda m: year(int(m.group(1))), t)
    for k in sorted(respell, key=len, reverse=True):
        t = re.sub(r"(?<![\w-])" + re.escape(k) + r"(?![\w-])", respell[k], t)
    t = re.sub(r':\s*"', '. ', t)                  # a quote introduced by a colon becomes its own sentence
    t = t.replace(" — ", ", ").replace("—", ", ").replace(":", ",")
    t = re.sub(r"(?<=\w)-(?=\w)", " ", t)          # no hyphens
    t = t.replace('"', "")                         # no quote marks
    t = re.sub(r"(^|[.!?]\s+|\n)([a-z])", lambda m: m.group(1) + m.group(2).upper(), t)
    t = re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"
    assert not re.search(r"[\[\]<>*#_0-9]", t), re.findall(r".{20}[\[\]<>*#_0-9].{5}", t)
    caps = re.findall(r"\b[A-ZÀ-Ỹ]{2,}\b", t)
    assert not caps, caps
    return t

for tr in TOURS:
    clean = tr["body"].strip() + "\n"
    safe = tts(clean, tr["respell"])
    s = tr["slug"]
    words = len(clean.split())
    open(f"{OUT}/{s}.txt", "w").write(clean)
    open(f"{OUT}/{s}_TTS.txt", "w").write(safe)
    hdr = (f"# {tr['title']} — {tr['subtitle']}\n\n"
           f"**Address:** {tr['address']} · **Coordinate (WGS-84):** {tr['coord']} · "
           f"**Length:** {words} words, about {round(words / 155 * 60 / 10) * 10} seconds\n\n---\n\n")
    src = "\n\n---\n\n## Sources read before writing\n\n" + "\n".join(f"- [{a}]({u})" for a, u in tr["sources"])
    src += f"\n\n## Fact-check notes\n\n{tr['notes']}\n"
    rs = "\n## Pronunciation (used in the TTS version)\n\n| Word | Respelled as |\n|---|---|\n" + \
         "\n".join(f"| {k} | {v} |" for k, v in tr["respell"].items()) + "\n"
    open(f"{OUT}/{s}.md", "w").write(hdr + clean + src + rs)
    open(f"{OUT}/{s}_TTS.md", "w").write(f"# {tr['title']} — TTS-safe version\n\n" + safe)
    print(s, words, "words")
