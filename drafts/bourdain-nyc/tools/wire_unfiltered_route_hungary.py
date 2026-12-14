"""Assemble The Unfiltered Route batch 3 (7 Hungary singles: 5 Budapest, 2 Szeged) into Tours.json.

Adapted from wire_unfiltered_route_bronx.py. Usage:
    python3 wire_unfiltered_route_hungary.py <dir of the contributor's drop folders> <staging dir for gh-pages files>
The folder's own coordinate (the contributor's Google Maps pin) is used, except for the Gellert Baths and
the Belvarosi Mozi, where the pin sat ~50 m from the entrance the script stands the listener at; those use
the researched entrance points (contributor's call, 2026-12-14). Audio normalised as batch 2.
Run once: it refuses to add a tour twice.
"""

import json, uuid, re, os, sys, glob, shutil, subprocess

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
P = f'{ROOT}/TRAVEL GUIDED TOUR/Resources/Tours.json'
B = 'https://ehky2882.github.io/TRAVEL-GUIDED-TOUR/'
U = lambda s: str(uuid.uuid5(uuid.NAMESPACE_URL, s))
MK = 'the-unfiltered-route'
MAKER_ID = U(f'atlas-maker:{MK}')
GE_ID = U('atlas-maker:grands-ensembles')
CREATED = '2026-12-14'
RADIUS = 50
SRC, OUT = sys.argv[1], sys.argv[2]

# folder prefix -> (slug, script stem, title, caption, tags, city, category, coordinate override)
DM = 'Designed by a Master'
TOURS = [
 ("Gellért Hill", "unfiltered-route-gellert-hill", "bourdain_budapest_01_gellert_hill", "Gellért Hill | Gellért-hegy",
  "The terrace below the Liberty Statue, at the top of Gellért Hill, looking out over the Danube.",
  ["Viewpoint", "Monument", "War", "History", "Free to Visit", "Iconic Landmark"], 'Budapest', 'history', None),
 ("New York Café", "unfiltered-route-new-york-cafe", "bourdain_budapest_02_new_york_cafe", "New York Café | New York Kávéház",
  "Outside the New York Palace, Erzsébet körút 9-11, on the Grand Boulevard.",
  ["Venue", "Food", "History", "Literature", "Iconic Landmark", DM, "Alajos Hauszmann"], 'Budapest', 'foodAndDrink', None),
 ("Pléh Csárda", "unfiltered-route-pleh-csarda", "bourdain_budapest_03_pleh_csarda", "Pléh Csárda",
  "Kolozsvár utca 48, in Rákosfalva, by the blue-and-white counter.",
  ["Venue", "Food", "Hidden Gem"], 'Budapest', 'foodAndDrink', None),
 ("Belvárosi Disznótoros", "unfiltered-route-belvarosi-disznotoros", "bourdain_budapest_04_belvarosi_disznotoros", "Belvárosi Disznótoros",
  "Károlyi utca 17, in the Inner City, at the butcher's counter.",
  ["Venue", "Food", "Commerce"], 'Budapest', 'foodAndDrink', None),
 ("Gellért Thermal Bath", "unfiltered-route-gellert-baths", "bourdain_budapest_05_gellert_baths", "Gellért Baths | Gellért gyógyfürdő",
  "The baths entrance, Kelenhegyi út 4, round the corner from the Buda end of Liberty Bridge.",
  ["Notable Building", "Architecture", "History", "Iconic Landmark", DM, "Ármin Hegedűs", "Artúr Sebestyén", "Izidor Sterk"],
  'Budapest', 'culturalHeritage', (47.483816, 19.050953)),
 ("Öreg Kőrössy", "unfiltered-route-oreg-korossy", "bourdain_szeged_01_oreg_korossy", "Öreg Kőrössy Fish Restaurant | Öreg Kőrössy Halászcsárda",
  "Outside the restaurant on the bank of the Tisza, by the flood plaque.",
  ["Venue", "Food", "Waterfront", "History"], 'Szeged', 'foodAndDrink', None),
 ("Belvárosi Mozi", "unfiltered-route-belvarosi-mozi", "bourdain_szeged_02_belvarosi_mozi", "Belvárosi Mozi",
  "Vaszy Viktor tér 3, under the Belvárosi Mozi sign, beside the National Theatre.",
  ["Venue", "Performance", "Art Deco", "History", DM, "Endre Sebestyén"], 'Szeged', 'musicAndPerformance', (46.253043, 20.151112)),
]



