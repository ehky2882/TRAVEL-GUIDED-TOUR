#!/usr/bin/env python3
"""Build the Girona batch from the Dropbox drop: 34 singles for a new studio, Atlas Studio GRO (Girona).
Adapted from drafts/sardinia-batch1/tools/wire_sardinia.py. Folders are matched by script number (01-35; there is
no 13 — treated as cut, on the contributor's "go with your defaults"). Writes renamed media into
<stage>/{audio,images} and merges into Tours.json.

Usage: python3 -I wire_girona.py <unzipped drop> <stage dir>   (run once: refuses colliding ids)"""
import json, os, re, shutil, subprocess, sys, uuid, glob, math

DROP = sys.argv[1] if len(sys.argv) > 1 else "drop/x"
STAGE = sys.argv[2] if len(sys.argv) > 2 else "stage"
CAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../TRAVEL GUIDED TOUR/Resources/Tours.json")
BASE = "https://ehky2882.github.io/TRAVEL-GUIDED-TOUR/"
TODAY = "2026-11-30"
NS = uuid.NAMESPACE_URL
DM = "Designed by a Master"
COUNTRY = "Spain"
CITY = "Girona"

PREV_ID = str(uuid.uuid5(NS, "atlas-maker:aoi"))
GRO_ID = str(uuid.uuid5(NS, "atlas-maker:gro"))
CODES = {"gro": GRO_ID}

V, F, H, C, HG, IL, FV = "Venue", "Food", "History", "Contemporary", "Hidden Gem", "Iconic Landmark", "Free to Visit"

