#!/usr/bin/env python3
"""Build the San Sebastian batch from the Dropbox drop: 40 singles for a new studio, Atlas Studio EAS.
Adapted from drafts/covilha-batch1/tools/wire_san_sebastian.py.
Usage: python3 -I wire_san_sebastian.py <unzipped drop> <stage dir>   (run once: refuses colliding ids)"""
import json, os, re, shutil, subprocess, sys, uuid, glob, math

DROP = sys.argv[1] if len(sys.argv) > 1 else "drop/x"
STAGE = sys.argv[2] if len(sys.argv) > 2 else "stage"
CAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../TRAVEL GUIDED TOUR/Resources/Tours.json")
BASE = "https://ehky2882.github.io/TRAVEL-GUIDED-TOUR/"
TODAY = "2026-12-29"
NS = uuid.NAMESPACE_URL
DM = "Designed by a Master"
COUNTRY = "Spain"

PREV_ID = str(uuid.uuid5(NS, "atlas-maker:cov"))
EAS_ID = str(uuid.uuid5(NS, "atlas-maker:eas"))
CODE = "eas"

# script no., city, title, category, tags, radius, caption   (13, 28, 29 and 43 were never supplied)
SPEC = [
 ('01', 'San Sebastián', 'Hotel María Cristina', 'architecture',
  ['Notable Building', 'Architecture', 'History', 'Iconic Landmark', 'Designed by a Master', 'Charles Mewès'], 30,
  'On the riverside, with the Urumea behind you, facing the long stone front.'),
 ('02', 'San Sebastián', 'Hotel de Londres y de Inglaterra', 'history',
  ['Notable Building', 'History', 'Waterfront', 'Viewpoint'], 30,
  'On the Paseo de la Concha, by the white railings, turned back to face the hotel.'),
 ('03', 'San Sebastián', 'Akelarre', 'foodAndDrink',
  ['Venue', 'Food', 'Contemporary', 'Viewpoint', 'Iconic Landmark', 'Designed by a Master', 'Mecanismo'], 40,
  'On the western slope of Monte Igueldo, with nothing in front but the sea.'),
 ('04', 'San Sebastián', 'Arzak', 'foodAndDrink',
  ['Venue', 'Food', 'History', 'Iconic Landmark'], 20,
  'At number 273, Avenida Alcalde Elósegui, on the Miracruz hill.'),
 ('05', 'San Sebastián', 'Bar Nestor', 'foodAndDrink',
  ['Venue', 'Food', 'Iconic Landmark'], 15,
  'At number eleven, Pescadería Street, in the old town.'),
 ('06', 'San Sebastián', 'La Cuchara de San Telmo', 'foodAndDrink',
  ['Venue', 'Food', 'Contemporary', 'Hidden Gem'], 15,
  'In the narrow lane behind the San Telmo museum, in the back corner of the old town.'),
 ('07', 'San Sebastián', 'Casa Urola', 'foodAndDrink',
  ['Venue', 'Food', 'History'], 15,
  'At number twenty, Fermín Calbetón Street, in the old town.'),
 ('08', 'San Sebastián', 'Ganbara', 'foodAndDrink',
  ['Venue', 'Food', 'History'], 15,
  'At number twenty-one, San Jerónimo Street, in the old town.'),
 ('09', 'San Sebastián', 'Borda Berri', 'foodAndDrink',
  ['Venue', 'Food', 'Hidden Gem'], 15,
  'At number twelve, Fermín Calbetón Street, in the old town.'),
 ('10', 'San Sebastián', 'Txepetxa', 'foodAndDrink',
  ['Venue', 'Food', 'History'], 15,
  'At number five, Pescadería Street, in the old town.'),
 ('11', 'Errenteria', 'Mugaritz', 'foodAndDrink',
  ['Venue', 'Food', 'Contemporary', 'Iconic Landmark'], 40,
  'In the hills between Astigarraga and Errenteria, at the end of the country lane.'),
 ('12', 'Getaria', 'Elkano', 'foodAndDrink',
  ['Venue', 'Food', 'Maritime', 'Iconic Landmark'], 20,
  "At number two, Herrerieta Street, a short walk up from Getaria's harbour."),
 ('14', 'San Sebastián', 'La Viña', 'foodAndDrink',
  ['Venue', 'Food', 'History', 'Iconic Landmark'], 15,
  'At number three, Calle 31 de Agosto, in the old town.'),
 ('15', 'San Sebastián', 'Antonio Bar', 'foodAndDrink',
  ['Venue', 'Food', 'Hidden Gem'], 20,
  'At number three, Bergara Street, in the centre.'),
 ('16', 'San Sebastián', 'Bodega Donostiarra', 'foodAndDrink',
  ['Venue', 'Food', 'History'], 20,
  'At number thirteen, Peña y Goñi Street, in Gros.'),
 ('17', 'Astigarraga', 'Petritegi Cider House | Petritegi Sagardotegia', 'foodAndDrink',
  ['Venue', 'Food', 'History', 'Notable Building'], 40,
  'In the hills at Astigarraga, in front of the old stone farmhouse.'),
 ('18', 'San Sebastián', 'Casa Ponsol', 'culturalHeritage',
  ['Venue', 'Fashion', 'Commerce', 'History'], 15,
  'At number four, Narrika Street, in the old town.'),
 ('19', 'San Sebastián', 'Aitor Lasa Gaztategia', 'foodAndDrink',
  ['Venue', 'Food', 'Commerce', 'Hidden Gem'], 15,
  'At number twelve, Aldamar Street, opposite the La Bretxa market.'),
 ('20', 'San Sebastián', 'Loreak Mendian', 'hiddenGems',
  ['Venue', 'Fashion', 'Commerce', 'Contemporary'], 20,
  'At number twenty-two, Garibay Street, in the centre.'),
 ('21', 'San Sebastián', 'Casa Otaegui', 'foodAndDrink',
  ['Venue', 'Food', 'History'], 15,
  'At number fifteen, Narrika Street, in the old town.'),
 ('22', 'San Sebastián', 'La Bretxa Market | Mercado de la Bretxa', 'foodAndDrink',
  ['Market', 'Food', 'Commerce', 'History', 'Designed by a Master', 'Antonio Cortázar', 'José de Goicoa'], 30,
  'By the market building on Aldamar Street, on the edge of the old town.'),
 ('23', 'San Sebastián', 'Kaxilda', 'literature',
  ['Venue', 'Literature', 'Food', 'Hidden Gem'], 20,
  'At number two, Arroka Street, in Amara.'),
 ('24', 'San Sebastián', 'Kursaal', 'architecture',
  ['Venue', 'Architecture', 'Performance', 'Contemporary', 'Iconic Landmark', 'Designed by a Master', 'Rafael Moneo'], 40,
  'At the mouth of the Urumea, on the Gros side, facing the two glass blocks.'),
 ('25', 'San Sebastián', 'San Telmo Museum | San Telmo Museoa', 'architecture',
  ['Museum', 'Architecture', 'Art', 'History', 'Contemporary', 'Designed by a Master', 'Nieto Sobejano'], 30,
  'In Plaza Zuloaga, at the back of the old town, where Monte Urgull begins.'),
 ('26', 'San Sebastián', 'Tabakalera', 'visualArt',
  ['Venue', 'Art', 'History', 'Contemporary', 'Viewpoint', 'Designed by a Master', 'Jon and Naiara Montero'], 40,
  'In the square in front of the old factory, beside the railway.'),
 ('27', 'Hernani', 'Chillida Leku', 'visualArt',
  ['Museum', 'Park', 'Art', 'Green Escape', 'Designed by a Master', 'Joaquín Montero'], 80,
  'On the meadow in front of the Zabalaga farmhouse, among the sculptures.'),
 ('30', 'San Sebastián', 'The Comb of the Wind | Peine del Viento', 'visualArt',
  ['Monument', 'Waterfront', 'Art', 'Public Art', 'Iconic Landmark', 'Free to Visit', 'Designed by a Master', 'Luis Peña Ganchegui'], 40,
  'At the western end of the bay, on the granite square at the foot of Monte Igueldo.'),
 ('31', 'San Sebastián', 'Empty Construction | Construcción vacía', 'visualArt',
  ['Monument', 'Waterfront', 'Art', 'Public Art', 'Free to Visit'], 40,
  'On the Paseo Nuevo, at the western tip of Monte Urgull, in front of the sculpture.'),
 ('32', 'San Sebastián', 'Miramar Palace | Palacio de Miramar', 'architecture',
  ['Notable Building', 'Architecture', 'Power', 'Viewpoint', 'Victorian', 'Designed by a Master', 'Selden Wornum'], 50,
  'In the palace gardens, on the headland between La Concha and Ondarreta.'),
 ('33', 'San Sebastián', 'Cathedral of the Good Shepherd | Catedral del Buen Pastor', 'sacredSites',
  ['Religious Building', 'Faith', 'History', 'Iconic Landmark', 'Designed by a Master', 'Manuel de Echave', 'Ramón Cortázar'], 40,
  'In the square in front of the cathedral.'),
 ('34', 'San Sebastián', 'Basilica of Santa María del Coro | Basílica de Santa María del Coro', 'sacredSites',
  ['Religious Building', 'Faith', 'Baroque', 'Commerce', 'Designed by a Master', 'Pedro Ignacio de Lizardi'], 25,
  'At the end of the Calle Mayor, facing the carved doorway.'),
 ('35', 'San Sebastián', 'Victoria Eugenia Theatre | Teatro Victoria Eugenia', 'musicAndPerformance',
  ['Venue', 'Performance', 'Architecture', 'History', 'Designed by a Master', 'Francisco de Urcola'], 30,
  'On the Paseo de la República Argentina, beside the river.'),
 ('36', 'San Sebastián', 'Koldo Mitxelena Cultural Centre | Koldo Mitxelena Kulturunea', 'literature',
  ['Library', 'Literature', 'History', 'Designed by a Master', 'Ramón Cortázar', 'Luis Elizalde'], 30,
  'At number nine, Urdaneta Street.'),
 ('37', 'San Sebastián', 'Igueldo Funicular | Funicular de Igueldo', 'history',
  ['Notable Building', 'Engineering', 'History', 'Viewpoint', 'Designed by a Master', 'Luis Elizalde'], 40,
  'At the lower station, at the far western end of the bay.'),
 ('38', 'San Sebastián', 'Mount Urgull | Monte Urgull', 'history',
  ['Park', 'War', 'History', 'Viewpoint', 'Green Escape', 'Free to Visit'], 100,
  'On Monte Urgull, at the end of the old town, beneath the castle and the statue.'),
 ('39', 'San Sebastián', 'New Promenade | Paseo Nuevo', 'natureAndParks',
  ['Waterfront', 'Viewpoint', 'Free to Visit'], 60,
  'On the promenade around the seaward side of Monte Urgull.'),
 ('40', 'San Sebastián', 'Zurriola Beach | Playa de la Zurriola', 'natureAndParks',
  ['Waterfront', 'Free to Visit'], 80,
  'On the promenade above the beach, in Gros, facing the sea.'),
 ('41', 'San Sebastián', 'María Cristina Bridge | Puente de María Cristina', 'architecture',
  ['Bridge', 'Architecture', 'History', 'Viewpoint', 'Free to Visit', 'Designed by a Master', 'Julio Zapata'], 40,
  'On the bridge, between the obelisks.'),
 ('42', 'San Sebastián', 'Cristina Enea Park | Parque Cristina Enea', 'natureAndParks',
  ['Park', 'Green Escape', 'History', 'Hidden Gem', 'Free to Visit'], 80,
  "In the park, among the old trees near the duke's house."),
 ('44', 'Pasaia', 'Albaola Maritime Factory | Albaola Itsas Kultur Faktoria', 'culturalHeritage',
  ['Venue', 'Maritime', 'Engineering', 'History'], 40,
  'On the waterfront at Pasai San Pedro, in front of the shipyard.'),
]

