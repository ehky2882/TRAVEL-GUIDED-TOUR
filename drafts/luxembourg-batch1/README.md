# Luxembourg batch 1 — Architecture Hunter–style city guide (33 singles, scripts only)

Drafted 2026-12-03 from a local-architect curated list (Stay · Dine · Drink · Shop · Visit · Observe, the Architecture Hunter guide tags).
Voice: `atlas-audio-tour` skill (British conversational). Each script ~260–370 words, 1:45–2:30 at 150 wpm, one `[beat]`.
**No audio, no images, not wired into `Tours.json`.** Primary sources for every venue were fetched and read before writing; each tour's `.md` lists them.

## Files

`scripts/NN_slug_clean.txt` (keeps `[beat]` as an authoring marker) · `scripts/NN_slug_tts-safe.txt` (phonetic respellings, lowercase, no hyphens, no brackets, `[beat]` removed, all numbers spelled out) · `scripts/NN_slug.md` (metadata, sources, respelling table, both scripts).
`coordinates.tsv` = Google Maps name + WGS-84, each checked against the venue's own OpenStreetMap record. `tools/scripts_part*.txt` is the source of truth, and `python3 -I tools/build.py` regenerates everything and runs the format checks.

## Tours

| # | Tag | Google Maps name | Coordinates |
|---|---|---|---|
| 01 | Stay | Le Place d'Armes | 49.611694, 6.128799 |
| 02 | Stay | Hôtel Simoncini | 49.610116, 6.129805 |
| 03 | Stay | Sofitel Luxembourg Le Grand Ducal | 49.605743, 6.137723 |
| 04 | Stay | Les Jardins d'Anaïs | 49.614962, 6.142733 |
| 05 | Dine | Aké by Kamakura | 49.608917, 6.136073 |
| 06 | Dine | Um Plateau | 49.612518, 6.140074 |
| 07 | Dine | Mudam Café | 49.617080, 6.139766 |
| 08 | Dine | Ma Langue Sourit | 49.597736, 6.249619 |
| 09 | Drink | Café des Artistes | 49.608536, 6.134812 |
| 10 | Drink | Scott's | 49.608639, 6.136108 |
| 11 | Drink | De Gudde Wëllen | 49.609283, 6.133474 |
| 12 | Drink | Golden Bean | 49.610190, 6.129723 |
| 13 | Shop | Chocolate House | 49.610718, 6.132495 |
| 14 | Shop | Oberweis | 49.612075, 6.131276 |
| 15 | Shop | Ernster | 49.610248, 6.132350 |
| 16 | Shop | Villeroy & Boch (Magasin d'Usine) | 49.627510, 6.107603 |
| 17 | Visit | MUDAM | 49.616861, 6.140283 |
| 18 | Visit | Philharmonie Luxembourg | 49.618423, 6.142449 |
| 19 | Visit | Bibliothèque Nationale | 49.629757, 6.165239 |
| 20 | Visit | Centre culturel de rencontre Abbaye de Neumünster | 49.610340, 6.136526 |
| 21 | Visit | Musée national d'histoire et d'art Luxembourg | 49.611704, 6.133702 |
| 22 | Visit | Casemates du Bock | 49.611663, 6.136689 |
| 23 | Visit | Luca - Luxembourg Center for Architecture | 49.613356, 6.144859 |
| 24 | Visit | Rotondes | 49.601404, 6.136469 |
| 25 | Visit | Luxembourg Learning Centre | 49.502251, 5.947448 |
| 26 | Observe | Chemin de la Corniche | 49.610768, 6.134735 |
| 27 | Observe | Panorama-Aufzug Pfaffenthal | 49.615592, 6.130647 |
| 28 | Observe | Pont Adolphe | 49.608462, 6.126924 |
| 29 | Observe | Pfaffenthal-Kirchberg | 49.618951, 6.132927 |
| 30 | Observe | Cercle Cité | 49.61139, 6.12972 |
| 31 | Observe | Haut fourneau A | 49.501219, 5.948205 |
| 32 | Observe | Luxembourg American Cemetery and Memorial | 49.611716, 6.185879 |
| 33 | Observe | Court of Justice of the European Union | 49.620896, 6.141170 |

## Changed from the original list (found while reading primary sources)

- **Les Jardins d'Anaïs**: the restaurant has **closed**. The house says it now welcomes guests *exclusivement à l'hôtel*, so it moved from Dine to Stay.
- **Kamakura** (4 Rue Münster) has reopened as **Aké by Kamakura**, an izakaya run by Hajime Miyamae and his son Taku (Paperjam). The script uses the new name.
- **Ma Langue Sourit**: the restaurant's own site gives its address as 1 rue de Remich, **Moutfort**, where Michelin and OSM say Oetrange. The coordinate is the same either way.
- **Cercle Cité**: OSM has no venue node for it. The coordinate (49.61139, 6.12972) is the Wikipedia article's, and has not been checked against a building footprint.

## Held — not written (no primary source could be read)

| Venue | Why |
|---|---|
| Hôtel Meliá Luxembourg | melia.com returned 403, and the Visit Luxembourg listing returned 404/500. The architect credit (Jim Clemes) comes from a secondary source only |
| Konrad Café & Bar | konradcafe.lu does not resolve, konrad.lu redirects to Facebook, and only directory listings could be read |
| Café littéraire Le Bovary | lebovary.lu returned 503, the city tourist page returned 404, and Spotted by Locals returned 403 |

## Perishable facts to re-check before recording

- Opening hours quoted: Ma Langue Sourit Tue–Sat · Mudam Café closed Mondays · Pfaffenthal lift 05:45–01:00.
- The Philharmonie extension is due in 2027.
- The American Cemetery's Patton-grave lawn is under maintenance from 17 Aug 2026 to Jan 2027 (ABMC). The script does not mention this.
- Kamakura's old sign may since have been changed to Aké.
- Funicular passenger count: 10 million by 10.04.2024.
