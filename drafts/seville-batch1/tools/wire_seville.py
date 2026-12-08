#!/usr/bin/env python3
"""Build the Seville batch from the Dropbox drop: 44 singles for a new studio, Atlas Studio SVQ (Seville).
Adapted from drafts/osaka-batch1/tools/wire_osaka.py. Folders are matched by script number (01-45; 29 is absent by
the contributor's intent). The drop's folder names carry #U00XX escapes for accented letters; decode them first
(the README says how). Writes renamed media into <stage>/{audio,images}, a coordinates.tsv, and merges into Tours.json.

Usage: python3 -I wire_seville.py <unzipped, decoded drop> <stage dir>   (run once: refuses colliding ids)"""
import json, os, re, shutil, subprocess, sys, uuid, glob, math

DROP = sys.argv[1] if len(sys.argv) > 1 else "drop/x"
STAGE = sys.argv[2] if len(sys.argv) > 2 else "stage"
CAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../TRAVEL GUIDED TOUR/Resources/Tours.json")
BASE = "https://ehky2882.github.io/TRAVEL-GUIDED-TOUR/"
TODAY = "2026-12-08"
NS = uuid.NAMESPACE_URL
DM = "Designed by a Master"
COUNTRY = "Spain"

PREV_ID = str(uuid.uuid5(NS, "atlas-maker:osa"))
SVQ_ID = str(uuid.uuid5(NS, "atlas-maker:svq"))
CODE = "svq"

V, F, H, C, HG, IL, FV, AD = ("Venue", "Food", "History", "Contemporary", "Hidden Gem", "Iconic Landmark",
                              "Free to Visit", "After Dark")
NB, AR = "Notable Building", "Architecture"

# script no., slug, title, category, tags, radius, caption, city
RB, PS, MU, MK, BR, BQ, G, FA = ("Religious Building", "Public Square", "Museum", "Market", "Bridge", "Baroque",
                                 "Gothic", "Faith")
