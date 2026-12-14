#!/usr/bin/env python3
"""Build the TTS-safe text and the Markdown copies for every Vancouver script.

Input:  scripts/vancouver_NN_<slug>.txt  (clean script, hand-written)
        tools/respell.json               ({"NN": {"title": ..., "tts_title": ..., "map": [[from, to], ...]}})
Output: scripts/vancouver_NN_<slug>_TTS.txt, .md, _TTS.md

TTS rules (owner's standing preference): phonetic respelling only, lowercase, no hyphens,
no brackets or markup, [beat] removed (a paragraph break stands in), every number written out.
The script fails loudly if a digit, hyphen, bracket or [beat] survives into a TTS file.
"""
import json, re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
sd = root / "scripts"
table = json.load(open(root / "tools" / "respell.json", encoding="utf-8"))
bad = 0
for clean in sorted(sd.glob("vancouver_[0-9][0-9]_*.txt")):
    if clean.stem.endswith("_TTS"):
        continue
    nn = clean.stem.split("_")[1]
    entry = table.get(nn) if nn.isdigit() else None
    if entry is None:
        print("NO RESPELL ENTRY", clean.name); bad += 1; continue
    text = clean.read_text(encoding="utf-8").strip()
    tts = "\n".join(l for l in text.split("\n") if l.strip() != "[beat]")
    for a, b in sorted(entry.get("map", []) + table.get("_global", {}).get("map", []), key=lambda x: -len(x[0])):
        tts = tts.replace(a, b)
    tts = tts.replace("’", "'").replace("—", ", ").replace("–", ", ")
    tts = re.sub(r"(?<=\w)-(?=\w)", " ", tts)
    tts = re.sub(r"\n{3,}", "\n\n", tts).strip() + "\n"
    for pat, what in [(r"\d", "digit"), (r"-", "hyphen"), (r"[\[\]<>{}*#_]", "markup")]:
        for m in re.finditer(pat, tts):
            print(f"{clean.name}: {what} survives: …{tts[max(0,m.start()-30):m.end()+30]!r}"); bad += 1
    base = clean.with_suffix("")
    pathlib.Path(str(base) + "_TTS.txt").write_text(tts, encoding="utf-8")
    title, ttitle = entry["title"], entry.get("tts_title", entry["title"])
    body_md = "\n\n".join(p.strip() for p in text.split("\n\n"))
    pathlib.Path(str(base) + ".md").write_text(f"# {nn} · {title}\n\n{body_md}\n", encoding="utf-8")
    pathlib.Path(str(base) + "_TTS.md").write_text(f"# {ttitle}\n\n{tts}", encoding="utf-8")
print("problems:", bad)
sys.exit(1 if bad else 0)
