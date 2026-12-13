#!/usr/bin/env python3
"""Build the Da Nang batch from the Dropbox drop: 30 singles for a new studio, Atlas Studio DAD (Da Nang).
Adapted from drafts/luxembourg-batch1/tools/wire_luxembourg.py. Folders are matched by script number (01-30) via
`danang_NN_*.txt`, so the drop's #U00XX-escaped folder names need no decoding. Unlike Luxembourg, these scripts carry
no title line: paragraph 0 is the hook, 1 the orientation, 2 the first body paragraph. Writes renamed media into
<stage>/{audio,images}, a coordinates.tsv, and merges into Tours.json.

Usage: python3 -I wire_danang.py <unzipped drop> <stage dir>   (run once: refuses colliding ids)"""
import json, os, re, shutil, subprocess, sys, uuid, glob, math

DROP = sys.argv[1] if len(sys.argv) > 1 else "drop/x"
STAGE = sys.argv[2] if len(sys.argv) > 2 else "stage"
CAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../TRAVEL GUIDED TOUR/Resources/Tours.json")
BASE = "https://ehky2882.github.io/TRAVEL-GUIDED-TOUR/"
TODAY = "2026-12-13"
NS = uuid.NAMESPACE_URL
DM = "Designed by a Master"
COUNTRY = "Vietnam"
CITY = "Da Nang"  # contributor: "all Da Nang", including Ba Na, My Son and the Hai Van Gate

PREV_ID = str(uuid.uuid5(NS, "atlas-maker:lux"))
DAD_ID = str(uuid.uuid5(NS, "atlas-maker:dad"))
CODE = "dad"

V, F, H, C, HG, IL, FV, AD = ("Venue", "Food", "History", "Contemporary", "Hidden Gem", "Iconic Landmark",
                              "Free to Visit", "After Dark")
NB, AR, MU, EN, VP, W = "Notable Building", "Architecture", "Museum", "Engineering", "Viewpoint", "War"
WF, CO, RB, FA, GE = "Waterfront", "Commerce", "Religious Building", "Faith", "Green Escape"

