# HANDOFF 2026-11-30: Girona batch (Atlas Studio GRO 🇪🇸 launches, 34 singles)

**What shipped:** 34 single-stop audio tours from a contributor drop under a new studio, **Atlas Studio GRO** (Girona),
the 84th. No walks. The first Atlas content in Girona.
- **Maker:** platform `dozent`, handle `atlas.gro`, uuid5 `atlas-maker:gro` = `8cf74322-9e04-5dab-a675-9420255e2d51`.
- **Catalogue:** tours 2744 → 2778, makers 910 → 911, stops 3232 → 3266, cities 1241 → 1242. Countries (107) and places
  (620) did not move.

**Source:** Dropbox drop, 34 folders, scripts 01–35 with no 13 (treated as cut). Triaged first, all 34 taken. Mercat del
Lleó's audio arrived in a second download. Full record: `drafts/girona-batch1/README.md`. gh-pages `0f3193a`: 174 A only.

**Decisions (contributor, "go with your defaults"):** studio GRO; #13 cut; Devesa point kept on the park edge; architects
only, no interior-designer tags; "Fuses-Viader" as the practice tag; "Eiffel Bridge" as the English name.
**Coordinates:** all supplied points kept; Divinum and Devesa GROSS flags checked by hand and false.
**Architect tags (Job 5):** Rafael Masó, Guillem Bofill, Fuses-Viader, Martí Sureda, Bruna Vila.
**Place questions:** none.

**Checks:** `validate-tours-mirror` 0 errors, no warnings on the new tours · filenames align (174) · `spine-lookup`
34 asked, 0 failed · `join-places --max-move 100` and `check-place-candidates` raise nothing new for Girona.
