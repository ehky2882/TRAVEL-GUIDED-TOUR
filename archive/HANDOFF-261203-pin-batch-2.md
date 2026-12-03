# Handoff 2026-12-03: 37-pin triage batch (@scalienn, @innainlux, @blessedarch)

The contributor (arthur.yung) pasted 41 Instagram links (40 unique: `DaQwh-osBit` was pasted twice) and asked for triage first. Their rules: skip any post already pinned from the same creator. They approved the triage with these answers: Pont Adolphe only (no Walnut Lane Bridge pin), no architect tag on Higashi Hongan-ji (sources disagree between Shin Takamatsu and "Takashima Shin"), add the missing architect tags, and map pins for ChunYangTai and the Jingyang Camphor Court.

## Pinned (37)

- **34 from @scalienn** (new creator): architecture films across Japan, China, Hong Kong and the US north-east. Ando (Chichu, Hyogo Prefectural Museum of Art, Awaji Yumebutai, Honpuku-ji), Kahn (Yale University Art Gallery, Yale Center for British Art, Exeter Library), the New York set (33 Thomas, Citigroup, Breuer, Seagram, Hunters Point, Higgins Hall), Hotel Marcel, the Beinecke, MIT Chapel, Grace Farms, the Great Wall at Jinshanling, Guangdong Museum, Jingdezhen Imperial Kiln Museum, and others.
- **2 from @innainlux** (new creator): Gëlle Fra and Pont Adolphe, Luxembourg City.
- **1 from @blessedarch**: the Nordic Pavilion, Venice.
- **9 new architect tags** (Job 5): Louis Kahn, Terunobu Fujimori, Hiroshi Sugimoto, Takeshi Hosaka, Zhu Pei, Yung Ho Chang, Vector Architects, Hugh Stubbins, John Carl Warnecke. Yung Ho Chang and Vector Architects are not used yet; they are for the two held pins.
- 20 pins stack at 0 m on another creator's entry (see the owner item).

### Where the coordinates came from

- Stacked pins reuse the existing entry's exact coordinate.
- **Hoto Fudo Higashi Koiji:** OSM way 183547079 on Route 139. It is the only branch near Kawaguchiko without a branch name in OSM; the other three are named. GSI resolved the address 2458 Funatsu only to the district.
- **Enoura Observatory:** GSI parcel hit for 江之浦362.
- **Ginzan Onsen:** the onsen street, between Fujiya and Shirogane-yu. The cover frame shows a ryokan interior, probably Fujiya, about 60 m away.
- **Jingdezhen Imperial Kiln Museum:** OSM named node. Jinshanling: OSM attraction node.
- **The rest:** Photon or Nominatim named OSM features. Nominatim and Wikidata returned 429/629 from this cloud session after a few calls; Photon worked throughout.
- **Uncaptioned posts identified from cover frames:** Yale University Art Gallery (Kahn's triangle stair), Exeter Library, Yale Center for British Art, MIT Chapel, Higgins Hall (Pratt), Grace Farms.

## Not pinned (3)

- **Same-creator duplicate:** Wells Cathedral scissor arches (@englishpilgrim, `DgaW9WmscSg`). That creator already has a Wells Cathedral pin (`Df-DvXaxSUp`).
- **Held for a map pin from the contributor:** ChunYangTai (`DgdCjeCRE5P`) and Jingyang Camphor Court (`DcRYwsIsGce`). Search details are in `status/owner/place-batch-261203.md`.

## Process notes

- Two tags were not in the vocabulary. `Cultural Heritage` is a category, not a tag, so it was replaced by History. Five pins lacking a Place type tag got Notable Building or Monument.
- **Heroes:** 37 went up in one gh-pages commit (`6880fd0`) by the plumbing method. The diff was 37 A and nothing else.
- **Spine lookup:** ran; 37 asked, 0 failed.
- **Validator:** 0 errors. Warnings fell 825 → 820; none are on the new pins.

## For Edward

There are 20 place questions in `status/owner/place-batch-261203.md`: 9 joins to existing places and 11 possible new places.