def paragraphs(f):
    ps = [p.strip() for p in re.split(r'\n\s*\n', open(f, encoding='utf-8').read().strip()) if p.strip()]
    return [p for p in ps if p != '[beat]']


def cut(t, n=145):
    t = t.replace('\n', ' ')
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(',;:—-') + '…'


def duration(mp3):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3],
                         capture_output=True, text=True, check=True).stdout
    return round(float(out))


def loudnorm(src, dst):
    f = 'loudnorm=I=-23:TP=-1.5:LRA=11'
    err = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', src, '-af', f + ':print_format=json',
                          '-f', 'null', '-'], capture_output=True, text=True, check=True).stderr
    m = json.loads(err[err.rindex('{'):err.rindex('}') + 1])
    f += (f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', src, '-af', f,
                    '-ar', '44100', '-ac', '1', '-b:a', '128k', dst], check=True)


d = json.load(open(P))
assert any(m['id'] == MAKER_ID for m in d['makers'])
os.makedirs(f'{OUT}/audio', exist_ok=True)
os.makedirs(f'{OUT}/images', exist_ok=True)
folders = glob.glob(f'{SRC}/output *')
new = []
for prefix, slug, stem, title, cap, tags, city, cat, fix in TOURS:
    src = [f for f in folders if os.path.basename(f).startswith(f'output {prefix} ')]
    assert len(src) == 1, (prefix, src)
    src = src[0]
    la, lo = (float(x) for x in re.search(r'(-?\d+\.\d+),\s*(-?\d+\.\d+)$', src).groups())
    if fix: la, lo = fix
    ps = paragraphs(f'{src}/{stem}.txt')
    txt = '\n\n'.join(ps)
    mp3s = glob.glob(f'{src}/*.mp3')
    assert len(mp3s) == 1, mp3s
    loudnorm(mp3s[0], f'{OUT}/audio/{slug}.mp3')
    du = duration(f'{OUT}/audio/{slug}.mp3')
    webps = glob.glob(f'{src}/*.webp')
    hero = [f for f in webps if f.endswith('_hero.webp')]
    rest = sorted((f for f in webps if not f.endswith('_hero.webp')), key=lambda f: int(f.rsplit('_', 1)[1][:-5]))
    assert len(hero) == 1 and len(hero) + len(rest) == len(webps)
    names = [f'{slug}_hero.webp'] + [f'{slug}_{i + 2}.webp' for i in range(len(rest))]
    for a, b in zip(hero + rest, names):
        shutil.copyfile(a, f'{OUT}/images/{b}')
    heroURL = B + 'images/' + names[0]
    stop = dict(id=U(f'atlas-stop:{MK}:{slug}:1'), order=0, title=title, caption=cap,
                latitude=la, longitude=lo, audioURL=B + f'audio/{slug}.mp3',
                audioDurationSeconds=du, triggerMode='geofenced', triggerRadiusMeters=RADIUS,
                imageURL=heroURL, transcriptText=txt)
    new.append(dict(id=U(f'atlas-tour:{MK}:{slug}'), createdAt=CREATED, title=title,
                    shortDescription=cut(txt), longDescription='\n\n'.join([ps[0], ps[2]]), makerId=MAKER_ID,
                    heroImageURL=heroURL, additionalImageURLs=[B + 'images/' + x for x in names[1:]],
                    kind='single', stops=[stop], introAudioURL=None, totalDurationSeconds=du,
                    walkingDistanceMeters=None, centroidLatitude=la, centroidLongitude=lo,
                    city=city, country='Hungary', relatedTourIds=[], primaryCategory=cat,
                    tags=tags, priceUSD=0))

last = max(i for i, t in enumerate(d['tours']) if t['makerId'] == MAKER_ID)
assert not {t['id'] for t in d['tours']} & {t['id'] for t in new}
d['tours'][last + 1:last + 1] = new
open(P, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
print(len(new), 'tours added after index', last)
for t in new:
    print(f"{t['title'][:24]:24} {t['stops'][0]['audioDurationSeconds']:4}s imgs={1 + len(t['additionalImageURLs'])} "
          f"{t['stops'][0]['latitude']:.6f},{t['stops'][0]['longitude']:.6f}")