COORD_OVERRIDE = {"36": (43.3161417, -1.9815711)}   # folder carried no coordinate; the contributor sent this one
DROP_IMAGES = {"Borda Berri_3.webp"}                # shows another bar: the glasses read "Zeruko"

ONES = dict(zip("one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
                "seventeen eighteen nineteen".split(), range(1, 20)))
TENS = dict(zip("twenty thirty forty fifty sixty seventy eighty ninety".split(), range(20, 100, 10)))


def two(w):
    """'forty-six' -> 46, 'oh nine' -> 9, 'hundred' -> 0, else None"""
    w = w.lower()
    if w == "hundred": return 0
    if w.startswith("oh "): return ONES.get(w[3:])
    if w in ONES: return ONES[w] if ONES[w] >= 10 else None
    a, _, b = w.partition("-")
    return TENS[a] + (ONES[b] if b else 0) if a in TENS and (not b or b in ONES) else None


def years(txt):
    """The scripts spell years out for the voice; the on-screen transcript shows figures."""
    W = "[a-z]+(?:-[a-z]+)?"
    def dec(m): return str(ONES[m[1].lower()] * 100 + TENS[m[2][:-3] + "y"]) + "s"
    txt = re.sub(r"\b(eighteen|nineteen) ([a-z]+ties|[a-z]+nties)\b", dec, txt)
    def cen(m):
        v = two(m[2])
        return m[0] if v is None else str((20 if m[1].lower() == "twenty" else ONES[m[1].lower()]) * 100 + v)
    txt = re.sub(rf"\b(fifteen|sixteen|seventeen|eighteen|nineteen|twenty) (hundred|oh [a-z]+|{W})(?=\W)", cen, txt)
    def mil(m):
        k = ONES.get(m[1]) or two(m[1])
        return m[0] if k is None else str(2000 + k)
    return re.sub(rf"\b[Tt]wo thousand and ({W})(?=\W)", mil, txt)


