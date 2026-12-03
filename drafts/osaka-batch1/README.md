# Osaka batch 1: Atlas Studio OSA (35 singles), wired 2026-12-03

Source: contributor drop (Dropbox). 35 `output <Name> <lat>, <lon>` folders, scripts 01–35, none missing. One folder
carried coordinates only and is **Kushikatsu Daruma Shinsekai Sohonten** (08), from its script; the official address
(恵美須東2-3-9, GSI) is 22 m from the supplied point. Each folder holds `<NN>_<slug>_clean.txt` + `_tts-safe.txt`, one MP3
(102–146 s) and 1–6 photos at 1200×900 WebP (132 delivered, 132 shipped; no byte-identical duplicates; every hero checked
by eye against its subject).

`scripts/` holds both texts as delivered. `coordinates.tsv` is slug · lat · lon · radius · category · city, as wired.
`coordinate-audit.txt` is `check-coordinates.py --drop` on the SUPPLIED points. `tools/wire_osaka.py` is the assembler
(`python3 -I wire_osaka.py <unzipped drop> <stage dir>`), adapted from `drafts/girona-batch1/tools/wire_girona.py`.
Run it once only. Slugs carry the studio prefix: `audio/osa-<slug>.mp3`, `images/osa-<slug>_hero.webp`, `_2.webp`, …

- **New maker:** Atlas Studio OSA 🇯🇵 (Osaka), platform `dozent`, handle `atlas.osa`, uuid5 `atlas-maker:osa` =
  `acccc87a-bf7d-585d-b183-750cce1730b9`. The 85th studio, inserted after GRO.
- **Ids:** `atlas-tour:osa:osa-<slug>`, stops `atlas-stop:osa:osa-<slug>:1`.
- **gh-pages:** `f6af7fb`, one commit, 167 files added (35 audio + 132 images), A only.
- Triaged first; all 35 taken on the contributor's "go". Osaka already had 24 creator pins; this is the first Atlas studio.
- **Cities:** Osaka for 33; **Suita** for the Tower of the Sun (already a catalogue city); **Kanan** for the Chikatsu
  Asuka Museum (new city).
- **Bilingual:** English | 日本語 on 27 of 35, following TYO/KYO/FUK. One name kept for HAJIME, Bar Nayuta (no Japanese
  form found), LiLo Coffee Roasters, TRUCK, graf studio, VS., Zentis Osaka and Hotel Noum Osaka (both hotels write their
  names in Latin letters in Japanese listings).
- **Coordinates — every supplied point kept.** One GROSS flag, false: TRUCK (Nominatim matched a different "truck" 8.8 km
  away; the shop's published address, 旭区新森6-8-48, geocodes by GSI to 24 m from the supplied point). The eleven
  UNVERIFIABLE checked by hand; Osaka Gas Building checked by GSI address (30 m). BIAS: 14/28 north, median +0.5 m,
  no directional bias.
- **Trigger radii:** 20 m small venues, 25–30 m buildings and squares, 40 m large sites (Sumiyoshi, Umeda Sky, Tower of the
  Sun, Maishima, Creative Center, Namba Parks, Kuromon, Chikatsu Asuka), 60 m Nakazakicho (a district). No overlaps.
- **Architect tags (Job 5), 11 new:** William Merrell Vories (Daimaru), Togo Murano (the Shin-Kabukiza front on Hotel Royal
  Classic), Hiroshi Hara (Umeda Sky), Friedensreich Hundertwasser (Maishima), Takeo Yasui (Gas Building), Hyōzō Sō (Ikoma
  Building; Japanese order "So Hyozo" in the script), Katsuhiko Endo (Nakanoshima Museum of Art), Shinichiro Okada (Central
  Public Hall), Tachū Naitō (Tsutenkaku), Nikken Sekkei (VS.), Kajima Design (Zentis exterior). Existing: Tadao Ando,
  Kengo Kuma, César Pelli, Jon Jerde, Kingo Tatsuno, Yasushi Kataoka. Deliberately NOT tagged: Kenzō Tange (his Expo roof
  is gone), Taro Okamoto (artist), Tara Bernerd (interiors), Shoichi Sano and Mitsubishi Jisho Sekkei (secondary).
- **Place questions (for Edward):** Tower of the Sun — new OSA tour and the @avant_arte pin, 21 m apart
  (`status/owner/place-tower-of-the-sun.md`). `check-place-candidates.py` also lists Hozenji Yokocho / Yakiniku Kitan as a
  TIGHT pair (17 m): a restaurant beside the lane; co-location is not identity, not raised. `join-places --max-move 100`
  raises nothing for Osaka.
- **Thin galleries:** Nakazakicho ships with its hero only; Kuromon, Maishima, Central Public Hall and Shin-Umeda with 2.

## Tours

| Studio | Title | Category |
|---|---|---|
| OSA | Zentis Osaka | architecture |
| OSA | Hotel Royal Classic Osaka \| ホテルロイヤルクラシック大阪 | architecture |
| OSA | Hotel Noum Osaka | hiddenGems |
| OSA | Conrad Osaka \| コンラッド大阪 | architecture |
| OSA | HAJIME | foodAndDrink |
| OSA | Okonomiyaki Mizuno \| 美津の | foodAndDrink |
| OSA | Dotonbori Imai Honten \| 道頓堀 今井 本店 | foodAndDrink |
| OSA | Kushikatsu Daruma Shinsekai Sohonten \| 串かつだるま 新世界総本店 | foodAndDrink |
| OSA | Kuromon Market \| 黒門市場 | foodAndDrink |
| OSA | Bar Nayuta | foodAndDrink |
| OSA | Kitahama Retro \| 北浜レトロ | foodAndDrink |
| OSA | LiLo Coffee Roasters | foodAndDrink |
| OSA | Shin-Umeda Shokudogai \| 新梅田食堂街 | foodAndDrink |
| OSA | TRUCK | hiddenGems |
| OSA | graf studio | visualArt |
| OSA | Sennichimae Doguyasuji \| 千日前道具屋筋商店街 | hiddenGems |
| OSA | Daimaru Shinsaibashi \| 大丸心斎橋店 | architecture |
| OSA | Nakanoshima Children's Book Forest \| こども本の森 中之島 | architecture |
| OSA | Nakanoshima Museum of Art, Osaka \| 大阪中之島美術館 | visualArt |
| OSA | The National Museum of Art, Osaka \| 国立国際美術館 | visualArt |
| OSA | Osaka City Central Public Hall \| 大阪市中央公会堂 | architecture |
| OSA | VS. | visualArt |
| OSA | Sumiyoshi Taisha \| 住吉大社 | sacredSites |
| OSA | Creative Center Osaka \| クリエイティブセンター大阪 | visualArt |
| OSA | Umeda Sky Building \| 梅田スカイビル | architecture |
| OSA | Tower of the Sun \| 太陽の塔 | visualArt |
| OSA | Maishima Incineration Plant \| 舞洲工場 | architecture |
| OSA | Osaka Gas Building \| ガスビル | architecture |
| OSA | Ikoma Building \| 生駒ビルヂング | architecture |
| OSA | Namba Parks \| なんばパークス | architecture |
| OSA | Nakazakicho \| 中崎町 | hiddenGems |
| OSA | Hozenji Yokocho \| 法善寺横丁 | sacredSites |
| OSA | Tsutenkaku \| 通天閣 | history |
| OSA | Chikatsu Asuka Museum \| 大阪府立近つ飛鳥博物館 | architecture |
| OSA | Namba Yasaka Shrine \| 難波八阪神社 | sacredSites |
