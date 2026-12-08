# Seville batch 1: Atlas Studio SVQ (44 singles), wired 2026-12-08

Source: a contributor drop (Dropbox) with 44 `output <Name> <lat>, <lon>` folders and scripts 01–45. **No 29**, and the
contributor confirmed that was intentional. Folder and file names carry `#U00XX` escapes for accented letters
(`Espa#U00f1a`). Those were decoded into a hard-linked copy before anything else, because Nominatim cannot match the
escaped names. Each folder holds `<NN>_<slug>_clean.txt` and `_tts-safe.txt`, one MP3 (95–156 s) and 2–7 photos at
1200×900 WebP. 198 photos were delivered and 198 shipped, with no byte-identical duplicates.

`scripts/` holds both texts as delivered. `coordinates.tsv` is slug · lat · lon · radius · category · city, as wired.
`coordinate-audit.txt` is `check-coordinates.py --drop` on the supplied points, run twice: first on the escaped names,
then on the decoded names, which hit the Nominatim rate limit partway through. Read the two runs together.
`tools/wire_seville.py` is the assembler, adapted from `drafts/osaka-batch1/tools/wire_osaka.py`. Run it once only.
Slugs carry the studio prefix: `audio/svq-<slug>.mp3`, `images/svq-<slug>_hero.webp`, `_2.webp` and so on.

- **New maker:** Atlas Studio SVQ 🇪🇸 (Seville), platform `dozent`, handle `atlas.svq`, uuid5 `atlas-maker:svq` =
  `c2acdce7-b9fc-551e-8e94-0bc08cfd4879`. The 86th studio, inserted after OSA.
- **Ids:** `atlas-tour:svq:svq-<slug>`, stops `atlas-stop:svq:svq-<slug>:1`.
- **gh-pages:** `d8b488d`, one commit, 242 files added (44 audio and 198 images), A only.
- **Triage:** the contributor took all 44 ("all yes"). Seville already had 5 creator pins; this is the first Atlas studio there.
- **Bilingual:** English | Spanish on the 22 of 44 where the names differ. Venues, brands, streets and names used as-is
  in English keep one name.
- **Coordinates: every supplied point was kept.** Three GROSS flags, all false:
  - Hotel Mercer: the script places it on Calle Castelar, and so does the supplied point. Nominatim matched a wrong address.
  - El Rinconcillo: Nominatim matched a different venue 3.2 km away. The supplied point is on Plaza de los Terceros,
    opposite Santa Catalina, as the script says.
  - Palacio de Lebrija: OSM's "Museo Palacio de Lebrija" node is 34 m from the supplied point.

  Santa Justa, Santa María la Blanca and the Maestranza were read by hand. BIAS: 20/29 north, median +6.6 m, p = 0.061,
  which is not significant.
- **Trigger radii:** 20 m small venues, 25–30 m buildings, 40 m large sites and streets, 60 m for María Luisa Park and the
  Alameda. Casa 1800 and Populart are 33 m apart, so both use 15 m. No overlaps.
- **Architect tags (Job 5), 7 new:** José Espiau y Muñoz (Alfonso XIII), Cruz y Ortiz (Santa Justa; the Mercer conversion),
  Jürgen Mayer H. (Setas), Aníbal González (Plaza de España), Leonardo de Figueroa (Venerables, San Luis, El Salvador,
  San Telmo), Guillermo Vázquez Consuegra (CaixaForum; the Atarazanas restoration), Juan de Herrera (Archivo de Indias).
  Existing: Santiago Calatrava (Alamillo).
  - Deliberately NOT tagged: César Pelli (the tower above CaixaForum, not the centre itself) and Aníbal González on the
    Triana Bridge (he built only its chapel).
  - Offered and declined as borderline: Diego Antonio Díaz, José Sáez y López, AF6, Forestier, Hernán Ruiz the Younger.
- **Place questions (for Edward)** are in `status/owner/place-seville.md`: Metropol Parasol (23 m), Seville Cathedral (9 m;
  the La Giralda pin at 51 m is a part-vs-whole question) and Eslava / Espacio Eslava (17 m).

## Tours

| Studio | Title | Category |
|---|---|---|
| SVQ | Hotel Alfonso XIII | architecture |
| SVQ | Corral del Rey | hiddenGems |
| SVQ | Hotel Mercer Sevilla | architecture |
| SVQ | Palacio de Villapanés | history |
| SVQ | Casa 1800 | hiddenGems |
| SVQ | Eslava | foodAndDrink |
| SVQ | La Brunilda | foodAndDrink |
| SVQ | Bodeguita Casablanca | foodAndDrink |
| SVQ | Las Golondrinas | foodAndDrink |
| SVQ | Abantal | foodAndDrink |
| SVQ | El Rinconcillo | foodAndDrink |
| SVQ | Casa Morales | foodAndDrink |
| SVQ | Bar Garlochí | foodAndDrink |
| SVQ | Bar Alfalfa | foodAndDrink |
| SVQ | Feria Market \| Mercado de Feria | foodAndDrink |
| SVQ | Triana Ceramics Centre \| Centro Cerámica Triana | culturalHeritage |
| SVQ | Populart | hiddenGems |
| SVQ | Triana Market \| Mercado de Triana | history |
| SVQ | Calle Sierpes | culturalHeritage |
| SVQ | Royal Alcázar of Seville \| Real Alcázar de Sevilla | history |
| SVQ | Metropol Parasol \| Setas de Sevilla | architecture |
| SVQ | Plaza de España | architecture |
| SVQ | Pilate's House \| Casa de Pilatos | history |
| SVQ | Palace of Las Dueñas \| Palacio de las Dueñas | history |
| SVQ | Lebrija Palace \| Palacio de Lebrija | history |
| SVQ | Hospital de los Venerables | architecture |
| SVQ | Hospital of the Holy Charity \| Hospital de la Santa Caridad | visualArt |
| SVQ | Andalusian Centre of Contemporary Art \| Centro Andaluz de Arte Contemporáneo | visualArt |
| SVQ | CaixaForum Sevilla | architecture |
| SVQ | Triana Bridge \| Puente de Isabel II | architecture |
| SVQ | Calle Betis | culturalHeritage |
| SVQ | María Luisa Park \| Parque de María Luisa | natureAndParks |
| SVQ | Alameda de Hércules | history |
| SVQ | Church of San Luis de los Franceses \| Iglesia de San Luis de los Franceses | sacredSites |
| SVQ | Plaza del Salvador | sacredSites |
| SVQ | Alamillo Bridge \| Puente del Alamillo | architecture |
| SVQ | Seville Cathedral and the Giralda \| Catedral de Sevilla y la Giralda | sacredSites |
| SVQ | General Archive of the Indies \| Archivo General de Indias | history |
| SVQ | Real Maestranza Bullring \| Plaza de Toros de la Real Maestranza | culturalHeritage |
| SVQ | San Telmo Palace \| Palacio de San Telmo | history |
| SVQ | Tower of Gold \| Torre del Oro | history |
| SVQ | Church of Santa María la Blanca \| Iglesia de Santa María la Blanca | sacredSites |
| SVQ | Santa Justa Station \| Estación de Santa Justa | architecture |
| SVQ | Royal Shipyards \| Reales Atarazanas | history |