def folder(num):
    m = [d for d in glob.glob(f"{DROP}/*") if os.path.isdir(d) and glob.glob(f"{d}/{num}_*_clean.txt")]
    assert len(m) == 1, (num, m)
    return m[0]


def coords(d):
    m = re.search(r"(-?\d+\.\d+),\s*(-?\d+\.\d+)\s*$", d)
    return (round(float(m.group(1)), 7), round(float(m.group(2)), 7))


def paras(path):
    txt = open(path, encoding="utf-8").read().replace("[beat]", "")
    txt = years(txt)
    ps = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", txt)]
    return [p for p in ps if p][1:]   # the first line is the title, which is not narrated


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
    num, city, title, cat, tags, radius, caption = spec
    d = folder(num)
    lat, lon = COORD_OVERRIDE.get(num) or coords(d)
    script = glob.glob(f"{d}/{num}_*_clean.txt")
    assert len(script) == 1, (d, script)
    slug = re.fullmatch(r"\d+_(.+)_clean\.txt", os.path.basename(script[0])).group(1)
    ps = paras(script[0]); assert len(ps) >= 3, (slug, len(ps))
    mp3 = glob.glob(f"{d}/*.mp3"); assert len(mp3) == 1, d
    webps = [w for w in glob.glob(f"{d}/*.webp") if os.path.basename(w) not in DROP_IMAGES]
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
        "makerId": EAS_ID,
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
    assert len({s[2] for s in SPEC}) == len(SPEC) == 40
    assert len({s[0] for s in SPEC}) == 40
    for s in SPEC:
        assert len(s[6]) <= 110, (s[2], len(s[6]))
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
    if not any(m["id"] == EAS_ID for m in data["makers"]):
        prev = next(i for i, m in enumerate(data["makers"]) if m["id"] == PREV_ID)
        data["makers"].insert(prev + 1, {
            "id": EAS_ID, "displayName": "Atlas Studio EAS", "platform": "dozent", "handle": "atlas.eas",
            "avatarURL": None, "avatarEmoji": "🇪🇸",
            "bio": "Atlas Studio's San Sebastián bureau: pintxo bars and burnt cheesecake in the old town, a queen's "
                   "summer resort around a shell-shaped bay, Chillida and Oteiza facing each other across the water, "
                   "and the cider houses, kitchens and shipyards in the hills and harbours nearby.",
            "websiteURL": None})
    data["tours"].extend(new)
    with open(CAT, "wb") as f:
        f.write(json.dumps(data, indent=2, ensure_ascii=False).encode() + b"\n")
    print(f"added {len(new)} tours; maker EAS {EAS_ID}")


if __name__ == "__main__":
    main()
