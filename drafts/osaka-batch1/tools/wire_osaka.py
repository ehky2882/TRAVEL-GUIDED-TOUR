#!/usr/bin/env python3
"""Build the Osaka batch from the Dropbox drop: 35 singles for a new studio, Atlas Studio OSA (Osaka).
Adapted from drafts/girona-batch1/tools/wire_girona.py. Folders are matched by script number (01-35, all present;
the folder for 08 carries coordinates only and is Kushikatsu Daruma, from its script). Writes renamed media into
<stage>/{audio,images}, a coordinates.tsv into the stage, and merges into Tours.json.

Usage: python3 -I wire_osaka.py <unzipped drop> <stage dir>   (run once: refuses colliding ids)"""
import json, os, re, shutil, subprocess, sys, uuid, glob, math

DROP = sys.argv[1] if len(sys.argv) > 1 else "drop/x"
STAGE = sys.argv[2] if len(sys.argv) > 2 else "stage"
CAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../TRAVEL GUIDED TOUR/Resources/Tours.json")
BASE = "https://ehky2882.github.io/TRAVEL-GUIDED-TOUR/"
TODAY = "2026-12-03"
NS = uuid.NAMESPACE_URL
DM = "Designed by a Master"
COUNTRY = "Japan"

PREV_ID = str(uuid.uuid5(NS, "atlas-maker:gro"))
OSA_ID = str(uuid.uuid5(NS, "atlas-maker:osa"))
CODE = "osa"

V, F, H, C, HG, IL, FV, AD = ("Venue", "Food", "History", "Contemporary", "Hidden Gem", "Iconic Landmark",
                              "Free to Visit", "After Dark")
NB, AR = "Notable Building", "Architecture"

