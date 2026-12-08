# HANDOFF 2026-12-08: Seville batch (Atlas Studio SVQ 🇪🇸 launches, 44 singles)

**What shipped:** 44 single-stop audio tours from a contributor drop under a new studio, **Atlas Studio SVQ** (Seville),
the 86th. There are no walks. It is the first Atlas studio in Seville; 5 creator pins were already there.
- **Maker:** platform `dozent`, handle `atlas.svq`, uuid5 `atlas-maker:svq` = `c2acdce7-b9fc-551e-8e94-0bc08cfd4879`.
- **Catalogue (re-derived against `origin/main` e0c9262):** tours 2819 → 2863, makers 940 → 941, stops 3307 → 3351.
  Cities (1257), countries (107) and places (620) did not move.

**Source:** a Dropbox drop with 44 folders and scripts 01–45. #29 is absent, and the contributor said that was
intentional. The folder names had `#U00XX` escapes and were decoded first. It was triaged first, then all 44 were taken
on the contributor's "all yes". Full record: `drafts/seville-batch1/README.md`. gh-pages `d8b488d`: 242 A only.

**Coordinates:** every supplied point was kept. The three GROSS flags (Mercer, El Rinconcillo, Lebrija) were each checked
and are geocoder errors.
**Architect tags (Job 5), 7:** José Espiau y Muñoz, Cruz y Ortiz, Jürgen Mayer H., Aníbal González, Leonardo de Figueroa,
Guillermo Vázquez Consuegra, Juan de Herrera.
**Place questions:** three, for Edward, in `status/owner/place-seville.md`: Metropol Parasol, Seville Cathedral (with the
Giralda), and Eslava.

**Checks:** `validate-tours-mirror` 0 errors, no warnings on the new tours (Calle Betis gained a History theme tag to
clear one). Filenames align (242). `spine-lookup` asked 44, 0 failed. `check-place-candidates` and
`join-places --max-move 100` raise only the three above for Seville.
