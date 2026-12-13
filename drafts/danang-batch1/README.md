# Da Nang batch 1: Atlas Studio DAD (30 singles), wired 2026-12-13

Source: a contributor drop (Dropbox) with 30 `output <Name> <lat>, <lon>` folders, scripts `danang_01`–`danang_30`, none
missing. Folder and file names carry `#U00XX` escapes for accented letters; the assembler matches folders by script
number, so they were not decoded. One folder (`danang_16`, Non Nước stone village) carried coordinates but no name.
Each folder holds `danang_NN_<slug>.txt` (the script), `_TTS.txt` (phonetic respelling for the voice), one MP3
(78–164 s, 53 min in all) and 2–6 photos at 1200×900 WebP. 120 photos were delivered and 120 shipped, no byte-identical
duplicates.

`scripts/` holds both texts as delivered. `coordinates.tsv` is slug · lat · lon · radius · category · city, as wired.
`coordinate-audit.txt` is `check-coordinates.py --drop` on the supplied points (escaped names, so most read
UNVERIFIABLE; see below for the hand check). `tools/wire_danang.py` is the assembler, adapted from
`drafts/luxembourg-batch1/tools/wire_luxembourg.py`. Run it once only. These scripts have **no title line**, so it keeps
every paragraph (Luxembourg's dropped the first).
Slugs carry the studio prefix: `audio/dad-<slug>.mp3`, `images/dad-<slug>_hero.webp`, `_2.webp` and so on.

- **New maker:** Atlas Studio DAD 🇻🇳 (Da Nang, from the airport code), platform `dozent`, handle `atlas.dad`, uuid5
  `atlas-maker:dad` = `54fcd9d7-3d5b-5234-a185-8dd35b0354db`. The 88th studio, inserted after LUX.
- **Ids:** `atlas-tour:dad:dad-<slug>`, stops `atlas-stop:dad:dad-<slug>:1`.
- **gh-pages:** `e40ce25`, one commit, 150 files added (30 audio and 120 images), A only.
- **Triage:** all 30 proposed, the contributor said "go". Da Nang had one creator pin (Lê Đức Hạ terracotta workshop);
  this is the first Atlas studio there.
- **City:** "Da Nang" for all 30, on the contributor's word, including the Golden Bridge (Bà Nà Hills, ~25 km), Mỹ Sơn
  (former Quảng Nam, merged into Da Nang in 2025) and the Hải Vân Gate (OSM puts it just over the line in Huế).
- **Bilingual:** English | Vietnamese on the 17 of 30 where the names differ. Restaurants, cafés, hotels and brands
  keep one name. Folder #26 said "Dinh Dong Museum"; the script says Đồng Đình, so it is titled Dong Dinh (contributor OK).
- **Coordinates:** every point was reverse-geocoded; 24 landed on their venue or next to it. **One moved:** Mỹ Sơn's
  folder gave the UNESCO reference point, which is the visitor car park (OSM `parking`); the script stands among groups
  B, C and D, so it now sits on OSM's *Thánh địa Mỹ Sơn* node there (15.76552, 108.123453), ~1.9 km on. Kept after a
  check: The Local Beans (15 m from the Phan Châu Trinh / Lê Đình Dương corner; the script's 186–190 Phan Châu Trinh),
  XLIII (~50 m from Ngô Thì Sĩ, listed at no. 422), Madame Lân (on the street behind its riverfront entrance), Han River
  Bridge (on the bridge; the script starts at the western ramp — the stop sits on its subject). The checker's one GROSS
  (The Local Beans) matched a different branch on Nguyễn Chí Thanh. **BIAS: 20/25 north, median +14.4 m, p = 0.004 —
  the upstream northward offset is still present**; inside the 15–60 m radii, so not acted on.
- **Trigger radii:** 15–20 m small venues, 25–30 m buildings, 40 m large sites, 60 m for My Khe Beach and Mỹ Sơn.
  No overlaps.
- **Architect tags (Job 5), 7 new:** Bill Bensley (InterContinental), Vo Trong Nghia Architects (Naman Retreat),
  85 Architecture (XLIII), TA Landscape Architecture (Golden Bridge), Ammann & Whitney (Dragon Bridge), Delaval & Auclair
  (Museum of Cham Sculpture). Deliberately NOT tagged: Father Louis Vallet, who sketched the cathedral (contributor:
  "no Vallet tag"). **Added 2026-12-13 in a follow-up PR:** Louis Berger Group (Dragon Bridge, credited alongside
  Ammann & Whitney), on the contributor's word.
- **Dated lines, shipped as written:** Michelin listings (Bếp Hên, Bé Mặn), Cộng's Paris opening "in 2025", the Điện Hải
  restoration "only just completed".
- **Place questions:** none. `check-place-candidates` and `join-places --max-move 100` raise nothing in Da Nang.

## Tours

| # | Title | Category |
|---|---|---|
| 01 | InterContinental Danang Sun Peninsula Resort | architecture |
| 02 | Naman Retreat | architecture |
| 03 | TIA Wellness Resort | architecture |
| 04 | Hyatt Regency Danang | architecture |
| 05 | Bếp Hên | foodAndDrink |
| 06 | Bánh Xèo Bà Dưỡng | foodAndDrink |
| 07 | Mì Quảng Bà Mua | foodAndDrink |
| 08 | Hải Sản Bé Mặn | foodAndDrink |
| 09 | Madame Lân | foodAndDrink |
| 10 | XLIII Specialty Coffee | foodAndDrink |
| 11 | The Local Beans | foodAndDrink |
| 12 | Cộng Cà Phê, Bạch Đằng | foodAndDrink |
| 13 | SKY36 | foodAndDrink |
| 14 | Han Market \| Chợ Hàn | culturalHeritage |
| 15 | Con Market \| Chợ Cồn | foodAndDrink |
| 16 | Non Nuoc Stone Carving Village \| Làng đá mỹ nghệ Non Nước | culturalHeritage |
| 17 | Bac My An Market \| Chợ Bắc Mỹ An | foodAndDrink |
| 18 | Museum of Cham Sculpture \| Bảo tàng Điêu khắc Chăm Đà Nẵng | visualArt |
| 19 | Da Nang Cathedral \| Nhà thờ Chính tòa Đà Nẵng | sacredSites |
| 20 | Dien Hai Citadel \| Thành Điện Hải | history |
| 21 | Marble Mountains \| Ngũ Hành Sơn | natureAndParks |
| 22 | Golden Bridge \| Cầu Vàng | architecture |
| 23 | Dragon Bridge \| Cầu Rồng | architecture |
| 24 | Han River Bridge \| Cầu Sông Hàn | architecture |
| 25 | Linh Ung Pagoda \| Chùa Linh Ứng | sacredSites |
| 26 | Dong Dinh Museum \| Bảo tàng Đồng Đình | hiddenGems |
| 27 | Hai Van Gate \| Hải Vân Quan | history |
| 28 | My Khe Beach \| Bãi biển Mỹ Khê | natureAndParks |
| 29 | Nguyen Hien Dinh Tuồng Theatre \| Nhà hát Tuồng Nguyễn Hiển Dĩnh | musicAndPerformance |
| 30 | My Son Sanctuary \| Thánh địa Mỹ Sơn | culturalHeritage |