# script no., slug, title, category, tags, radius, caption, city
SPEC = [
 ("01", "zentis-osaka", "Zentis Osaka", "architecture", [NB, AR, C, DM, "Kajima Design"], 20,
  "On Dojimahama, outside the dark brick hotel with a maple and a cherry tree by its door.", "Osaka"),
 ("02", "hotel-royal-classic-osaka", "Hotel Royal Classic Osaka | ホテルロイヤルクラシック大阪", "architecture",
  [NB, AR, H, C, DM, "Kengo Kuma", "Togo Murano"], 30,
  "Across Midosuji from the hotel, looking back at its row of curving temple-style gables.", "Osaka"),
 ("03", "hotel-noum-osaka", "Hotel Noum Osaka", "hiddenGems", ["Waterfront", AR, HG, FV], 20,
  "On the riverside path of the Okawa, in front of the plain, pale eight-storey hotel.", "Osaka"),
 ("04", "conrad-osaka", "Conrad Osaka | コンラッド大阪", "architecture", ["Tower", AR, "Art", "Viewpoint", C], 25,
  "In the ground-floor entrance of Nakanoshima Festival Tower West, by the drifting video artwork.", "Osaka"),
 ("05", "hajime", "HAJIME", "foodAndDrink", [V, F, HG], 20,
  "On Edobori, outside the discreet ground-floor entrance with the restaurant's name on it.", "Osaka"),
 ("06", "okonomiyaki-mizuno", "Okonomiyaki Mizuno | 美津の", "foodAndDrink", [V, F, H], 20,
  "In the covered arcade a few steps in from Dotonbori, wherever the queue starts.", "Osaka"),
 ("07", "dotonbori-imai-honten", "Dotonbori Imai Honten | 道頓堀 今井 本店", "foodAndDrink", [V, F, H, "Commerce"], 20,
  "On the south side of Dotonbori, outside the calm, low wooden shopfront.", "Osaka"),
 ("08", "kushikatsu-daruma-shinsekai", "Kushikatsu Daruma Shinsekai Sohonten | 串かつだるま 新世界総本店",
  "foodAndDrink", [V, F, H, AD], 20,
  "On a Shinsekai side street south of Tsutenkaku, outside the original Daruma counter.", "Osaka"),
 ("09", "kuromon-market", "Kuromon Market | 黒門市場", "foodAndDrink", ["Market", F, "Commerce", H, FV], 40,
  "In Nipponbashi, at the end of the long covered market arcade.", "Osaka"),
 ("10", "bar-nayuta", "Bar Nayuta", "foodAndDrink", [V, F, AD, HG], 20,
  "Near Triangle Park in Amerikamura, at the foot of the building with the geometric sign.", "Osaka"),
 ("11", "kitahama-retro", "Kitahama Retro | 北浜レトロ", "foodAndDrink", [NB, F, H, HG], 20,
  "In Kitahama by the Tosabori River, outside the tiny red-brick building.", "Osaka"),
 ("12", "lilo-coffee-roasters", "LiLo Coffee Roasters", "foodAndDrink", [V, F, HG], 20,
  "On a back street in Nishi-Shinsaibashi, outside the small shopfront of the roastery.", "Osaka"),
 ("13", "shin-umeda-shokudogai", "Shin-Umeda Shokudogai | 新梅田食堂街", "foodAndDrink", ["Market", F, H, AD], 30,
  "Under the railway viaduct between JR Osaka and Hankyu Umeda, at the alley entrance.", "Osaka"),
 ("14", "truck", "TRUCK", "hiddenGems", [V, "Commerce", HG], 30,
  "On a quiet street in Asahi ward, by the low brick workshop and shop among the trees.", "Osaka"),
 ("15", "graf-studio", "graf studio", "visualArt", [V, "Art", "Commerce", HG], 20,
  "On western Nakanoshima, outside the plain building with big ground-floor windows.", "Osaka"),
 ("16", "sennichimae-doguyasuji", "Sennichimae Doguyasuji | 千日前道具屋筋商店街", "hiddenGems",
  ["Market", "Commerce", F, FV], 30,
  "Under the arcade of Doguyasuji, the kitchenware street south of Namba's theatres.", "Osaka"),
 ("17", "daimaru-shinsaibashi", "Daimaru Shinsaibashi | 大丸心斎橋店", "architecture",
  [NB, AR, "Commerce", "Art Deco", DM, "William Merrell Vories"], 30,
  "On the Midosuji pavement, looking up at the ornate old front of the store.", "Osaka"),
 ("18", "nakanoshima-childrens-book-forest", "Nakanoshima Children's Book Forest | こども本の森 中之島",
  "architecture", ["Library", "Literature", AR, C, DM, "Tadao Ando", FV], 25,
  "At the eastern tip of Nakanoshima, by the big green apple outside the library.", "Osaka"),
 ("19", "nakanoshima-museum-of-art", "Nakanoshima Museum of Art, Osaka | 大阪中之島美術館", "visualArt",
  ["Museum", "Art", AR, C, DM, "Katsuhiko Endo"], 30,
  "On western Nakanoshima, in front of the great black box of the museum.", "Osaka"),
 ("20", "national-museum-of-art-osaka", "The National Museum of Art, Osaka | 国立国際美術館", "visualArt",
  ["Museum", "Art", AR, C, DM, "César Pelli"], 30,
  "On western Nakanoshima, by the tangle of steel tubes over the glass entrance.", "Osaka"),
 ("21", "osaka-city-central-public-hall", "Osaka City Central Public Hall | 大阪市中央公会堂", "architecture",
  ["Civic", AR, H, "Neoclassical", IL, DM, "Shinichiro Okada", "Kingo Tatsuno", "Yasushi Kataoka"], 30,
  "On Nakanoshima, facing the great arch of the red-brick hall.", "Osaka"),
 ("22", "vs-umekita", "VS.", "visualArt", [V, "Art", AR, C, DM, "Tadao Ando", "Nikken Sekkei"], 30,
  "In Umekita Park, Grand Green Osaka, by the low pavilion of VS.", "Osaka"),
 ("23", "sumiyoshi-taisha", "Sumiyoshi Taisha | 住吉大社", "sacredSites",
  ["Religious Building", "Faith", H, AR, IL, FV], 40,
  "At the foot of the Sorihashi, the steep red bridge over the shrine pond.", "Osaka"),
 ("24", "creative-center-osaka", "Creative Center Osaka | クリエイティブセンター大阪", "visualArt",
  ["Waterfront", "Art", "Maritime", "Engineering", HG], 40,
  "In Kitakagaya, outside the sheds of the old Namura shipyard by the Kizu River.", "Osaka"),
 ("25", "umeda-sky-building", "Umeda Sky Building | 梅田スカイビル", "architecture",
  ["Tower", AR, "Engineering", "Viewpoint", C, IL, DM, "Hiroshi Hara"], 40,
  "At the foot of the twin towers, looking up at the ring that joins them.", "Osaka"),
 ("26", "tower-of-the-sun", "Tower of the Sun | 太陽の塔", "visualArt",
  ["Monument", "Art", "Public Art", H, IL], 40,
  "In the Expo '70 Commemorative Park, facing the tower's golden face.", "Suita"),
 ("27", "maishima-incineration-plant", "Maishima Incineration Plant | 舞洲工場", "architecture",
  [NB, AR, "Engineering", DM, "Friedensreich Hundertwasser"], 40,
  "On Maishima island, facing the red-and-yellow plant with its golden domes.", "Osaka"),
 ("28", "osaka-gas-building", "Osaka Gas Building | ガスビル", "architecture",
  [NB, AR, H, "Modernist", DM, "Takeo Yasui"], 30,
  "On the Midosuji pavement, across the junction from the cream-tiled Gas Building.", "Osaka"),
 ("29", "ikoma-building", "Ikoma Building | 生駒ビルヂング", "architecture",
  [NB, AR, H, "Art Deco", DM, "Hyōzō Sō"], 20,
  "On the corner of Sakaisuji and Hiranomachi, below the brick clock tower.", "Osaka"),
 ("30", "namba-parks", "Namba Parks | なんばパークス", "architecture",
  ["Park", AR, "Commerce", "Green Escape", C, DM, "Jon Jerde", FV], 40,
  "On the lower walkway of Namba Parks, looking along the curving stone canyon.", "Osaka"),
 ("31", "nakazakicho", "Nakazakicho | 中崎町", "hiddenGems", ["District", H, "War", HG, FV], 60,
  "On Miyakojima-dori by Nakazakicho station, at the edge of the old nagaya lanes.", "Osaka"),
 ("32", "hozenji-yokocho", "Hozenji Yokocho | 法善寺横丁", "sacredSites",
  ["Religious Building", "Faith", H, AD, FV], 20,
  "In the stone lane south of Dotonbori, by the moss-covered statue of Fudo.", "Osaka"),
 ("33", "tsutenkaku", "Tsutenkaku | 通天閣", "history", ["Tower", H, "Viewpoint", IL, DM, "Tachū Naitō"], 30,
  "In Shinsekai, on the street just north of the tower.", "Osaka"),
 ("34", "chikatsu-asuka-museum", "Chikatsu Asuka Museum | 大阪府立近つ飛鳥博物館", "architecture",
  ["Museum", H, AR, C, DM, "Tadao Ando"], 40,
  "In the Fudoki no Oka burial-mound park, at the foot of the museum's great stair roof.", "Kanan"),
 ("35", "namba-yasaka-shrine", "Namba Yasaka Shrine | 難波八阪神社", "sacredSites",
  ["Religious Building", "Faith", IL, FV], 25,
  "Just inside the torii gate, facing the giant lion's head.", "Osaka"),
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
        "makerId": OSA_ID,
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
    assert len({s[1] for s in SPEC}) == len(SPEC) == 35
    assert len({s[0] for s in SPEC}) == 35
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
    if not any(m["id"] == OSA_ID for m in data["makers"]):
        prev = next(i for i, m in enumerate(data["makers"]) if m["id"] == PREV_ID)
        data["makers"].insert(prev + 1, {
            "id": OSA_ID, "displayName": "Atlas Studio OSA", "platform": "dozent", "handle": "atlas.osa",
            "avatarURL": None, "avatarEmoji": "🇯🇵",
            "bio": "Atlas Studio's Osaka bureau: a shrine whose god lives in a lion's head; a rubbish incinerator "
                   "dressed as a fairytale castle by Hundertwasser; Tadao Ando's concrete, from a children's library "
                   "he paid for himself to a museum you can climb; two towers joined by a ring in the sky; and the "
                   "city's kitchen, from a 1929 skewer counter to a griddle relit after the 1945 air raids.",
            "websiteURL": None})
    data["tours"].extend(new)
    with open(CAT, "wb") as f:
        f.write(json.dumps(data, indent=2, ensure_ascii=False).encode() + b"\n")
    print(f"added {len(new)} tours; maker OSA {OSA_ID}")


if __name__ == "__main__":
    main()
