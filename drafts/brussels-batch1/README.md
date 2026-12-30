# Brussels batch 1: 52 single-stop audio tours

Staged scripts, no audio or images yet, not wired into the catalogue. Each place is its own tour, with four files in
`scripts/`: `<slug>.txt` (clean), `<slug>.md` (clean, with address, coordinate, sources, notes and pronunciation),
`<slug>_TTS.txt` and `<slug>_TTS.md` (respelled, no `[beat]`). The files are generated: edit `tools/` and run
`python3 tools/build.py`. `coordinates.tsv` has every pin (Google Maps, WGS-84).

## Check before recording

- Hôtel Espérance now sells daytime rooms only, not overnight stays.
- CBR Building already exists in the catalogue as a link pin (a place question for the owner).
- Mix Brussels and Royale Belge are the same building; Bozar, BNP Paribas Fortis and Galerie Ravenstein are neighbours.
- La Fleur en Papier Doré reopened in 2023 after a bankruptcy: confirm it is trading.
- Cité Moderne is under restoration, planned to 2032.
- Directions on the pavement were written from maps, photographs and published descriptions, and need a listen on site.
- Some connecting details (nearby walks, well-known local lore) are general knowledge rather than from the listed pages.

| # | Category | Tour | Coordinate | Words |
|---|---|---|---|---|
| 1 | Stay | [Mix Brussels Souverain](scripts/bru_01_mix_brussels.md) | 50.8030129, 4.4262515 | 354 |
| 2 | Stay | [The Hoxton, Brussels](scripts/bru_02_hoxton.md) | 50.8557157, 4.3632744 | 352 |
| 3 | Stay | [JAM Hotel Brussels](scripts/bru_03_jam_hotel.md) | 50.8270971, 4.3553464 | 342 |
| 4 | Stay | [Corinthia Grand Hotel Astoria Brussels](scripts/bru_04_astoria.md) | 50.8511628, 4.3650924 | 355 |
| 5 | Stay | [Hôtel Espérance](scripts/bru_05_esperance.md) | 50.8527998, 4.3552008 | 352 |
| 6 | Dine | [Kline Brussels](scripts/bru_06_kline.md) | 50.8529271, 4.3435556 | 366 |
| 7 | Dine | [Barge](scripts/bru_07_barge.md) | 50.8569384, 4.3469411 | 343 |
| 8 | Dine | [humus x hortense](scripts/bru_08_humus_hortense.md) | 50.8294938, 4.3704224 | 320 |
| 9 | Dine | [Le Tournant](scripts/bru_09_le_tournant.md) | 50.8357044, 4.3696004 | 354 |
| 10 | Dine | [Nénu](scripts/bru_10_nenu.md) | 50.8342267, 4.3548258 | 360 |
| 11 | Dine | [Fernand Obb Delicatessen Saint-Gilles](scripts/bru_11_fernand_obb.md) | 50.8260055, 4.3474941 | 360 |
| 12 | Dine | [Noordzee - Mer du Nord](scripts/bru_12_noordzee.md) | 50.8502933, 4.3476576 | 360 |
| 13 | Dine | [Taverne du Passage](scripts/bru_13_taverne_du_passage.md) | 50.8475999, 4.3546018 | 370 |
| 14 | Drink | [L'Archiduc](scripts/bru_14_archiduc.md) | 50.8490508, 4.3475546 | 354 |
| 15 | Drink | [La Fleur en Papier Doré](scripts/bru_15_fleur_papier_dore.md) | 50.842895, 4.3507398 | 368 |
| 16 | Drink | [Le Cirio](scripts/bru_16_le_cirio.md) | 50.8483055, 4.3507131 | 373 |
| 17 | Drink | [Brasserie Verschueren](scripts/bru_17_verschueren.md) | 50.830211, 4.3442467 | 367 |
| 18 | Drink | [Brasserie Cantillon Brewery & Museum](scripts/bru_18_cantillon.md) | 50.8415113, 4.3356532 | 354 |
| 19 | Drink | [Brasserie de la Senne](scripts/bru_19_brasserie_senne.md) | 50.8677058, 4.3489372 | 367 |
| 20 | Drink | [MOK Coffee](scripts/bru_20_mok.md) | 50.8528793, 4.3417987 | 366 |
| 21 | Drink | [Lil' BOUCHE](scripts/bru_21_lil_bouche.md) | 50.8449026, 4.3531218 | 363 |
| 22 | Shop | [Rotor DC](scripts/bru_22_rotor_dc.md) | 50.8752558, 4.4170367 | 358 |
| 23 | Shop | [Peinture Fraîche](scripts/bru_23_peinture_fraiche.md) | 50.827906, 4.3705945 | 361 |
| 24 | Shop | [Saint-Martin Bookshop](scripts/bru_24_saint_martin_bookshop.md) | 50.8527784, 4.3453002 | 362 |
| 25 | Shop | [Tropismes](scripts/bru_25_tropismes.md) | 50.8481864, 4.3548706 | 366 |
| 26 | Shop | [Stijl](scripts/bru_26_stijl.md) | 50.8504525, 4.3457352 | 361 |
| 27 | Shop | [Spazio Nobile](scripts/bru_27_spazio_nobile.md) | 50.8166757, 4.3520825 | 379 |
| 28 | Shop | [Vieux Marché, Place du Jeu de Balle](scripts/bru_28_vieux_marche.md) | 50.8370477, 4.34582 | 368 |
| 29 | Visit | [Musée Horta](scripts/bru_29_musee_horta.md) | 50.8241396, 4.3555171 | 372 |
| 30 | Visit | [Hôtel Solvay](scripts/bru_30_hotel_solvay.md) | 50.8263577, 4.3654132 | 378 |
| 31 | Visit | [Hôtel van Eetvelde](scripts/bru_31_hotel_van_eetvelde.md) | 50.8472083, 4.380497 | 368 |
| 32 | Visit | [Maison Hannon](scripts/bru_32_maison_hannon.md) | 50.8209031, 4.3522043 | 367 |
| 33 | Visit | [Maison Autrique](scripts/bru_33_maison_autrique.md) | 50.8632575, 4.3731694 | 365 |
| 34 | Visit | [Kanal - Centre Pompidou](scripts/bru_34_kanal.md) | 50.8586734, 4.3479138 | 377 |
| 35 | Visit | [Villa Empain](scripts/bru_35_villa_empain.md) | 50.8075063, 4.3843535 | 391 |
| 36 | Visit | [Museum & Gardens David and Alice van Buuren](scripts/bru_36_van_buuren.md) | 50.8100523, 4.3538278 | 382 |
| 37 | Visit | [Wiels](scripts/bru_37_wiels.md) | 50.8243881, 4.3257873 | 376 |
| 38 | Visit | [Bozar - Centre for Fine Arts](scripts/bru_38_bozar.md) | 50.8442559, 4.3595536 | 376 |
| 39 | Visit | [Foodmet](scripts/bru_39_foodmet.md) | 50.8423011, 4.329235 | 364 |
| 40 | Observe | [Stoclet Palace](scripts/bru_40_stoclet.md) | 50.8351107, 4.4161112 | 373 |
| 41 | Observe | [CBR Building](scripts/bru_41_cbr.md) | 50.7952199, 4.4053365 | 371 |
| 42 | Observe | [Royale Belge](scripts/bru_42_royale_belge.md) | 50.8026912, 4.4264837 | 381 |
| 43 | Observe | [ING Marnix](scripts/bru_43_ing_marnix.md) | 50.8398201, 4.3654926 | 386 |
| 44 | Observe | [BNP Paribas Fortis Montagne du Parc](scripts/bru_44_bnp_paribas_fortis.md) | 50.8449178, 4.360095 | 379 |
| 45 | Observe | [Jardin de la Cité Administrative](scripts/bru_45_cite_administrative.md) | 50.8517443, 4.363173 | 368 |
| 46 | Observe | [Galerie Ravenstein](scripts/bru_46_ravenstein.md) | 50.8447361, 4.3585078 | 377 |
| 47 | Observe | [Gare Maritime](scripts/bru_47_gare_maritime.md) | 50.8641378, 4.3449312 | 386 |
| 48 | Observe | [Flagey](scripts/bru_48_flagey.md) | 50.826749, 4.3728102 | 378 |
| 49 | Observe | [Église Saint-Jean-Baptiste](scripts/bru_49_saint_jean_baptiste.md) | 50.8570599, 4.3404021 | 389 |
| 50 | Observe | [Le Logis-Floréal](scripts/bru_50_logis_floreal.md) | 50.8001886, 4.4153366 | 365 |
| 51 | Observe | [Pl. des Coopérateurs (Cité Moderne)](scripts/bru_51_cite_moderne.md) | 50.8680321, 4.3043239 | 377 |
| 52 | Observe | [Alma](scripts/bru_52_alma.md) | 50.8498672, 4.4533654 | 379 |