# script no., slug, title, category, tags, radius, caption
SPEC = [
 ("01", "casa-cacao", "Casa Cacao", "foodAndDrink", [V, F, C, IL], 20,
  "On Plaça de Catalunya, outside number twenty-three, the pale building on the edge of the square."),
 ("02", "nord-1901", "Nord 1901", "hiddenGems", ["Notable Building", H, HG], 20,
  "On Carrer Nord, outside the hotel's discreet townhouse entrance on the west bank."),
 ("03", "hotel-museu-llegendes", "Legends of Girona Museum Hotel | Hotel Museu Llegendes de Girona",
  "culturalHeritage", ["Notable Building", H, HG], 20,
  "On Portal de la Barca, below Sant Pere de Galligants, outside the restored eighteenth century hotel."),
 ("04", "pensio-bellmirall", "Pensió Bellmirall", "hiddenGems", ["Notable Building", "Art", H, HG], 20,
  "On Carrer de Bellmirall, behind the cathedral, outside the plain stone front of number three."),
 ("05", "el-celler-de-can-roca", "El Celler de Can Roca", "foodAndDrink", [V, F, C, IL], 40,
  "On Can Sunyer street in Taialà, outside number forty-eight, set back behind its garden."),
 ("06", "restaurant-normal", "Restaurant Normal", "foodAndDrink", [V, F, H], 20,
  "In the Plaça de l'Oli, outside the seventeenth century stone building at number one."),
 ("07", "divinum", "Divinum", "foodAndDrink", [V, F, C, HG], 20,
  "On Carrer de l'Albereda, outside number seven, just off the river near Plaça de Catalunya."),
 ("08", "cal-ros", "Cal Ros", "foodAndDrink", [V, F, H], 20,
  "Under the stone arcades of the Voltes d'en Rosés, at Carrer de la Cort Reial nine."),
 ("09", "rocambolesc", "Rocambolesc", "foodAndDrink", [V, F, C], 20,
  "On Carrer de Santa Clara, outside number fifty, right by the red iron bridge."),
 ("10", "la-fabrica", "La Fábrica", "foodAndDrink", [V, F, C, HG], 20,
  "On Carrer de la Llebre, outside number three, with the bicycles leaning by the door."),
 ("11", "espresso-mafia", "Espresso Mafia", "foodAndDrink", [V, F, C, HG], 20,
  "On Carrer de la Cort Reial, outside the small bright room at number five."),
 ("12", "federal-cafe", "Federal Café", "foodAndDrink", [V, F, H], 20,
  "On Carrer de la Força, outside number nine, on the old Roman road up to the cathedral."),
 ("14", "cafe-le-bistrot", "Cafè Le Bistrot", "foodAndDrink", [V, F, H], 20,
  "Halfway up the stone steps of the Pujada de Sant Domènec, among the café's tables."),
 ("15", "llibreria-22", "Llibreria 22", "literature", [V, "Literature", H, HG], 20,
  "On Carrer de les Hortes, on the west bank, outside number twenty-two."),
 ("16", "mercat-del-lleo", "Lion Market | Mercat del Lleó", "foodAndDrink", ["Market", F, "Commerce", H], 30,
  "On the Plaça Calvet i Rubalcaba, outside the covered market on the west bank."),
 ("17", "velodrom", "Velodrom", "foodAndDrink", [V, F, "Notable Building", H, DM, "Bruna Vila"], 20,
  "By the steps of the Pujada de Sant Domènec, outside the old Odeon at number six."),
 ("18", "banys-arabs", "Arab Baths | Banys Àrabs", "history",
  ["Notable Building", "Architecture", H, IL], 30,
  "Below the cathedral, at the entrance to the baths, looking up at the little round lantern."),
 ("19", "catedral-de-girona", "Girona Cathedral | Catedral de Girona", "sacredSites",
  ["Religious Building", "Faith", "Gothic", "Baroque", IL, DM, "Guillem Bofill"], 30,
  "At the foot of the great stairway in the Plaça de la Catedral, looking up at the Baroque front."),
 ("20", "sant-pere-de-galligants", "Sant Pere de Galligants | Església de Sant Pere de Galligants", "sacredSites",
  ["Religious Building", "Museum", "Faith", H], 25,
  "Outside the Romanesque church beside the Galligants stream, under the round window."),
 ("21", "museu-historia-jueus", "Museum of Jewish History | Museu d'Història dels Jueus", "history",
  ["Museum", H, "Faith", "Remembrance"], 20,
  "On Carrer de la Força, outside number eight, the Bonastruc ça Porta Centre in the Call."),
 ("22", "bolit-sant-nicolau", "Bòlit Sant Nicolau", "visualArt", ["Religious Building", "Art", C, HG], 20,
  "Outside the low Romanesque chapel of Sant Nicolau, a few steps from Sant Pere de Galligants."),
 ("23", "museu-del-cinema", "Cinema Museum | Museu del Cinema", "visualArt", ["Museum", "Art", H], 25,
  "On the west bank, outside the old water company building, the Casa de les Aigües."),
 ("24", "museu-dart", "Girona Art Museum | Museu d'Art de Girona", "visualArt", ["Museum", "Art", "Faith", H], 25,
  "Beside the cathedral, at the entrance to the old Episcopal Palace."),
 ("25", "pont-de-sant-agusti", "Sant Agustí Bridge | Pont de Sant Agustí", "architecture",
  ["Bridge", "Waterfront", "Viewpoint", "Art", IL, FV, DM, "Fuses-Viader"], 25,
  "Halfway across the footbridge, facing upstream at the coloured river houses."),
 ("26", "pont-de-les-peixateries-velles", "Eiffel Bridge | Pont de les Peixateries Velles", "architecture",
  ["Bridge", "Engineering", "Waterfront", FV, DM, "Gustave Eiffel"], 20,
  "In the middle of the red iron bridge across the Onyar, among the lattice of ironwork."),
 ("27", "casa-maso", "Masó House | Casa Masó", "architecture",
  ["Notable Building", "Architecture", "Museum", "Waterfront", DM, "Rafael Masó"], 20,
  "On Carrer de les Ballesteries, outside number twenty-nine, the white house on the Onyar."),
 ("28", "farinera-teixidor", "Teixidor Flour Mill | Farinera Teixidor", "architecture",
  ["Notable Building", "Architecture", "Engineering", HG, DM, "Rafael Masó"], 30,
  "On Carrer de Santa Eugènia, facing the pale front and ceramic pinnacles of the mill."),
 ("29", "edifici-de-les-aligues", "The Eagles Building | Edifici de les Àligues", "history",
  ["Notable Building", H, "Architecture", DM, "Fuses-Viader"], 20,
  "In the Plaça de Sant Domènec, facing the carved Renaissance doorway of Les Àligues."),
 ("30", "placa-de-sant-domenec", "Sant Domènec Square | Plaça de Sant Domènec", "culturalHeritage",
  ["Public Square", H, "Gothic", FV], 20,
  "In the square at the top of the old town, at the foot of the steps up to the convent."),
 ("31", "torre-gironella", "Gironella Tower | Torre Gironella", "history",
  ["Monument", H, "War", "Viewpoint", FV], 30,
  "At the top of the wall walk, among the ruins of the Gironella tower."),
 ("32", "basilica-de-sant-feliu", "Basilica of Sant Feliu | Basílica de Sant Feliu", "sacredSites",
  ["Religious Building", "Faith", "Gothic", H, IL], 25,
  "In the Plaça de Sant Feliu, looking up at the bell tower that stops short of a spire."),
 ("33", "placa-de-la-independencia", "Independence Square | Plaça de la Independència", "culturalHeritage",
  ["Public Square", H, "Neoclassical", F, FV, DM, "Martí Sureda"], 30,
  "By the monument in the middle of the square, inside its ring of arcades."),
 ("34", "parc-de-la-devesa", "Devesa Park | Parc de la Devesa", "natureAndParks",
  ["Park", "Green Escape", H, FV], 60,
  "At the edge of the park by the Passeig del Ter, among the plane tree avenues."),
 ("35", "auditori-de-girona", "Girona Auditorium | Auditori de Girona", "musicAndPerformance",
  [V, "Performance", C, "Park"], 40,
  "On the edge of the Parc de la Devesa, outside the modern concert hall among the trees."),
]

