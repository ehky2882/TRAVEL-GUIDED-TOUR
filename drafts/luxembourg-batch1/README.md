# Luxembourg batch 1: Atlas Studio LUX (33 singles), wired 2026-12-10

Source: a contributor drop (Dropbox) with 33 `output <Name> <lat>, <lon>` folders and scripts 01–33, none missing.
Folder and file names carry `#U00XX` escapes for accented letters. They were decoded into a hard-linked copy first.
Each folder holds `<NN>_<slug>_clean.txt` and `_tts-safe.txt`, one MP3 (90–126 s) and 2–7 photos at 1200×900 WebP.
141 photos were delivered and 141 shipped, with no byte-identical duplicates. The contributor confirmed the photos
are fine to use.

`scripts/` holds both texts as delivered. `coordinates.tsv` is slug · lat · lon · radius · category · city, as wired.
`coordinate-audit.txt` is `check-coordinates.py --drop` on the supplied points (escaped names).
`tools/wire_luxembourg.py` is the assembler, adapted from `drafts/seville-batch1/tools/wire_seville.py`. Run it once only.
Slugs carry the studio prefix: `audio/lux-<slug>.mp3`, `images/lux-<slug>_hero.webp`, `_2.webp` and so on.

- **New maker:** Atlas Studio LUX 🇱🇺 (Luxembourg), platform `dozent`, handle `atlas.lux`, uuid5 `atlas-maker:lux` =
  `bf9dc75f-b8e5-5f3c-9645-3bb8c3330045`. The 87th studio, inserted after SVQ.
- **Ids:** `atlas-tour:lux:lux-<slug>`, stops `atlas-stop:lux:lux-<slug>:1`.
- **gh-pages:** `fdd4e2f`, one commit, 174 files added (33 audio and 141 images), A only.
- **Triage:** the contributor took all 33 ("go"). Luxembourg already had 4 creator pins. This is the first Atlas studio there.
- **Cities:** "Luxembourg City" for 31 (Hamm and Rollingergrund are inside the city); Esch-sur-Alzette for the two Belval
  tours; Moutfort for Ma Langue Sourit. The one creator pin spelled "Luxembourg" (Philharmonie) and its place
  were changed to "Luxembourg City" so the city counts once.
- **Bilingual:** English | French, on the contributor's choice, on the 12 of 33 where the names differ. Venues, brands
  and names used as-is in English keep one name.
- **Coordinates: every supplied point was kept.** One GROSS flag, false: Ernster's geocode matched the chain's
  Bertrange branch, 4.9 km away. The supplied point is on Rue du Fossé, as the script says. Every point was also
  reverse-geocoded, and each lands on the street its script names. BIAS: 15/26 north, median +3.2 m, p = 0.56,
  not significant.
- **Trigger radii:** 10–20 m small venues, 25–30 m buildings, 40 m large sites, 60 m for the American Cemetery.
  **Two overlaps, kept on the contributor's word:** Mudam / Mudam Café (4 m; the café is inside the museum, 40 m and
  10 m) and Hôtel Simoncini / Golden Bean (14 m apart, both 10 m).
- **Architect tags (Job 5), 10 new:** Bolles+Wilson (National Library), Valentiny hvp (Learning Centre), Tatiana Fabeck
  (Luca), Christian Bauer & Associés (Nationalmusée), Pierre & Paul Funck (Cercle Cité), Paul Séjourné and Albert
  Rodange (Pont Adolphe), Georges Reuter (Mudam, with Pei), Ronan & Erwan Bouroullec (Mudam Café), Hubert Laloir
  (Neumünster). Existing: I. M. Pei (Mudam, Mudam Café), Christian de Portzamparc (Philharmonie), Dominique Perrault
  (Court of Justice).
  - Deliberately NOT tagged: Michel Desvigne (he laid out the Dräi Eechelen park, not the museum), and the original
    Court Palais architects (Jamagne, Vander Elst, Conzemius), which Perrault rebuilt.
- **Dated lines, shipped as written:** Ma Langue Sourit's two Michelin stars, Oberweis "has just turned sixty", and
  the Philharmonie's renovation "due in 2027".
- **Place questions (for Edward)** are in `status/owner/place-luxembourg.md`.

## Tours

| Studio | Title | Category | City |
|---|---|---|---|
| LUX | Hotel Le Place d'Armes | architecture | Luxembourg City |
| LUX | Hôtel Simoncini | visualArt | Luxembourg City |
| LUX | Sofitel Luxembourg Le Grand Ducal | hiddenGems | Luxembourg City |
| LUX | Les Jardins d'Anaïs | hiddenGems | Luxembourg City |
| LUX | Aké by Kamakura | foodAndDrink | Luxembourg City |
| LUX | Um Plateau | foodAndDrink | Luxembourg City |
| LUX | Mudam Café | foodAndDrink | Luxembourg City |
| LUX | Ma Langue Sourit | foodAndDrink | Moutfort |
| LUX | Café des Artistes | foodAndDrink | Luxembourg City |
| LUX | Scott's | foodAndDrink | Luxembourg City |
| LUX | De Gudde Wëllen | musicAndPerformance | Luxembourg City |
| LUX | Golden Bean | foodAndDrink | Luxembourg City |
| LUX | Chocolate House | foodAndDrink | Luxembourg City |
| LUX | Oberweis | foodAndDrink | Luxembourg City |
| LUX | Ernster | literature | Luxembourg City |
| LUX | Villeroy & Boch Factory Outlet \| Villeroy & Boch Magasin d'Usine | culturalHeritage | Luxembourg City |
| LUX | Mudam – Grand Duke Jean Museum of Modern Art \| Musée d'Art Moderne Grand-Duc Jean | architecture | Luxembourg City |
| LUX | Philharmonie Luxembourg | architecture | Luxembourg City |
| LUX | National Library of Luxembourg \| Bibliothèque nationale du Luxembourg | architecture | Luxembourg City |
| LUX | Neumünster Abbey \| Abbaye de Neumünster | culturalHeritage | Luxembourg City |
| LUX | National Museum of History and Art \| Musée national d'histoire et d'art | history | Luxembourg City |
| LUX | Bock Casemates \| Casemates du Bock | history | Luxembourg City |
| LUX | Luxembourg Center for Architecture (Luca) | architecture | Luxembourg City |
| LUX | Rotondes | culturalHeritage | Luxembourg City |
| LUX | Luxembourg Learning Centre | architecture | Esch-sur-Alzette |
| LUX | The Corniche \| Chemin de la Corniche | history | Luxembourg City |
| LUX | Pfaffenthal Panoramic Lift \| Ascenseur panoramique du Pfaffenthal | architecture | Luxembourg City |
| LUX | Adolphe Bridge \| Pont Adolphe | architecture | Luxembourg City |
| LUX | Pfaffenthal-Kirchberg Funicular \| Funiculaire Pfaffenthal-Kirchberg | architecture | Luxembourg City |
| LUX | Cercle Cité | history | Luxembourg City |
| LUX | Blast Furnace A \| Haut fourneau A | culturalHeritage | Esch-sur-Alzette |
| LUX | Luxembourg American Cemetery and Memorial | history | Luxembourg City |
| LUX | Court of Justice of the European Union \| Cour de justice de l'Union européenne | architecture | Luxembourg City |
