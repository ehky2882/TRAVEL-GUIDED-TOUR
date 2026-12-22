#!/usr/bin/env python3
"""Build the Serra da Estrela batch from the Dropbox drop: 19 singles for a new studio, Atlas Studio COV (Covilha).
Adapted from drafts/danang-batch1/tools/wire_danang.py; the city is per tour here. No script 14 was supplied.
Usage: python3 -I wire_covilha.py <unzipped drop> <stage dir>   (run once: refuses colliding ids)"""
import json, os, re, shutil, subprocess, sys, uuid, glob, math

DROP = sys.argv[1] if len(sys.argv) > 1 else "drop/x"
STAGE = sys.argv[2] if len(sys.argv) > 2 else "stage"
CAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../TRAVEL GUIDED TOUR/Resources/Tours.json")
BASE = "https://ehky2882.github.io/TRAVEL-GUIDED-TOUR/"
TODAY = "2026-12-22"
NS = uuid.NAMESPACE_URL
DM = "Designed by a Master"
COUNTRY = "Portugal"
COV, MAN, SEI, CEL, GOU = "Covilhã", "Manteigas", "Seia", "Celorico da Beira", "Gouveia"

PREV_ID = str(uuid.uuid5(NS, "atlas-maker:dad"))
COV_ID = str(uuid.uuid5(NS, "atlas-maker:cov"))
CODE = "cov"

V, F, H, C, HG, IL, FV, AD = ("Venue", "Food", "History", "Contemporary", "Hidden Gem", "Iconic Landmark",
                              "Free to Visit", "After Dark")
NB, AR, MU, EN, VP, W = "Notable Building", "Architecture", "Museum", "Engineering", "Viewpoint", "War"
WF, CO, RB, FA, GE = "Waterfront", "Commerce", "Religious Building", "Faith", "Green Escape"

# script no., slug, city, title, category, tags, radius, caption   (no. 14 was never supplied)
SPEC = [
 ("01", "pousada-serra-da-estrela", COV, "Pousada Serra da Estrela", "architecture",
  [NB, AR, H, VP, DM, "Eduardo Souto de Moura", "Cottinelli Telmo"], 40,
  "On the approach road below the hotel, far enough back to take in the whole front."),
 ("02", "casa-de-sao-lourenco", MAN, "Casa de São Lourenço", "architecture",
  [NB, AR, C, VP, DM, "Rogério de Azevedo", "Site Specific Arquitectura"], 40,
  "By the hotel entrance, with the Zêzere valley falling away below."),
 ("03", "casa-das-penhas-douradas", MAN, "Casa das Penhas Douradas", "architecture", [NB, AR, H, C], 40,
  "In front of the hotel, on the high ground above Manteigas."),
 ("04", "queijaria-manteigas", MAN, "Queijaria Manteigas", "foodAndDrink", [V, F, CO], 15,
  "At number forty-nine, Rua Primeiro de Maio, in the middle of Manteigas."),
 ("05", "paco-100-pressa", COV, "Paço 100 Pressa", "foodAndDrink", [NB, F, H], 15,
  "At number three, Travessa de São Tiago, in the old centre of Covilhã."),
 ("06", "museu-do-pao", SEI, "Bread Museum Restaurant | Restaurante Museu do Pão", "foodAndDrink",
  [MU, F, H], 40, "At the Quinta Fonte do Marrão, on the edge of Seia."),
 ("07", "cafe-primor", COV, "Café Primor", "foodAndDrink", [V, F], 15,
  "On Rua João Alves da Silva, by the terrace, near the courthouse."),
 ("08", "burel-factory", MAN, "Burel Factory", "culturalHeritage", [NB, H, EN, CO, "Fashion"], 40,
  "At Amieiros Verdes, on the southern edge of Manteigas, in front of the mill."),
 ("09", "solar-do-queijo", CEL, "Cheese Manor | Solar do Queijo", "foodAndDrink", [MU, NB, F, CO], 25,
  "On Largo de Santa Maria, a short walk below the castle."),
 ("10", "carpinteira-footbridge", COV, "Carpinteira Footbridge | Ponte Pedonal da Ribeira da Carpinteira",
  "architecture", ["Bridge", AR, EN, C, VP, FV, DM, "João Luís Carrilho da Graça"], 40,
  "At one end of the footbridge, looking out over the ravine."),
 ("11", "museu-de-lanificios", COV, "Wool Museum | Museu de Lanifícios", "culturalHeritage", [MU, H, CO, EN], 40,
  "At the University of Beira Interior's oldest campus, near the Goldra stream."),
 ("12", "elevador-de-santo-andre", COV, "Santo André Lift | Elevador de Santo André", "architecture",
  ["Civic", AR, EN, C, VP], 25, "At the foot of the Santo André steps, by the lift station."),
 ("13", "museu-abel-manta", GOU, "Abel Manta Museum of Modern Art | Museu Municipal de Arte Moderna Abel Manta",
  "visualArt", [MU, "Art", "Modernist", HG], 25,
  "On Rua Direita, in front of the manor house with the coat of arms over the door."),
 ("15", "nossa-senhora-da-boa-estrela", COV, "Our Lady of the Good Star | Nossa Senhora da Boa Estrela",
  "sacredSites", ["Monument", FA, "Art", "Public Art", FV, HG], 40,
  "At Covão do Boi, just off the road below the Torre, facing the rock wall."),
 ("16", "covao-dametade", MAN, "Covão d'Ametade", "natureAndParks", ["Park", GE, VP, FV], 60,
  "On the flat floor of the basin, among the birch trees by the stream."),
 ("17", "poco-do-inferno", MAN, "Hell's Well | Poço do Inferno", "natureAndParks", ["Park", GE, VP, FV], 60,
  "At the viewpoint below the falls."),
 ("18", "torre", SEI, "Torre", "natureAndParks", ["Tower", H, VP, IL, FV], 60,
  "At the summit of the Serra da Estrela, by the round-topped stone tower."),
 ("19", "castelo-de-linhares", CEL, "Linhares Castle | Castelo de Linhares", "history", [NB, H, W, "Gothic", VP], 40,
  "At the top of Linhares da Beira, by the castle walls."),
 ("20", "praia-fluvial-de-loriga", SEI, "Loriga River Beach | Praia Fluvial de Loriga", "natureAndParks",
  [WF, GE, H], 60, "On the rocks beside the pools, facing upstream, towards the mountains."),
]

