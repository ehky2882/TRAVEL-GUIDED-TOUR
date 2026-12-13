# HANDOFF 2026-12-13: Da Nang batch (Atlas Studio DAD 🇻🇳 launches, 30 singles)

**What shipped:** 30 single-stop audio tours from a contributor drop under a new studio, **Atlas Studio DAD**
(Da Nang), the 88th. There are no walks. It is the first Atlas studio in Da Nang; one creator pin was already there.
- **Maker:** platform `dozent`, handle `atlas.dad`, uuid5 `atlas-maker:dad` = `54fcd9d7-3d5b-5234-a185-8dd35b0354db`.
- **Catalogue (re-derived against `origin/main` 4bbfa1e):** tours 2900 → 2930, makers 942 → 943, stops 3388 → 3418.
  Cities (1258), countries (107) and places (620) did not move.

**Source:** a Dropbox drop of 30 folders, scripts 01–30. Triaged first; the contributor then said "go, all Da Nang, both
names fine, no Vallet tag". Full record: `drafts/danang-batch1/README.md`. gh-pages `e40ce25`: 150 files, A only.

**Coordinates:** 29 supplied points kept; Mỹ Sơn moved off the visitor car park onto the temple groups (~1.9 km).
The upstream northward offset is still present (median +14.4 m, p = 0.004).
**Architect tags (Job 5), 6:** Bill Bensley, Vo Trong Nghia Architects, 85 Architecture, TA Landscape Architecture,
Ammann & Whitney, Delaval & Auclair. Not tagged: Louis Vallet (contributor's call). Louis Berger Group added afterwards in a follow-up PR, on the contributor's word.
**Place questions:** none.

**Checks:** `validate-tours-mirror` 0 errors, no warnings on the new tours (Hyatt +Architecture, SKY36 +Food, My Khe
+History to clear three). Filenames align (150). `spine-lookup` asked 30, 0 failed. `check-place-candidates` and
`join-places --max-move 100` raise nothing for Da Nang.
