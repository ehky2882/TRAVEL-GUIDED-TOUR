"""Assemble The Unfiltered Route batch 1 (6 New York singles) into Tours.json, under a new maker.

Adapted from drafts/grands-ensembles-batch1/tools/wire_grands_ensembles.py. Usage:
    python3 wire_unfiltered_route.py <dir of the contributor's drop folders> <staging dir for gh-pages files>
Each drop folder is named "output <Place> <lat>, <lon>" and holds the MP3, the clean script
<script-stem>.txt, the _TTS.txt read to the voice, and "<Place>_hero.webp", "_2.webp" ...
The folder's own coordinate is used (it is the contributor's pin; 13-26 m from the OSM/fan-map points).
El Castillo's MP3 arrived under ElevenLabs' default filename and is published under the tour slug.
Run once: it refuses to add the maker twice.
"""
import json, uuid, re, os, sys, glob, shutil, subprocess

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
P = f'{ROOT}/TRAVEL GUIDED TOUR/Resources/Tours.json'
B = 'https://ehky2882.github.io/TRAVEL-GUIDED-TOUR/'
U = lambda s: str(uuid.uuid5(uuid.NAMESPACE_URL, s))
MK = 'the-unfiltered-route'
MAKER_ID = U(f'atlas-maker:{MK}')
GE_ID = U('atlas-maker:grands-ensembles')
CREATED = '2026-12-04'
RADIUS = 50
SRC, OUT = sys.argv[1], sys.argv[2]

# folder prefix -> (slug, script stem, title, caption, tags)
TOURS = [
 ("Veselka", "unfiltered-route-veselka", "bourdain_nyc_01_veselka", "Veselka | Веселка",
  "The corner of Second Avenue and East Ninth Street; the best view is from the opposite pavement.",
  ["Venue", "Food", "Immigration", "History", "After Dark"]),
 ("Ray's Candy Store", "unfiltered-route-rays-candy-store", "bourdain_nyc_02_rays_candy_store", "Ray's Candy Store",
  "Avenue A between Seventh Street and St Marks Place, with Tompkins Square Park behind you.",
  ["Venue", "Food", "Immigration", "History", "Hidden Gem"]),
 ("John's of 12th Street", "unfiltered-route-johns-of-12th-street", "bourdain_nyc_03_johns_of_12th_street", "John's of 12th Street",
  "The south side of East 12th Street, a few doors in from Second Avenue, under the red neon sign.",
  ["Venue", "Food", "History", "Immigration"]),
 ("Emilio's Ballato", "unfiltered-route-emilios-ballato", "bourdain_nyc_04_emilios_ballato", "Emilio's Ballato",
  "East Houston Street, between Mott Street and Mulberry Street.",
  ["Venue", "Food", "Performance", "History"]),
 ("Masa", "unfiltered-route-masa", "bourdain_nyc_05_masa", "Masa",
  "Columbus Circle, facing the twin glass towers on its west side; the restaurant is on the fourth floor.",
  ["Venue", "Food", "Contemporary"]),
 ("El Castillo De Jagua", "unfiltered-route-el-castillo-de-jagua", "bourdain_nyc_06_el_castillo_de_jagua", "El Castillo de Jagua",
  "The corner where Rivington Street meets Ludlow Street, on the Lower East Side.",
  ["Venue", "Food", "Immigration", "Performance", "Art"]),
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


d = json.load(open(P))
assert any(m['id'] == GE_ID for m in d['makers'])
assert not any(m['id'] == MAKER_ID for m in d['makers'])
os.makedirs(f'{OUT}/audio', exist_ok=True)
os.makedirs(f'{OUT}/images', exist_ok=True)
folders = glob.glob(f'{SRC}/output *')
new = []
for prefix, slug, stem, title, cap, tags in TOURS:
    src = [f for f in folders if os.path.basename(f).startswith(f'output {prefix} ')]
    assert len(src) == 1, (prefix, src)
    src = src[0]
    la, lo = (float(x) for x in re.search(r'(-?\d+\.\d+),\s*(-?\d+\.\d+)$', src).groups())
    ps = paragraphs(f'{src}/{stem}.txt')
    txt = '\n\n'.join(ps)
    mp3s = glob.glob(f'{src}/*.mp3')
    assert len(mp3s) == 1, mp3s
    du = duration(mp3s[0])
    shutil.copyfile(mp3s[0], f'{OUT}/audio/{slug}.mp3')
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
                    city='New York', country='United States', relatedTourIds=[], primaryCategory='foodAndDrink',
                    tags=tags, priceUSD=0))

maker = dict(id=MAKER_ID, displayName='The Unfiltered Route', platform='dozent', handle='theunfilteredroute',
             avatarURL=None, avatarEmoji='🍜',
             bio='Original audio guides to the counters, diners and dining rooms Anthony Bourdain made famous, '
                 'and the stories behind them.',
             websiteURL=None)
at = next(i for i, m in enumerate(d['makers']) if m['id'] == GE_ID)
d['makers'].insert(at + 1, maker)
assert not {t['id'] for t in d['tours']} & {t['id'] for t in new}
d['tours'].extend(new)
open(P, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
print(len(new), 'tours added; maker', MAKER_ID)
for t in new:
    print(f"{t['title'][:24]:24} {t['stops'][0]['audioDurationSeconds']:4}s imgs={1 + len(t['additionalImageURLs'])} "
          f"{t['stops'][0]['latitude']:.6f},{t['stops'][0]['longitude']:.6f}")
