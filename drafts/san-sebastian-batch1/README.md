# San Sebastián batch 1: audio-tour scripts (44 singles), written 2026-12-13

Scripts only: no audio, no images, nothing wired into `Tours.json`. Written from the city guide drafted in the same
session (an Architecture Hunter-style list: Stay · Dine · Drink · Shop · Visit · Observe), one single-stop tour per
venue, in the Atlas British voice (`atlas-audio-tour` skill).

## Files

- `scripts/NN_<slug>_clean.txt` and `.md`: the clean script, with a `[beat]` authoring marker.
- `scripts/NN_<slug>_tts-safe.txt` and `.md`: for ElevenLabs. Phonetic respelling of every Basque and Spanish name,
  including titles (lowercase syllables, no caps, no hyphens). `[beat]` is replaced by a paragraph break. No
  markup, and every number is in words.
- `SAN-SEBASTIAN-clean.md` and `SAN-SEBASTIAN-tts-safe.md`: all 44 in one document, for reading.
- `coordinates.tsv`: number · slug · title · lat · lon · guide tab. WGS-84, from OpenStreetMap (Nominatim).
- `tools/make_tts.py`: builds every TTS-safe and `.md` file from the `_clean.txt` files and holds the single
  respelling table. **Edit the clean text, then re-run it.** It exits 1 if any accented letter, `tx`/`tz`/`ñ`,
  all-caps word, digit or `[beat]` survives into a TTS file.

## Length

254–347 words per script, roughly 1:45–2:30 at a natural pace.

## Sourcing

The rule for this batch was that primary sources are read before writing: the venue's own site, the city tourist
board (sansebastianturismoa.eus), the Basque Government (euskadi.eus) and donostia.eus. Where an official site
could not be reached from the session (a 403, 503, DNS failure or redirect), the script rests on the tourist
board plus reputable listings, and says no more than those support. Claims the sources did not support were taken out
after drafting, not hedged.

**Thin, worth a look before recording:**
- 05 Bar Nestor: no official site is readable. The founding date conflicts between sources, so the script gives none.
- 06 La Cuchara de San Telmo: the official site returned 503. The founding date conflicts (1999 vs 2010), so none is
  given.
- 13 Sakona: the official domain did not resolve. Facts come from Sprudge and Devour.
- 15 Antonio Bar: no history from any source. The script is deliberately short on claims.
- 23 Kaxilda: the official domain did not resolve. Facts come from city book-fair records.
- 36 Koldo Mitxelena: a renovation was planned to reopen in spring 2026. Its current status is not confirmed, so the
  script tells listeners to check what's open.
- 22 La Bretxa: the fish-market building is under renovation (donostia.eus).