# Loriga: supplied point was ~2.9 km north of the beach; this is OSM's swimming area, matched by Vagamundos.
# Poco do Inferno: supplied point was a roadside viewpoint ~185 m from the falls; this is OSM's waterfall node.
COORD_OVERRIDE = {"praia-fluvial-de-loriga": (40.3273033, -7.6784268), "poco-do-inferno": (40.3725377, -7.5165289)}
# The Loriga "clean" script carried its years spelled out for the voice; the transcript shows figures.
TEXT_FIX = {"two thousand and twenty-two": "2022", "two thousand and twenty-three": "2023",
            "nineteen ninety-eight": "1998"}


def folder(num):
    m = [d for d in glob.glob(f"{DROP}/*") if os.path.isdir(d) and glob.glob(f"{d}/serra_{num}_*.txt")]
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
    return [p for p in ps if p]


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
    num, slug, city, title, cat, tags, radius, caption = spec
    d = folder(num)
    lat, lon = COORD_OVERRIDE.get(slug, coords(d))
    script = [p for p in glob.glob(f"{d}/serra_{num}_*.txt") if not p.endswith("_TTS.txt")]
    assert len(script) == 1, (d, script)
    ps = paras(script[0]); assert len(ps) >= 3, (slug, len(ps))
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
        "makerId": COV_ID,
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
    assert len({s[1] for s in SPEC}) == len(SPEC) == 19
    assert len({s[0] for s in SPEC}) == 19
    for s in SPEC:
        assert len(s[7]) <= 110, (s[1], len(s[7]))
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
    if not any(m["id"] == COV_ID for m in data["makers"]):
        prev = next(i for i, m in enumerate(data["makers"]) if m["id"] == PREV_ID)
        data["makers"].insert(prev + 1, {
            "id": COV_ID, "displayName": "Atlas Studio COV", "platform": "dozent", "handle": "atlas.cov",
            "avatarURL": None, "avatarEmoji": "🇵🇹",
            "bio": "Atlas Studio's Serra da Estrela bureau, based in Covilhã: a mill town that climbs its hill by lift "
                   "and footbridge, a sanatorium turned hotel, a Madonna cut into the granite below the highest point "
                   "in mainland Portugal, and the wool and cheese that come off the same sheep.",
            "websiteURL": None})
    data["tours"].extend(new)
    with open(CAT, "wb") as f:
        f.write(json.dumps(data, indent=2, ensure_ascii=False).encode() + b"\n")
    print(f"added {len(new)} tours; maker COV {COV_ID}")


if __name__ == "__main__":
    main()