COORD_OVERRIDE = {}  # every supplied point kept; see coordinate-audit.txt and the README
SKIP_IMAGES = {}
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
    num, slug, title, cat, tags, radius, caption = spec
    code = "gro"
    d = folder(num)
    lat, lon = COORD_OVERRIDE.get(slug, coords(d))
    script = glob.glob(f"{d}/*_clean.txt"); assert len(script) == 1, (d, script)
    ps = paras(script[0])
    mp3 = glob.glob(f"{d}/*.mp3"); assert len(mp3) == 1, d
    webps = glob.glob(f"{d}/*.webp")
    hero = [w for w in webps if re.search(r"[_-]hero\.webp$", w)]; assert len(hero) == 1, d
    rest = sorted((w for w in webps if w not in hero and img_no(w) not in SKIP_IMAGES.get(slug, ())), key=img_no)
    assert len(rest) == len(webps) - 1, d
    stem = f"{code}-{slug}"
    os.makedirs(f"{STAGE}/audio", exist_ok=True); os.makedirs(f"{STAGE}/images", exist_ok=True)
    shutil.copyfile(mp3[0], f"{STAGE}/audio/{stem}.mp3")
    shutil.copyfile(hero[0], f"{STAGE}/images/{stem}_hero.webp")
    extra = []
    for i, w in enumerate(rest, start=2):
        shutil.copyfile(w, f"{STAGE}/images/{stem}_{i}.webp")
        extra.append(f"{BASE}images/{stem}_{i}.webp")
    dur = duration(mp3[0])
    key = f"{code}:{stem}"
    hero_url = f"{BASE}images/{stem}_hero.webp"
    return {
        "id": str(uuid.uuid5(NS, f"atlas-tour:{key}")),
        "createdAt": TODAY,
        "title": title,
        "shortDescription": short(ps[0]),
        "longDescription": ps[0] + "\n\n" + ps[2],
        "makerId": CODES[code],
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
        "city": CITY,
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
    assert len({s[1] for s in SPEC}) == len(SPEC) == 34
    assert len({s[0] for s in SPEC}) == 34
    for s in SPEC:
        assert len(s[6]) <= 110, (s[1], len(s[6]))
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
    if not any(m["id"] == GRO_ID for m in data["makers"]):
        prev = next(i for i, m in enumerate(data["makers"]) if m["id"] == PREV_ID)
        data["makers"].insert(prev + 1, {
            "id": GRO_ID, "displayName": "Atlas Studio GRO", "platform": "dozent", "handle": "atlas.gro",
            "avatarURL": None, "avatarEmoji": "🇪🇸",
            "bio": "Atlas Studio's Girona bureau: the widest Gothic nave in the world at the top of ninety steps; "
                   "river houses that were grey until the 1980s; a red iron bridge from Eiffel's company; a flour "
                   "mill dressed up by Rafael Masó; and the Roca brothers' kitchens, from three Michelin stars to "
                   "an ice cream counter.",
            "websiteURL": None})
    data["tours"].extend(new)
    with open(CAT, "wb") as f:
        f.write(json.dumps(data, indent=2, ensure_ascii=False).encode() + b"\n")
    print(f"added {len(new)} tours; maker GRO {GRO_ID}")


if __name__ == "__main__":
    main()
