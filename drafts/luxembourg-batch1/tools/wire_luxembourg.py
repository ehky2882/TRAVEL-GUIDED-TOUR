#!/usr/bin/env python3
"""Build the Luxembourg batch from the Dropbox drop: 33 singles for a new studio, Atlas Studio LUX (Luxembourg).
Adapted from drafts/seville-batch1/tools/wire_seville.py. Folders are matched by script number (01-33). The drop's
folder names carry #U00XX escapes for accented letters; decode them first (the README says how). Writes renamed media
into <stage>/{audio,images}, a coordinates.tsv, and merges into Tours.json.

Usage: python3 -I wire_luxembourg.py <unzipped, decoded drop> <stage dir>   (run once: refuses colliding ids)"""
import json, os, re, shutil, subprocess, sys, uuid, glob, math

DROP = sys.argv[1] if len(sys.argv) > 1 else "drop/x"
STAGE = sys.argv[2] if len(sys.argv) > 2 else "stage"
CAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../TRAVEL GUIDED TOUR/Resources/Tours.json")
BASE = "https://ehky2882.github.io/TRAVEL-GUIDED-TOUR/"
TODAY = "2026-12-10"
NS = uuid.NAMESPACE_URL
DM = "Designed by a Master"
COUNTRY = "Luxembourg"

PREV_ID = str(uuid.uuid5(NS, "atlas-maker:svq"))
LUX_ID = str(uuid.uuid5(NS, "atlas-maker:lux"))
CODE = "lux"

V, F, H, C, HG, IL, FV, AD = ("Venue", "Food", "History", "Contemporary", "Hidden Gem", "Iconic Landmark",
                              "Free to Visit", "After Dark")
NB, AR = "Notable Building", "Architecture"