# script no., slug, title, category, tags, radius, caption
SPEC = [
 ("01", "intercontinental-sun-peninsula", "InterContinental Danang Sun Peninsula Resort", "architecture",
  [NB, AR, C, VP, DM, "Bill Bensley"], 30,
  "At the lobby entrance, between the two great banyan trees, high on the Son Tra peninsula."),
 ("02", "naman-retreat", "Naman Retreat", "architecture",
  [NB, AR, EN, C, DM, "Vo Trong Nghia Architects"], 30,
  "At the beach bar beside the infinity pool, under the bamboo roof, with the sea beyond."),
 ("03", "tia-wellness-resort", "TIA Wellness Resort", "architecture", [NB, AR, WF, C], 30,
  "On Võ Nguyên Giáp, the beach road, outside the resort's gate."),
 ("04", "hyatt-regency-danang", "Hyatt Regency Danang", "architecture", [NB, WF, VP, C], 40,
  "On the beach in front of the resort, facing inland towards the Marble Mountains."),
 ("05", "bep-hen", "Bếp Hên", "foodAndDrink", [V, F], 15,
  "Outside number forty-seven Lê Hồng Phong, in the old centre of Hải Châu."),
 ("06", "banh-xeo-ba-duong", "Bánh Xèo Bà Dưỡng", "foodAndDrink", [V, F, HG], 20,
  "At the end of the alley at 280 Hoàng Diệu, among the plain tables."),
 ("07", "mi-quang-ba-mua", "Mì Quảng Bà Mua", "foodAndDrink", [V, F], 15,
  "On Trần Bình Trọng, outside numbers nineteen to twenty-one."),
 ("08", "hai-san-be-man", "Hải Sản Bé Mặn", "foodAndDrink", [V, F, "Maritime", WF], 20,
  "On Võ Nguyên Giáp, the beach road, among the seafood tanks, with the sea across the street."),
 ("09", "madame-lan", "Madame Lân", "foodAndDrink", [V, F, WF], 25,
  "At number four Bạch Đằng, on the bank of the Hàn River."),
 ("10", "xliii-specialty-coffee", "XLIII Specialty Coffee", "foodAndDrink",
  [V, F, AR, C, DM, "85 Architecture"], 25,
  "On Ngô Thì Sĩ, at the edge of the koi pond in front of the brick-and-glass roastery."),
 ("11", "the-local-beans", "The Local Beans", "foodAndDrink", [V, F], 20,
  "On Phan Châu Trinh, outside the roastery café at numbers 186 to 190."),
 ("12", "cong-ca-phe-bach-dang", "Cộng Cà Phê, Bạch Đằng", "foodAndDrink", [V, F, H, WF], 15,
  "On Bạch Đằng, the riverside road, outside the army-green café front."),
 ("13", "sky36", "SKY36", "foodAndDrink", [V, "Tower", VP, AD], 25,
  "At the top of the Novotel tower on Bạch Đằng, at the east-facing edge above the river."),
 ("14", "cho-han", "Han Market | Chợ Hàn", "culturalHeritage", ["Market", CO, F, H, IL], 40,
  "On the Bạch Đằng side of the market, the river at your back."),
 ("15", "cho-con", "Con Market | Chợ Cồn", "foodAndDrink", ["Market", F, CO, H], 40,
  "Where Hùng Vương meets Ông Ích Khiêm, facing the cluster of market buildings."),
 ("16", "non-nuoc-stone-village", "Non Nuoc Stone Carving Village | Làng đá mỹ nghệ Non Nước",
  "culturalHeritage", ["District", "Art", CO, FV], 40,
  "On the road of carving workshops at the foot of the Marble Mountains."),
 ("17", "cho-bac-my-an", "Bac My An Market | Chợ Bắc Mỹ An", "foodAndDrink", ["Market", F, HG], 30,
  "At number twenty-five Nguyễn Bá Lân, a few streets back from Mỹ Khê beach."),
 ("18", "museum-of-cham-sculpture", "Museum of Cham Sculpture | Bảo tàng Điêu khắc Chăm Đà Nẵng", "visualArt",
  [MU, "Art", H, "Colonial", DM, "Delaval & Auclair"], 30,
  "Facing the old museum building with the pointed roofs, above the Hàn River."),
 ("19", "da-nang-cathedral", "Da Nang Cathedral | Nhà thờ Chính tòa Đà Nẵng", "sacredSites",
  [RB, FA, "Gothic", "Colonial", IL], 25,
  "On Trần Phú, outside number 156, in front of the main door and its two statues."),
 ("20", "dien-hai-citadel", "Dien Hai Citadel | Thành Điện Hải", "history", ["Monument", H, W, "Power"], 40,
  "In Thạch Thang, facing the brick walls and the moat in front of them."),
 ("21", "marble-mountains", "Marble Mountains | Ngũ Hành Sơn", "natureAndParks",
  ["Park", FA, VP, GE, IL], 40,
  "At the foot of Thủy Sơn, the Mountain of Water, at the start of the climb."),
 ("22", "golden-bridge-ba-na", "Golden Bridge | Cầu Vàng", "architecture",
  ["Bridge", EN, C, VP, IL, DM, "TA Landscape Architecture"], 40,
  "On the walkway high in the Bà Nà Hills, looking back at the two giant hands."),
 ("23", "dragon-bridge", "Dragon Bridge | Cầu Rồng", "architecture",
  ["Bridge", EN, C, IL, AD, FV, DM, "Ammann & Whitney"], 40,
  "On the pavement of the Dragon Bridge, over the Hàn River."),
 ("24", "han-river-bridge", "Han River Bridge | Cầu Sông Hàn", "architecture",
  ["Bridge", EN, "Civic", AD, FV], 40,
  "On the Hàn River Bridge; the donors' plaque is on the western ramp, on Bạch Đằng."),
 ("25", "linh-ung-pagoda-bai-but", "Linh Ung Pagoda | Chùa Linh Ứng", "sacredSites",
  [RB, FA, "Monument", VP, IL], 40,
  "At Bãi Bụt on the Sơn Trà peninsula, at the foot of the great white statue."),
 ("26", "dong-dinh-museum", "Dong Dinh Museum | Bảo tàng Đồng Đình", "hiddenGems", [MU, H, HG, GE], 30,
  "In the forest on the Sơn Trà peninsula, near Linh Ứng pagoda, above the Bụt stream."),
 ("27", "hai-van-gate", "Hai Van Gate | Hải Vân Quan", "history", ["Monument", H, W, "Power", VP], 40,
  "At the top of the Hải Vân Pass, between the two arched brick gateways."),
 ("28", "my-khe-beach", "My Khe Beach | Bãi biển Mỹ Khê", "natureAndParks", [WF, GE, FV, IL], 60,
  "On the sand at Mỹ Khê, across the beach road from the hotels."),
 ("29", "nguyen-hien-dinh-tuong-theatre",
  "Nguyen Hien Dinh Tuồng Theatre | Nhà hát Tuồng Nguyễn Hiển Dĩnh", "musicAndPerformance",
  [V, "Performance", H], 20,
  "Outside number 155 Phan Châu Trinh, in the city centre."),
 ("30", "my-son-sanctuary", "My Son Sanctuary | Thánh địa Mỹ Sơn", "culturalHeritage",
  [RB, FA, H, W, IL], 60,
  "Among the red-brick towers of groups B, C and D, in the middle of the sanctuary."),
]

