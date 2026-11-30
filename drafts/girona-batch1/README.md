# Girona batch 1: Atlas Studio GRO (34 singles), wired 2026-11-30

Source: contributor drop (Dropbox). 34 `output <Name> <lat>, <lon>` folders (scripts 01–35; **there is no 13**, treated
as cut on the contributor's "go with your defaults"). Two folders carried coordinates only — identified from their scripts
as La Fábrica (10) and Cal Ros (08). Each holds `<NN>_<slug>_clean.txt` + `_tts-safe.txt`, one MP3 (84–113 s) and 2–6
photos at 1200×900 WebP (140 delivered, 140 shipped). Mercat del Lleó's MP3 arrived in a second drop (85 s); nothing else
changed between the two downloads.

`scripts/` holds both texts as delivered. `coordinates.tsv` is slug · lat · lon · radius · category · city, as wired.
`coordinate-audit.txt` is `check-coordinates.py --drop` on the SUPPLIED points (folder names decoded from the zip's
`#Uxxxx` escapes first — with them left in, 13 venues could not be geocoded). `tools/wire_girona.py` is the assembler
(`python3 -I wire_girona.py <unzipped drop> <stage dir>`), adapted from `drafts/sardinia-batch1/tools/wire_sardinia.py`.
Run it once only. Slugs carry the studio prefix: `audio/gro-<slug>.mp3`, `images/gro-<slug>_hero.webp`, `_2.webp`, …

- **New maker:** Atlas Studio GRO 🇪🇸 (Girona), platform `dozent`, handle `atlas.gro`, uuid5 `atlas-maker:gro` =
  `8cf74322-9e04-5dab-a675-9420255e2d51`. The 84th studio, inserted after AOI.
- **Ids:** `atlas-tour:gro:gro-<slug>`, stops `atlas-stop:gro:gro-<slug>:1`.
- **gh-pages:** `0f3193a`, one commit, 174 files added (34 audio + 140 images), A only.
- Triaged first; all 34 taken. The first Atlas content in Girona — no existing tour or pin within the city.
- **Bilingual:** English | Catalan on the 19 where the names differ; venues keep their own name.
- **Coordinates — every supplied point kept.** Two GROSS flags, both false: Divinum (OSM's name match is a stale node
  314 m off; the supplied point is 13 m from Carrer de l'Albereda 7) and Parc de la Devesa (231 m from the 40 ha park's
  centroid, on its edge road — kept there by default). La Fábrica and Cal Ros checked by street address (20 m, 11 m).
  BIAS: 8/12 north, median +4.2 m, sample too small to call.
- **Trigger radii:** 20 m for old-town venues, 25–30 m for monuments and squares, 40 m Can Roca and the Auditori, 60 m
  the park. Unavoidable overlaps between next-door venues: Le Bistrot / Velodrom 18 m, Rocambolesc / Eiffel Bridge 36 m,
  Federal / Jewish History 34 m, Cal Ros / Espresso Mafia 39 m, Sant Pere / Bòlit 40 m.
- **Architect tags (Job 5):** Rafael Masó (Farinera Teixidor; Casa Masó, which follows his 1919 changes), Guillem Bofill
  (led the cathedral's nave builders, 1416), Fuses-Viader (Àligues restoration; the 1980s river-house colours), Martí
  Sureda (Plaça de la Independència), Bruna Vila (Velodrom restoration). Existing: Gustave Eiffel (the red bridge).
  Interior designers named in scripts (Carulla, Tarruella, López Vilalta, Trenchs) deliberately NOT tagged — default.
- **Place questions:** none. `check-place-candidates.py` lists Velodrom / Le Bistrot only as a TIGHT pair (18.5 m) —
  two businesses in neighbouring buildings; co-location is not identity.

## Tours

| Studio | Title | Category |
|---|---|---|
| GRO | Casa Cacao | foodAndDrink |
| GRO | Nord 1901 | hiddenGems |
| GRO | Legends of Girona Museum Hotel \| Hotel Museu Llegendes de Girona | culturalHeritage |
| GRO | Pensió Bellmirall | hiddenGems |
| GRO | El Celler de Can Roca | foodAndDrink |
| GRO | Restaurant Normal | foodAndDrink |
| GRO | Divinum | foodAndDrink |
| GRO | Cal Ros | foodAndDrink |
| GRO | Rocambolesc | foodAndDrink |
| GRO | La Fábrica | foodAndDrink |
| GRO | Espresso Mafia | foodAndDrink |
| GRO | Federal Café | foodAndDrink |
| GRO | Cafè Le Bistrot | foodAndDrink |
| GRO | Llibreria 22 | literature |
| GRO | Lion Market \| Mercat del Lleó | foodAndDrink |
| GRO | Velodrom | foodAndDrink |
| GRO | Arab Baths \| Banys Àrabs | history |
| GRO | Girona Cathedral \| Catedral de Girona | sacredSites |
| GRO | Sant Pere de Galligants \| Església de Sant Pere de Galligants | sacredSites |
| GRO | Museum of Jewish History \| Museu d'Història dels Jueus | history |
| GRO | Bòlit Sant Nicolau | visualArt |
| GRO | Cinema Museum \| Museu del Cinema | visualArt |
| GRO | Girona Art Museum \| Museu d'Art de Girona | visualArt |
| GRO | Sant Agustí Bridge \| Pont de Sant Agustí | architecture |
| GRO | Eiffel Bridge \| Pont de les Peixateries Velles | architecture |
| GRO | Masó House \| Casa Masó | architecture |
| GRO | Teixidor Flour Mill \| Farinera Teixidor | architecture |
| GRO | The Eagles Building \| Edifici de les Àligues | history |
| GRO | Sant Domènec Square \| Plaça de Sant Domènec | culturalHeritage |
| GRO | Gironella Tower \| Torre Gironella | history |
| GRO | Basilica of Sant Feliu \| Basílica de Sant Feliu | sacredSites |
| GRO | Independence Square \| Plaça de la Independència | culturalHeritage |
| GRO | Devesa Park \| Parc de la Devesa | natureAndParks |
| GRO | Girona Auditorium \| Auditori de Girona | musicAndPerformance |