# script no., slug, title, category, tags, radius, caption, city
MU, EN, VP, W, PF, CO = "Museum", "Engineering", "Viewpoint", "War", "Performance", "Commerce"
L, ESCH = "Luxembourg City", "Esch-sur-Alzette"
SPEC = [
 ("01", "le-place-darmes", "Hotel Le Place d'Armes", "architecture", [NB, AR, H, F], 20,
  "On the Place d'Armes, outside number eighteen, the hotel with its own terrace on the square.", L),
 ("02", "hotel-simoncini", "Hôtel Simoncini", "visualArt", [NB, "Art", HG], 10,
  "On the Rue Notre-Dame near the cathedral, outside number six, with the hotel's name over the door.", L),
 ("03", "sofitel-le-grand-ducal", "Sofitel Luxembourg Le Grand Ducal", "hiddenGems", [NB, VP, F, AD], 30,
  "On the Boulevard d'Avranches, facing the hotel, with the Pétrusse valley beyond it.", L),
 ("04", "les-jardins-danais", "Les Jardins d'Anaïs", "hiddenGems", [NB, H, HG], 20,
  "In Clausen, on the little Place Sainte-Cunégonde, outside number two.", L),
 ("05", "ake-by-kamakura", "Aké by Kamakura", "foodAndDrink", [V, F, HG, AD], 15,
  "On the Rue Münster in the Grund, outside number four, under the old Kamakura sign.", L),
 ("06", "um-plateau", "Um Plateau", "foodAndDrink", [V, F, H, "Faith", VP], 20,
  "On the Plateau Altmünster above Clausen, by the terrace of number six.", L),
 ("07", "mudam-cafe", "Mudam Café", "foodAndDrink", [V, F, "Art", DM, "Ronan & Erwan Bouroullec", "I. M. Pei"], 10,
  "Inside Mudam on the Kirchberg plateau, among the café's tables.", L),
 ("08", "ma-langue-sourit", "Ma Langue Sourit", "foodAndDrink", [V, F], 20,
  "In the village of Moutfort, outside number one, Rue de Remich.", "Moutfort"),
 ("09", "cafe-des-artistes", "Café des Artistes", "foodAndDrink", [V, F, PF, AD, HG], 15,
  "Halfway down the steep Montée du Grund, outside the little café at number twenty two.", L),
 ("10", "scotts-pub", "Scott's", "foodAndDrink", [V, F, "Waterfront", VP, AD], 15,
  "In the Grund, on the Bisserweg by the river, on the pub's terrace at number four.", L),
 ("11", "de-gudde-wellen", "De Gudde Wëllen", "musicAndPerformance", [V, PF, AD, HG], 15,
  "On the Rue du Saint-Esprit in the upper town, outside the discreet doorway of number seventeen.", L),
 ("12", "golden-bean", "Golden Bean", "foodAndDrink", [V, F, CO], 10,
  "On the Rue Chimay, between the cathedral and Place d'Armes, outside the small café at number 23.", L),
 ("13", "chocolate-house", "Chocolate House", "foodAndDrink", [V, F, CO], 15,
  "On the Rue du Marché-aux-Herbes, at number twenty, right opposite the Grand Ducal Palace.", L),
 ("14", "oberweis", "Oberweis", "foodAndDrink", [V, F, CO], 15,
  "On the Grand-Rue, outside number sixteen, with the cakes in the window.", L),
 ("15", "ernster", "Ernster", "literature", [V, "Literature", CO, H], 15,
  "On the Rue du Fossé near the cathedral, outside the bookshop with Ernster over the door.", L),
 ("16", "villeroy-boch-outlet", "Villeroy & Boch Factory Outlet | Villeroy & Boch Magasin d'Usine",
  "culturalHeritage", [NB, CO, H], 30,
  "In the Rollingergrund valley, outside the factory shop on the Villeroy & Boch site.", L),
 ("17", "mudam", "Mudam – Grand Duke Jean Museum of Modern Art | Musée d'Art Moderne Grand-Duc Jean",
  "architecture", [MU, "Art", AR, C, IL, DM, "I. M. Pei", "Georges Reuter"], 40,
  "In the Dräi Eechelen park, facing the pale stone museum beside the towers of Fort Thüngen.", L),
 ("18", "philharmonie", "Philharmonie Luxembourg", "architecture",
  [V, PF, AR, C, IL, DM, "Christian de Portzamparc"], 40,
  "On the Place de l'Europe, facing the curved building wrapped in slender white columns.", L),
 ("19", "bibliotheque-nationale", "National Library of Luxembourg | Bibliothèque nationale du Luxembourg",
  "architecture", ["Library", "Literature", AR, C, FV, DM, "Bolles+Wilson"], 40,
  "On the Avenue John F. Kennedy, facing the angular library under its great sloping roof.", L),
 ("20", "neimenster", "Neumünster Abbey | Abbaye de Neumünster", "culturalHeritage",
  ["Religious Building", H, "Faith", "Crime", W, "Baroque", "Hubert Laloir"], 40,
  "In the Grund, on the Rue Münster, facing the long stone abbey with its church tower.", L),
 ("21", "nationalmusee", "National Museum of History and Art | Musée national d'histoire et d'art", "history",
  [MU, H, "Art", C, DM, "Christian Bauer & Associés"], 25,
  "On the old Marché-aux-Poissons, facing the plain modern block of pale stone.", L),
 ("22", "bock-casemates", "Bock Casemates | Casemates du Bock", "history", ["Monument", H, W, EN, IL], 30,
  "On the Montée de Clausen, on the Bock rock, at the entrance cut into the cliff.", L),
 ("23", "luca", "Luxembourg Center for Architecture (Luca)", "architecture",
  [MU, AR, HG, DM, "Tatiana Fabeck"], 20,
  "In Clausen, at number one, Rue de la Tour Jacob, outside the old bottling plant.", L),
 ("24", "rotondes", "Rotondes", "culturalHeritage", [V, PF, H, EN], 40,
  "On the Place des Rotondes behind the main station, between the two round engine sheds.", L),
 ("25", "luxembourg-learning-centre", "Luxembourg Learning Centre", "architecture",
  ["Library", AR, H, EN, C, DM, "Valentiny hvp"], 30,
  "In Belval, facing the long steel-framed hall, with the two blast furnaces just beyond.", ESCH),
 ("26", "chemin-de-la-corniche", "The Corniche | Chemin de la Corniche", "history", ["Monument", H, W, VP, FV, IL], 40,
  "On the rampart walk above the Grund, at the wall, looking down into the Alzette valley.", L),
 ("27", "pfaffenthal-panoramic-elevator", "Pfaffenthal Panoramic Lift | Ascenseur panoramique du Pfaffenthal",
  "architecture", ["Tower", EN, VP, FV, C], 25,
  "In the Pescatore park, at the end of the footbridge to the tower at the cliff edge.", L),
 ("28", "pont-adolphe", "Adolphe Bridge | Pont Adolphe", "architecture",
  ["Bridge", EN, H, IL, FV, DM, "Paul Séjourné", "Albert Rodange"], 40,
  "In the middle of the great stone bridge over the Pétrusse valley.", L),
 ("29", "pfaffenthal-kirchberg-funicular", "Pfaffenthal-Kirchberg Funicular | Funiculaire Pfaffenthal-Kirchberg",
  "architecture", ["Civic", EN, VP, FV, C], 30,
  "At the Pfaffenthal-Kirchberg station, at the foot of the red Grand Duchess Charlotte Bridge.", L),
 ("30", "cercle-cite", "Cercle Cité", "history",
  ["Civic", H, "Power", W, "Beaux-Arts", DM, "Pierre & Paul Funck"], 25,
  "At the eastern end of the Place d'Armes, facing the ornate building with the balcony.", L),
 ("31", "blast-furnace-a-belval", "Blast Furnace A | Haut fourneau A", "culturalHeritage",
  ["Monument", EN, H, VP, IL], 30,
  "In Belval, at the foot of the great rusty tower of pipes and stairways.", ESCH),
 ("32", "luxembourg-american-cemetery", "Luxembourg American Cemetery and Memorial", "history",
  ["Monument", "Remembrance", W, H, "Green Escape", FV], 60,
  "At Hamm, just inside the gates, facing the stone chapel above the rows of headstones.", L),
 ("33", "court-of-justice-eu", "Court of Justice of the European Union | Cour de justice de l'Union européenne",
  "architecture", ["Civic", "Power", AR, C, IL, DM, "Dominique Perrault"], 40,
  "On the Kirchberg plateau, facing the court's golden towers and the ring building.", L),
]