# My Son: the folder gave the UNESCO reference point, which is the visitor car park (OSM: parking, 15.774247,
# 108.109437). The script stands among groups B, C and D, ~1.9 km on; this is OSM's "Thánh địa Mỹ Sơn" node there.
COORD_OVERRIDE = {"my-son-sanctuary": (15.76552, 108.123453)}
TEXT_FIX = {}


def folder(num):
    m = [d for d in glob.glob(f"{DROP}/*") if os.path.isdir(d) and glob.glob(f"{d}/danang_{num}_*.txt")]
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
    num, slug, title, cat, tags, radius, caption = spec
    d = folder(num)
    lat, lon = COORD_OVERRIDE.get(slug, coords(d))
    script = [p for p in glob.glob(f"{d}/danang_{num}_*.txt") if not p.endswith("_TTS.txt")]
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
        f.write(f"{stem}\t{lat}\t{lon}\t{radius}\t{cat}\t{CITY}\n")
    return {
        "id": str(uuid.uuid5(NS, f"atlas-tour:{key}")),
        "createdAt": TODAY,
        "title": title,
        "shortDescription": short(ps[0]),
        "longDescription": ps[0] + "\n\n" + ps[2],
        "makerId": DAD_ID,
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
    assert len({s[1] for s in SPEC}) == len(SPEC) == 30
    assert len({s[0] for s in SPEC}) == 30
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
    if not any(m["id"] == DAD_ID for m in data["makers"]):
        prev = next(i for i, m in enumerate(data["makers"]) if m["id"] == PREV_ID)
        data["makers"].insert(prev + 1, {
            "id": DAD_ID, "displayName": "Atlas Studio DAD", "platform": "dozent", "handle": "atlas.dad",
            "avatarURL": None, "avatarEmoji": "🇻🇳",
            "bio": "Atlas Studio's Da Nang bureau: a steel dragon that breathes fire at weekends, a bridge the city "
                   "paid for and that swings open at night, a pair of fibreglass hands holding a path in the clouds, "
                   "the Cham towers of Mỹ Sơn, and the city's real business, coffee before dawn and noodles with "
                   "hardly any broth.",
            "websiteURL": None})
    data["tours"].extend(new)
    with open(CAT, "wb") as f:
        f.write(json.dumps(data, indent=2, ensure_ascii=False).encode() + b"\n")
    print(f"added {len(new)} tours; maker DAD {DAD_ID}")


if __name__ == "__main__":
    main()