**Conflicts resolved by saying less:** Casa Otaegui's founders (two versions agree only that the couple were an
Otaegui and a Malcorra), Txepetxa's founding year (1972 or 1973; the script gives neither), the closing year of the
Gran Kursaal (the Kursaal's own page is internally inconsistent; the script says "a couple of years"), and Miramar
(designed 1888; the facade carries 1892).

**Already in the catalogue as creator pins:** La Viña and Ganbara (San Sebastián). If these become Atlas tours,
they are place candidates (`docs/places.md`).

## Tours

| # | Title | Tab | Lat, Lon | Primary sources read |
|---|---|---|---|---|
| 01 | Hotel María Cristina | Stay | 43.32177, -1.98015 | turismo.euskadi.eus (María Cristina listing); sansebastianturismoa.eus/en/gastronomy/michelin-stars; Marriott overview (via search; direct fetch 403) |
| 02 | Hotel de Londres y de Inglaterra | Stay | 43.31815, -1.98498 | hlondres.com/el-hotel (timeline) and hlondres.com |
| 03 | Akelarre | Stay | 43.30778, -2.04315 | akelarre.net, /restaurante, /pedro-subijana |
| 04 | Arzak | Dine | 43.32148, -1.94924 | arzak.es/en/home; turismo.euskadi.eus Arzak listing; sansebastianturismoa.eus Michelin page (arzak.es history pages broken) |
| 05 | Bar Nestor | Dine | 43.32388, -1.9837 | theinfatuation.com review; traveller.com.au; salir.com hours (official barnestor.com now redirects elsewhere) |
| 06 | La Cuchara de San Telmo | Dine | 43.3245, -1.9853 | afar.com, novacircle, scattidigusto.it (official site returned 503) |
| 07 | Casa Urola | Dine | 43.32334, -1.98441 | casaurolajatetxea.es and /carta |
| 08 | Ganbara | Dine | 43.3234, -1.98553 | ganbarajatetxea.com/history; sansebastianturismoa.eus Ganbara listing; theinfatuation.com |
| 09 | Borda Berri | Dine | 43.32348, -1.98382 | culinarybackstreets.com (2026 feature); lonelyplanet; culture trip |
| 10 | Txepetxa | Dine | 43.32377, -1.98398 | bartxepetxa.es and /nuestra-historia; theinfatuation.com; devourtours.com |
| 11 | Mugaritz | Dine | 43.27236, -1.91723 | mugaritz.com, /about, /andoni-luis-aduriz; sansebastianturismoa.eus Michelin page |
| 12 | Elkano | Dine | 43.303, -2.20499 | restauranteelkano.com and /mari-jose-y-el-legado-de-pedro; sansebastianturismoa.eus Michelin page |
| 13 | Sakona Coffee Roasters | Drink | 43.32337, -1.97876 | sprudge.com; devourtours.com; afar.com (official domain did not resolve from here) |
| 14 | La Viña | Drink | 43.32439, -1.98474 | lavinarestaurante.com (home page: since 1959, Santiago Rivera bio, 1990 cheesecake) |
| 15 | Antonio Bar | Drink | 43.31973, -1.9806 | sansebastianturismoa.eus listing; guide-du-paysbasque.com; OAD via enprimeurclub/joinpearl (thin: no official history) |
| 16 | Bodega Donostiarra | Drink | 43.3232, -1.97746 | guiarepsol.com Gros guide and ficha; jancisrobinson.com; bartxepetxa.es (grandfather link) |
| 17 | Petritegi Sagardotegia | Drink | 43.29027, -1.9411 | petritegi.com/es/petritegi, /historia, /sidreria; sansebastianturismoa.eus cider page |
| 18 | Casa Ponsol | Shop | 43.32288, -1.98398 | casaponsol.com/es/content/4-nuestra-historia; sansebastianturismoa.eus Ponsol listing + historic-shops route |
| 19 | Aitor Lasa Gaztategia | Shop | 43.3237, -1.9824 | aitorlasa.com/presentacion; sansebastianturismoa.eus Aitor Lasa listing |
| 20 | Loreak Mendian | Shop | 43.32058, -1.98348 | loreakmendian.com/es/nosotros_loreak_mendian and /es/tiendas |
| 21 | Casa Otaegui | Shop | 43.32318, -1.98417 | pasteleriaotaegui.com and /nosotros; premium.sansebastianturismoa.eus; sansebastianturismoa.eus pantxineta blog + historic-shops route |
| 22 | La Bretxa | Shop | 43.32347, -1.98274 | donostia.eus Bretxa press releases; directoalpaladar.com; descubredonostia.com |
| 23 | Kaxilda | Shop | 43.31457, -1.98287 | donostiakultura.eus book-fair records; planomato.com; euskadi.eus press archive (official domain did not resolve) |
| 24 | Kursaal | Visit | 43.3244, -1.9776 | kursaal.eus/en .../the-building/, /project/, /history/ |
| 25 | San Telmo Museoa | Visit | 43.32504, -1.985 | sansebastianturismoa.eus San Telmo listing; turismo.euskadi.eus; Biblioteca Histórica (ejercito.defensa.gob.es) (santelmomuseoa.eus blocked) |
| 26 | Tabakalera | Visit | 43.31663, -1.97588 | turismo.euskadi.eus Tabakalera; donostia.eus 2001 press archive; spain.info (tabakalera.eus 403) |
| 27 | Chillida Leku | Visit | 43.27886, -1.99872 | museochillidaleku.com/en/visit-us/caserio-zabalaga and /el-jardin; biography page |
| 28 | Basque Culinary Center | Visit | 43.28811, -1.98695 | bculinary.com/es/home; vaumm.com/project/basque-culinary-center |
| 29 | Real Club Náutico de San Sebastián | Visit | 43.3214, -1.98653 | rcnss.com/club/edificio and /club/historia |
| 30 | Peine del Viento | Visit | 43.32169, -2.00555 | sansebastianturismoa.eus Art & Nature route; museochillidaleku.com biography |
| 31 | Construcción vacía | Visit | 43.32448, -1.99357 | sansebastianturismoa.eus Art & Nature route and Mount Urgull page; museooteiza.org |
| 32 | Palacio de Miramar | Visit | 43.31455, -1.99772 | sansebastianturismoa.eus Miramar listing + history PDF; spain.info; turismo.euskadi.eus |
| 33 | Catedral del Buen Pastor | Visit | 43.31669, -1.98154 | sansebastianturismoa.eus Art & Nature route |
| 34 | Basílica de Santa María del Coro | Visit | 43.32397, -1.98672 | sansebastianturismoa.eus Maritime City route; tourism.euskadi.eus; guiarepsol.com |
| 35 | Teatro Victoria Eugenia | Visit | 43.32258, -1.98095 | tourism.euskadi.eus Victoria Eugenia; donostia.eus heritage catalogue (GR A-28); victoriaeugenia.eus (address) |
| 36 | Koldo Mitxelena Kulturunea | Visit | 43.31607, -1.98136 | donostia.eus press archive (2008, 2017); donostia.eus heritage catalogue (GR C-257) |
| 37 | Monte Igueldo Funicular | Observe | 43.31919, -2.0064 | sansebastianturismoa.eus/en/to-do/hills/mount-igeldo |
| 38 | Monte Urgull | Observe | 43.32485, -1.98942 | sansebastianturismoa.eus/en/to-do/hills/mount-urgull |
| 39 | Paseo Nuevo | Observe | 43.32644, -1.98662 | sansebastianturismoa.eus Mount Urgull page, Maritime City route, Zurriola page |
| 40 | Zurriola Beach | Observe | 43.32675, -1.97289 | sansebastianturismoa.eus/en/to-do/let-s-go-to-the-beach/zurriola-beach |
| 41 | Puente de María Cristina | Observe | 43.31737, -1.97834 | sansebastianturismoa.eus/en/to-do/the-river-urumea |
| 42 | Cristina Enea | Observe | 43.314, -1.9756 | sansebastianturismoa.eus/en/parks-and-gardens; cristinaenea.eus |
| 43 | Faro de la Plata | Observe | 43.33464, -1.9339 | puertos.es (Pasaia port authority) Faro de la Plata PDF; turismovasco.com; sansebastianturismoa.eus Mount Ulía page |
| 44 | Albaola | Observe | 43.3292, -1.92594 | albaola.org/en and /en/the-san-juan; euskadi.eus 2025 launch notice; ondavasca.com launch report |