COORD_OVERRIDE = {}  # every supplied point kept; see coordinate-audit.txt and the README
TEXT_FIX = {}


def folder(num):
    pat = f"{num}_*_clean.txt"
    m = [d for d in glob.glob(f"{DROP}/*") if os.path.isdir(d) and glob.glob(f"{d}/{pat}")]
    assert len(m) == 1, (num, m)
    return m[0]


def coords(d):
    m = re.search(r"(-?\d+\.\d+),\s*(-?\d+\.\d+)\s*$", d)
    return (round(float(m.group(1)), 7), round(float(m.group(2)), 7))


def paras(path):
    txt = open(path, encoding="utf-8").read().replace("[beat]", "")
    for a, b in TEXT_FIX.items():
        txt = txt.replace(a, b)
    ps = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", txt)]
    return [p for p in ps if p][1:]  # drop the title line


def short(s, n=145):
    if len(s) <= n:
        return s
    return s[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def duration(mp3):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3])
    return round(float(out))


def img_no(w):
    return int(re.search(r"[_-](\d+)\.webp$", w).group(1))


def build(spec):
    num, slug, title, cat, tags, radius, caption, city = spec
    d = folder(num)
    lat, lon = COORD_OVERRIDE.get(slug, coords(d))
    script = glob.glob(f"{d}/*_clean.txt"); assert len(script) == 1, (d, script)
    ps = paras(script[0])
    mp3 = glob.glob(f"{d}/*.mp3"); assert len(mp3) == 1, d
    webps = glob.glob(f"{d}/*.webp")
    hero = [w for w in webps if re.search(r"[_-]hero\.webp$", w)]; assert len(hero) == 1, d
    rest = sorted((w for w in webps if w not in hero), key=img_no)
    assert len(rest) == len(webps) - 1, d
    stem = f"{CODE}-{slug}"
    os.makedirs(f"{STAGE}/audio", exist_ok=True); os.makedirs(f"{STAGE}/images", exist_ok=True)
    shutil.copyfile(mp3[0], f"{STAGE}/audio/{stem}.mp3")
    shutil.copyfile(hero[0], f"{STAGE}/images/{stem}_hero.webp")
    extra = []
    for i, w in enumerate(rest, start=2):
        shutil.copyfile(w, f"{STAGE}/images/{stem}_{i}.webp")
        extra.append(f"{BASE}images/{stem}_{i}.webp")
    dur = duration(mp3[0])
    key = f"{CODE}:{stem}"
    hero_url = f"{BASE}images/{stem}_hero.webp"
    with open(f"{STAGE}/coordinates.tsv", "a") as f:
        f.write(f"{stem}\t{lat}\t{lon}\t{radius}\t{cat}\t{city}\n")
    return {
        "id": str(uuid.uuid5(NS, f"atlas-tour:{key}")),
        "createdAt": TODAY,
        "title": title,
        "shortDescription": short(ps[0]),
        "longDescription": ps[0] + "\n\n" + ps[2],
        "makerId": LUX_ID,
        "heroImageURL": hero_url,
        "additionalImageURLs": extra,
        "kind": "single",
        "stops": [{
            "id": str(uuid.uuid5(NS, f"atlas-stop:{key}:1")),
            "order": 0,
            "title": title,
            "caption": caption,
            "latitude": lat,
            "longitude": lon,
            "audioURL": f"{BASE}audio/{stem}.mp3",
            "audioDurationSeconds": dur,
            "triggerMode": "geofenced",
            "triggerRadiusMeters": radius,
            "imageURL": hero_url,
            "transcriptText": "\n\n".join(ps),
        }],
        "introAudioURL": None,
        "totalDurationSeconds": dur,
        "walkingDistanceMeters": None,
        "centroidLatitude": lat,
        "centroidLongitude": lon,
        "city": city,
        "country": COUNTRY,
        "relatedTourIds": [],
        "primaryCategory": cat,
        "tags": tags,
        "priceUSD": 0,
    }


