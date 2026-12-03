#!/usr/bin/env python3
"""Build the Luxembourg batch: clean + TTS-safe .txt and a .md per tour, plus an index.

Source of truth: scripts_part*.txt in this folder. Re-run after any edit:
    python3 -I build.py
Writes into ../scripts/ and ../README.md and ../coordinates.tsv.
"""
import re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "scripts"
OUT.mkdir(exist_ok=True)

# Phonetic respellings for the TTS-safe version. Lowercase-friendly, no hyphens, no caps.
# Applied longest key first, so compound names win over their parts.
RESPELL = {
    "Le Place d'Armes": "Luh Plass Darm", "Place d'Armes": "Plass Darm",
    "Relais and Châteaux": "Relay ay Shatoe", "Café de Paris": "Caffay duh Paree", "Le Plëss": "luh Pless",
    "Hôtel Simoncini": "Hotel Simonchini", "Hôtel Schintgen": "Hotel Shintgen", "Simoncini": "Simonchini", "Hôtel": "Hotel",
    "Rue Notre-Dame": "roo Notruh Dam", "Notre-Dame": "Notruh Dam", "Place de la Constitution": "Plass duh la Konsteetoosyon",
    "Sofitel Le Grand Ducal": "Sofeetel luh Gron Dukal", "Boulevard d'Avranches": "Boolevar Davransh",
    "the restaurant, Mu,": "the restaurant, Moo,", "L'Observatoire": "Lobservatwahr",
    "Les Jardins d'Anaïs": "Lay Zhardan dannaees", "Anaïs": "Annaees", "Place Sainte-Cunégonde": "Plass Sant Kewnaygond",
    "Rives de Clausen": "Reev duh Clowzen", "Montée de Clausen": "Montay duh Clowzen", "Clausen": "Clowzen",
    "Aké by Kamakura": "Akay by Kamakoora", "Kamakura": "Kamakoora", "Hajime Miyamae": "Hajeemay Meeyamy",
    "Taku Miyamae": "Takoo Meeyamy", "Taku": "Takoo", "izakaya": "eezakaya", "yakitori": "yakeetoree",
    "sukiyaki": "skiyaki", "Kamagoni": "Kamagonee", "shiso": "sheeso",
    "Um Plateau": "Oom Platoe", "Plateau Altmünster": "Platoe Altmoonster", "Altmünster": "Altmoonster",
    "Mudam Café": "Moodam Caffay", "Musée d'Art Moderne Grand-Duc Jean": "Moozay dar Modairn Gron Dook Zhon",
    "Mudam": "Moodam", "Chiche": "Sheesh", "Hollerich": "Hollerik", "Ronan and Erwan Bouroullec": "Ronan and Airwan Booroolek",
    "I. M. Pei": "eye em Pay", "Pei's": "Pay's", "Pei": "Pay", "Georges Reuter": "Zhorzh Royter", "Michel Desvigne": "Meeshel Dayveen",
    "Dräi Eechelen": "Dry Ayshelen", "Fort Thüngen's": "Fort Toongen's", "Fort Thüngen": "Fort Toongen",
    "Ma Langue Sourit": "Mah Long Sooree", "Moutfort": "Mootfor", "Rue de Remich": "roo duh Raymish",
    "Cyril Molard": "Seereel Molar", "Molard": "Molar",
    "Café des Artistes": "Caffay daze Arteest", "Montée du Grund": "Montay doo Groont", "Funck-Bricher": "Foonk Brisher",
    "Quintus": "Kwintus", "Bisserweg": "Bisservayg", "Grund": "Groont",
    "De Gudde Wëllen": "Duh Guddeh Vullen", "Rue du Saint-Esprit": "roo doo Sant Espree", "Saint-Esprit": "Sant Espree",
    "Rue Chimay": "roo Sheemay", "Felipe Carrillo": "Feleepay Kareeyo", "Federico": "Federeeko",
    "Rue du Marché-aux-Herbes": "roo doo Marshay oh Zairb", "Nathalie Bonn": "Natalee Bonn",
    "Pit Oberweis": "Pit Obervice", "Jeff Oberweis": "Jeff Obervice", "Tom Oberweis": "Tom Obervice", "Oberweis": "Obervice",
    "Grand-Rue": "Gron Roo", "Limpertsberg": "Limpertsbairg", "Petit O": "Puttee Oh", "pâtisserie": "patisseree",
    "Place Guillaume II": "Plass Geeyome the Second", "Knuedler": "Knooedler",
    "Rue du Fossé": "roo doo Fossay", "Athénée": "Atenay", "Boulevard Roosevelt": "Boolevar Roosevelt",
    "Villeroy and Boch": "Veelrwah and Bosh", "Villeroys": "Veelrwahs", "Boch": "Bosh", "Rollingergrund": "Rollingergroont",
    "Septfontaines": "Set fontain", "Jean-François": "Zhon Fronswah", "Alt Luxemburg": "Alt Luxemboorg",
    "La Barbotine": "la Barboteen", "barbotine": "barboteen",
    "Philharmonie": "Filharmonee", "Christian de Portzamparc": "Kreestyan duh Portzampark", "Portzamparc": "Portzampark",
    "Place de l'Europe": "Plass duh lurrop",
    "Bibliothèque nationale du Luxembourg": "Beeblyotek Nasyonal doo Luxembourg", "Avenue John F. Kennedy": "Avenue John eff Kennedy",
    "thirty seven D": "thirty seven dee", "Julia Bolles": "Julia Bolless", "Bolles": "Bolless",
    "Abbaye de Neumünster": "Abbay duh Noymunster", "neimënster": "nymunster", "Rue Münster": "roo Moonster", "Münster": "Moonster",
    "Hubert Laloir": "Oobair Lalwahr", "Liège": "Leeyezh",
    "Chemin de la Corniche": "Shuhman duh la Korneesh", "Corniche": "Korneesh",
    "Marché-aux-Poissons": "Marshay oh Pwasson", "Nationalmusée um Fëschmaart": "Nashonalmoozay oom Feshmart",
    "Christian Bauer": "Kristyan Bower", "Bauer": "Bower", "Siegfried": "Seegfreed", "UNESCO": "yoonesko",
    "Luca": "Looka", "Rue de la Tour Jacob": "roo duh la Toor Zhakob", "Tatiana Fabeck": "Tatyana Fabeck",
    "Fabeck Architectes": "Fabeck Arkeetekt",
    "Place des Rotondes": "Plass day Rotond", "Rotondes": "Rotond", "Bonnevoie": "Bonvwah",
    "Esch-sur-Alzette": "Esh sur Alzett", "Alzette": "Alzett", "Möllerei": "Mullerai",
    "Valentiny hvp architects": "Valenteenee aitch vee pee architects",
    "Batty Weber": "Batty Vayber", "Rham": "Ram", "Pescatore": "Peskatoray",
    "Pont Grande-Duchesse Charlotte": "Pon Grond Dooshess Sharlot", "Pont Adolphe": "Pon Adolf", "Adolphe": "Adolf",
    "Paul Séjourné": "Pol Sayzhoornay", "Albert Rodange": "Albair Rodanzh", "Passerelle": "Passerel", "Pont Rouge": "Pon Roozh",
    "Pfaffenthal-Kirchberg": "Faffentahl Kirshbairg", "Pfaffenthal": "Faffentahl", "Kirchberg": "Kirshbairg",
    "the CFL": "the see eff el", "Pétrusse": "Paytroos",
    "Cercle Cité": "Sairkl Seetay", "Cercle Municipal": "Sairkl Mooneeseepal", "Cercle": "Sairkl",
    "Pierre and Paul Funck": "Pyair and Pol Foonk", "Pierre Ernster": "Pyair Ernster", "Prince Félix": "Prince Faylix",
    "Rue Genistre": "roo Zheneestr",
    "George S. Patton's": "George Patton's", "George S. Patton": "George Patton", "Ardennes": "Ardenn",
    "Jamagne and Vander Elst": "Zhamanye and Vander Elst", "Conzemius": "Kontsaymius", "Dominique Perrault": "Domeeneek Perroh",
    "Perrault": "Perroh", "Anneau": "Anno", "the Palais": "the Palay",
}
KEYS = sorted(RESPELL, key=len, reverse=True)


