# HANDOFF 2026-12-10: Luxembourg batch (Atlas Studio LUX 🇱🇺 launches, 33 singles)

**What shipped:** 33 single-stop audio tours from a contributor drop under a new studio, **Atlas Studio LUX**
(Luxembourg), the 87th. There are no walks. It is the first Atlas studio in Luxembourg; 4 creator pins were already there.
- **Maker:** platform `dozent`, handle `atlas.lux`, uuid5 `atlas-maker:lux` = `bf9dc75f-b8e5-5f3c-9645-3bb8c3330045`.
- **Catalogue (re-derived against `origin/main` 66d5d4f):** tours 2867 → 2900, makers 941 → 942, stops 3355 → 3388,
  cities 1257 → 1258 (Esch-sur-Alzette and Moutfort added; the pin spelled "Luxembourg" folded into "Luxembourg City").
  Countries (107) and places (620) did not move.

**Source:** a Dropbox drop of 33 folders, scripts 01–33. It was triaged first, and the contributor then said "go": French as
the second language, all four overlapping tours kept, photos fine. Full record: `drafts/luxembourg-batch1/README.md`.
gh-pages `fdd4e2f`: 174 files, A only.

**Coordinates:** every supplied point was kept. The one GROSS flag (Ernster) was a geocoder error. All 33 points were
reverse-geocoded onto the streets their scripts name.
**Architect tags (Job 5), 10:** Bolles+Wilson, Valentiny hvp, Tatiana Fabeck, Christian Bauer & Associés, Pierre & Paul
Funck, Paul Séjourné, Albert Rodange, Georges Reuter, Ronan & Erwan Bouroullec, Hubert Laloir.
**Place questions:** three, for Edward, in `status/owner/place-luxembourg.md`: Philharmonie, Pont Adolphe, and Mudam +
Mudam Café.

**Checks:** `validate-tours-mirror` 0 errors, no warnings on the new tours (the Corniche gained Monument and the funicular
Civic to clear two). Filenames align (174). `spine-lookup` asked 33, 0 failed. `check-place-candidates` and
`join-places --max-move 100` raise only the three above for Luxembourg.