def dist(a, b):
    k = math.cos(math.radians(a[0]))
    return math.hypot((a[0] - b[0]) * 111320, (a[1] - b[1]) * 111320 * k)


def main():
    data = json.load(open(CAT, encoding="utf-8"))
    ids = {t["id"] for t in data["tours"]}
    assert len({s[1] for s in SPEC}) == len(SPEC) == 33
    assert len({s[0] for s in SPEC}) == 33
    for s in SPEC:
        assert len(s[6]) <= 110, (s[1], len(s[6]))
    if os.path.exists(f"{STAGE}/coordinates.tsv"):
        os.remove(f"{STAGE}/coordinates.tsv")
    new = [build(s) for s in SPEC]
    for t in new:
        assert t["id"] not in ids, ("id collision", t["title"])
    for i, a in enumerate(new):
        for b in new[i + 1:]:
            sa, sb = a["stops"][0], b["stops"][0]
            dd = dist((sa["latitude"], sa["longitude"]), (sb["latitude"], sb["longitude"]))
            if dd < sa["triggerRadiusMeters"] + sb["triggerRadiusMeters"]:
                print(f"OVERLAP {a['title']} / {b['title']}: {dd:.0f} m", file=sys.stderr)
    assert any(m["id"] == PREV_ID for m in data["makers"])
    if not any(m["id"] == LUX_ID for m in data["makers"]):
        prev = next(i for i, m in enumerate(data["makers"]) if m["id"] == PREV_ID)
        data["makers"].insert(prev + 1, {
            "id": LUX_ID, "displayName": "Atlas Studio LUX", "platform": "dozent", "handle": "atlas.lux",
            "avatarURL": None, "avatarEmoji": "🇱🇺",
            "bio": "Atlas Studio's Luxembourg bureau: a city that began on one rock and then tunnelled inside it; "
                   "I. M. Pei's museum laid along the walls of an old fort; a free glass lift down a cliff; "
                   "the golden towers of Europe's highest court; and the tables, from the country's first "
                   "Japanese restaurant to a piano bar that has been playing since 1972.",
            "websiteURL": None})
    data["tours"].extend(new)
    with open(CAT, "wb") as f:
        f.write(json.dumps(data, indent=2, ensure_ascii=False).encode() + b"\n")
    print(f"added {len(new)} tours; maker LUX {LUX_ID}")


if __name__ == "__main__":
    main()