def respell(text):
    # single pass so a respelling is never re-respelled
    pat = re.compile("|".join(re.escape(k) for k in KEYS))
    return pat.sub(lambda m: RESPELL[m.group(0)], text)


def tts_safe(title_tts, body):
    t = body.replace("[beat]\n\n", "").replace("\n[beat]", "").replace("[beat]", "")
    t = respell(t)
    t = t.replace("&", "and").replace("-", " ").replace("–", " ").replace("—", " ")
    t = re.sub(r"[\[\](){}<>*_#`]", "", t)
    t = re.sub(r"\n{3,}", "\n\n", t).strip()
    return f"{title_tts}\n\n{t}\n"


def parse():
    tours = []
    for f in sorted(HERE.glob("scripts_part*.txt")):
        for block in f.read_text().split("=== ")[1:]:
            head, rest = block.split("\n", 1)
            num, slug, tag, title, title_tts, coord = [x.strip() for x in head.split("|")]
            src_line, body = rest.split("\n---\n", 1)
            sources = [s.strip() for s in src_line.replace("SOURCES:", "").split(" ; ")]
            tours.append(dict(num=num, slug=slug, tag=tag, title=title, title_tts=title_tts,
                              coord=coord, sources=sources, body=body.strip()))
    return tours


def main():
    tours = parse()
    problems = []
    rows = []
    for t in tours:
        base = f"{t['num']}_{t['slug']}"
        clean = f"{t['title']}\n\n{t['body']}\n"
        safe = tts_safe(t["title_tts"], t["body"])
        (OUT / f"{base}_clean.txt").write_text(clean)
        (OUT / f"{base}_tts-safe.txt").write_text(safe)
        words = len(t["body"].replace("[beat]", "").split())
        secs = round(words / 150 * 60)
        used = [k for k in KEYS if k in t["body"] or k in t["title"]]
        # checks
        if re.search(r"\d", t["body"]): problems.append(f"{base}: digit in clean body")
        if "—" in t["body"] or "–" in t["body"]: problems.append(f"{base}: dash in clean body")
        if t["body"].count("[beat]") > 2: problems.append(f"{base}: more than two beats")
        if re.search(r"\d|\[|\]|-", safe): problems.append(f"{base}: digit/bracket/hyphen in TTS-safe")
        caps = re.findall(r"\b[A-Z]{2,}\b", safe)
        if caps: problems.append(f"{base}: caps in TTS-safe {caps}")
        lat, lon = [x.strip() for x in t["coord"].split(",")]
        md = [f"# {t['title']}", "",
              f"| | |", "|---|---|",
              f"| Tour | {t['num']} of {len(tours)} · Luxembourg |",
              f"| Tag | {t['tag']} |",
              f"| Google Maps name | {t['title']} |",
              f"| Coordinates (WGS-84) | {lat}, {lon} |",
              f"| Length | {words} words · about {secs // 60}:{secs % 60:02d} at 150 wpm |",
              f"| Files | `{base}_clean.txt` · `{base}_tts-safe.txt` |", "",
              "**Primary sources read before writing:**", ""]
        md += [f"- {s}" for s in t["sources"]]
        if used:
            md += ["", "**TTS respellings used:**", "", "| Written | Spoken |", "|---|---|"]
            md += [f"| {k} | {RESPELL[k]} |" for k in used]
        md += ["", "## Clean script", "", clean.strip(), "", "## TTS-safe script", "", safe.strip(), ""]
        (OUT / f"{base}.md").write_text("\n".join(md))
        rows.append((t, words, secs, lat, lon))
    tsv = ["num\tslug\ttag\tgoogle_maps_name\tlat\tlon"]
    tsv += [f"{t['num']}\t{t['slug']}\t{t['tag']}\t{t['title']}\t{lat}\t{lon}" for t, _, _, lat, lon in rows]
    (HERE.parent / "coordinates.tsv").write_text("\n".join(tsv) + "\n")
    total = sum(s for _, _, s, _, _ in rows)
    print(f"{len(tours)} tours · {sum(w for _, w, _, _, _ in rows)} words · {total // 60} min total")
    for t, w, s, *_ in rows:
        print(f"  {t['num']} {t['tag']:<8} {w:>4}w {s // 60}:{s % 60:02d}  {t['title']}")
    if problems:
        print("PROBLEMS:"); [print("  " + p) for p in problems]; sys.exit(1)
    print("checks: OK (no digits/dashes in clean; no digits, brackets, hyphens or caps in TTS-safe; <=2 beats)")


if __name__ == "__main__":
    main()