FIG, VC, CYO = "Leonardo de Figueroa", "Guillermo Vázquez Consuegra", "Cruz y Ortiz"
S = "Seville"
SPEC = [
 ("01", "hotel-alfonso-xiii", "Hotel Alfonso XIII", "architecture", [NB, AR, H, IL, DM, "José Espiau y Muñoz"], 30,
  "On Calle San Fernando, facing the long red-brick and tile palace beside the old Tobacco Factory.", S),
 ("02", "corral-del-rey", "Corral del Rey", "hiddenGems", [NB, H, HG], 20,
  "On the cobbled lane of Corral del Rey, between the two whitewashed houses that face each other.", S),
 ("03", "hotel-mercer-sevilla", "Hotel Mercer Sevilla", "architecture", [NB, AR, C, HG, DM, CYO], 20,
  "On Calle Castelar in the Arenal, outside the classical front with the hotel's name by the door.", S),
 ("04", "palacio-de-villapanes", "Palacio de Villapanés", "history", [NB, H, "Baroque", HG], 25,
  "On Calle Santiago, facing the long palace front and its marble-columned doorway.", S),
 ("05", "casa-1800", "Casa 1800", "hiddenGems", [NB, H, HG], 15,
  "On Calle Rodrigo Caro in Santa Cruz, outside the townhouse with iron balconies and a heavy door.", S),
 ("06", "eslava", "Eslava", "foodAndDrink", [V, F, HG], 20,
  "On Calle Eslava in San Lorenzo, by the high tables outside the bar.", S),
 ("07", "la-brunilda", "La Brunilda", "foodAndDrink", [V, F], 20,
  "On Calle Galera in the Arenal, outside the blue entrance.", S),
 ("08", "bodeguita-casablanca", "Bodeguita Casablanca", "foodAndDrink", [V, F], 20,
  "On Calle Adolfo Rodríguez Jurado in the Arenal, outside the small corner bar.", S),
 ("09", "las-golondrinas", "Las Golondrinas", "foodAndDrink", [V, F, "Literature"], 20,
  "On Calle Antillano Campos in Triana, outside the small tiled bar.", S),
 ("10", "abantal", "Abantal", "foodAndDrink", [V, F, C], 20,
  "On Calle Alcalde José de la Bandera in Nervión, outside the discreet ground-floor front.", S),
 ("11", "el-rinconcillo", "El Rinconcillo", "foodAndDrink", [V, F, H, IL], 20,
  "On the corner of Calle Gerona and Calle Alhóndiga, across from the church of Santa Catalina.", S),
 ("12", "casa-morales", "Casa Morales", "foodAndDrink", [V, F, H, HG], 20,
  "On Calle García de Vinuesa, outside the old shopfront of the bodega.", S),
 ("13", "bar-garlochi", "Bar Garlochí", "foodAndDrink", [V, F, FA, HG, AD], 20,
  "On Calle Boteros, between the Plaza de la Alfalfa and the Plaza del Pan, by the bar's door.", S),
 ("14", "bar-alfalfa", "Bar Alfalfa", "foodAndDrink", [V, F, AD], 20,
  "At the top of the Plaza de la Alfalfa, by the tiny bar on the corner of Calle Candilejo.", S),
 ("15", "mercado-de-feria", "Feria Market | Mercado de Feria", "foodAndDrink", [MK, F, "Commerce", H], 25,
  "In the Plaza de Calderón de la Barca, at the back of the market beside Omnium Sanctorum.", S),
 ("16", "centro-ceramica-triana", "Triana Ceramics Centre | Centro Cerámica Triana", "culturalHeritage",
  [MU, "Art", H, HG], 25,
  "On Calle Antillano Campos in Triana, outside the old Santa Ana pottery works.", S),
 ("17", "populart", "Populart", "hiddenGems", [V, "Art", "Commerce", HG], 15,
  "In the Pasaje de Vila in Santa Cruz, outside the little ceramics shop at number four.", S),
 ("18", "mercado-de-triana", "Triana Market | Mercado de Triana", "history", [MK, F, "Crime", H], 30,
  "At the Triana end of the Puente de Triana, beside the tiled market building.", S),
 ("19", "calle-sierpes", "Calle Sierpes", "culturalHeritage", ["District", "Commerce", H, FV], 40,
  "On Calle Sierpes, the long pedestrian shopping street between La Campana and the town hall.", S),
 ("20", "real-alcazar-de-sevilla", "Royal Alcázar of Seville | Real Alcázar de Sevilla", "history",
  [NB, "Power", AR, H, IL], 40,
  "In the Patio de la Montería, just inside the Lion Gate, facing King Pedro's palace.", S),
 ("21", "setas-de-sevilla", "Metropol Parasol | Setas de Sevilla", "architecture",
  [PS, AR, C, "Viewpoint", IL, DM, "Jürgen Mayer H."], 40,
  "In the Plaza de la Encarnación, standing under the great timber canopy.", S),
 ("22", "plaza-de-espana", "Plaza de España", "architecture", [PS, AR, H, IL, FV, DM, "Aníbal González"], 40,
  "In the Plaza de España, facing the great half-circle of brick and tile across the canal.", S),
 ("23", "casa-de-pilatos", "Pilate's House | Casa de Pilatos", "history", [NB, AR, "Art", H], 25,
  "In the Plaza de Pilatos, facing the white marble gateway in the white wall.", S),
 ("24", "palacio-de-las-duenas", "Palace of Las Dueñas | Palacio de las Dueñas", "history",
  [NB, "Literature", H], 25,
  "On Calle Dueñas, by the entrance arch in the palace's long wall.", S),
 ("25", "palacio-de-lebrija", "Lebrija Palace | Palacio de Lebrija", "history", [MU, "Art", H, HG], 20,
  "On Calle Cuna, outside the plain doorway of number eight.", S),
 ("26", "hospital-de-los-venerables", "Hospital de los Venerables", "architecture",
  [RB, BQ, "Art", DM, FIG], 25,
  "In the Plaza de los Venerables in Santa Cruz, facing the Baroque doorway.", S),
 ("27", "hospital-de-la-santa-caridad", "Hospital of the Holy Charity | Hospital de la Santa Caridad",
  "visualArt", [RB, "Art", FA, BQ], 25,
  "On Calle Temprado, facing the whitewashed church front of San Jorge with its tile panels.", S),
 ("28", "centro-andaluz-de-arte-contemporaneo",
  "Andalusian Centre of Contemporary Art | Centro Andaluz de Arte Contemporáneo", "visualArt",
  [MU, "Art", H, C], 40,
  "On the Isla de la Cartuja, by the old monastery and its bottle-shaped brick kilns.", S),
 ("30", "caixaforum-sevilla", "CaixaForum Sevilla", "architecture", [MU, AR, C, DM, VC], 30,
  "At the foot of the Torre Sevilla, by the low glowing canopy over the entrance ramps.", S),
 ("31", "puente-de-isabel-ii", "Triana Bridge | Puente de Isabel II", "architecture",
  [BR, "Engineering", H, IL, "Viewpoint", FV], 30,
  "In the middle of the iron bridge, on the downstream side, facing the Torre del Oro.", S),
 ("32", "calle-betis", "Calle Betis", "culturalHeritage", ["Waterfront", "District", H, "Viewpoint", FV, AD], 40,
  "On the riverside of Calle Betis in Triana, with the old city across the water.", S),
 ("33", "parque-de-maria-luisa", "María Luisa Park | Parque de María Luisa", "natureAndParks",
  ["Park", "Green Escape", H, FV], 60,
  "On one of the shady avenues of the park, among the tiled benches and water channels.", S),
 ("34", "alameda-de-hercules", "Alameda de Hércules", "history", [PS, H, FV, AD], 60,
  "On the long tree-lined promenade, between its pairs of columns.", S),
 ("35", "iglesia-de-san-luis-de-los-franceses",
  "Church of San Luis de los Franceses | Iglesia de San Luis de los Franceses", "sacredSites",
  [RB, BQ, FA, AR, DM, FIG], 25,
  "On Calle San Luis, facing the Baroque church front with its two towers and dome.", S),
 ("36", "plaza-del-salvador", "Plaza del Salvador", "sacredSites", [RB, PS, BQ, FA, H, DM, FIG], 30,
  "In the Plaza del Salvador, facing the great front of the Iglesia del Salvador.", S),
 ("37", "puente-del-alamillo", "Alamillo Bridge | Puente del Alamillo", "architecture",
  [BR, "Engineering", C, DM, "Santiago Calatrava"], 40,
  "In the Parque del Alamillo, looking towards the river and the leaning white tower.", S),
 ("38", "catedral-de-sevilla", "Seville Cathedral and the Giralda | Catedral de Sevilla y la Giralda",
  "sacredSites", [RB, "Tower", G, FA, IL, "Viewpoint"], 40,
  "In the Plaza Virgen de los Reyes, by the fountain, below the Giralda.", S),
 ("39", "archivo-general-de-indias", "General Archive of the Indies | Archivo General de Indias", "history",
  [NB, H, "Commerce", DM, "Juan de Herrera"], 30,
  "On the Avenida de la Constitución, facing the plain square building between cathedral and Alcázar.", S),
 ("40", "real-maestranza", "Real Maestranza Bullring | Plaza de Toros de la Real Maestranza",
  "culturalHeritage", [V, "Performance", H, BQ, IL], 40,
  "On the Paseo de Cristóbal Colón, facing the bullring's whitewashed and ochre front.", S),
 ("41", "palacio-de-san-telmo", "San Telmo Palace | Palacio de San Telmo", "history",
  ["Civic", "Power", "Maritime", BQ, DM, FIG], 40,
  "On the Avenida de Roma by the Puerta de Jerez, facing the palace's carved portal.", S),
 ("42", "torre-del-oro", "Tower of Gold | Torre del Oro", "history",
  ["Tower", "Waterfront", "Maritime", "War", IL], 30,
  "On the riverside Paseo de Cristóbal Colón, at the foot of the golden twelve-sided tower.", S),
 ("43", "santa-maria-la-blanca", "Church of Santa María la Blanca | Iglesia de Santa María la Blanca",
  "sacredSites", [RB, FA, BQ, HG], 20,
  "On Calle Santa María la Blanca, facing the plain Gothic doorway of the church.", S),
 ("44", "estacion-santa-justa", "Santa Justa Station | Estación de Santa Justa", "architecture",
  ["Civic", AR, "Engineering", C, DM, CYO], 40,
  "On the Avenida de Kansas City, in front of the station's great entrance canopy.", S),
 ("45", "reales-atarazanas", "Royal Shipyards | Reales Atarazanas", "history",
  [NB, "Maritime", H, G, DM, VC], 30,
  "In the Arenal, by the long plain brick wall of the royal shipyards.", S),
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
        "makerId": SVQ_ID,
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
    assert len({s[1] for s in SPEC}) == len(SPEC) == 44
    assert len({s[0] for s in SPEC}) == 44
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
    if not any(m["id"] == SVQ_ID for m in data["makers"]):
        prev = next(i for i, m in enumerate(data["makers"]) if m["id"] == PREV_ID)
        data["makers"].insert(prev + 1, {
            "id": SVQ_ID, "displayName": "Atlas Studio SVQ", "platform": "dozent", "handle": "atlas.svq",
            "avatarURL": None, "avatarEmoji": "🇪🇸",
            "bio": "Atlas Studio's Seville bureau: a cathedral built so big its canons would be taken for mad; "
                   "a palace a Christian king signed in Arabic; Calatrava's bridge that stands up by leaning; "
                   "a timber canopy the whole city calls the mushrooms; and the tapas bars, from a 1670 counter "
                   "that still chalks your bill to a Holy Week shrine that built an altar to a queen.",
            "websiteURL": None})
    data["tours"].extend(new)
    with open(CAT, "wb") as f:
        f.write(json.dumps(data, indent=2, ensure_ascii=False).encode() + b"\n")
    print(f"added {len(new)} tours; maker SVQ {SVQ_ID}")


if __name__ == "__main__":
    main()
