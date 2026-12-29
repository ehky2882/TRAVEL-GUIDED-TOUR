# San Sebastián batch 1: Atlas Studio EAS (40 singles), wired 2026-12-29

Source: a contributor drop (Dropbox), one `output <Name> <lat>, <lon>` folder per tour. Scripts are numbered 01–44;
**13, 28, 29 and 43 were not supplied** (asked, not answered). `scripts/` holds both texts as delivered,
`coordinates.tsv` is as wired, `tools/wire_san_sebastian.py` is the assembler (run once only).

- **New maker:** Atlas Studio EAS 🇪🇸, handle `atlas.eas`, uuid5 `atlas-maker:eas` = `75dc366f-4cf9-556c-8a65-4f305194a333`.
  The 90th studio, inserted after COV. Ids: `atlas-tour:eas:eas-<slug>`, stops `atlas-stop:eas:eas-<slug>:1`.
- **gh-pages:** `37bf77a`, one commit, 215 files (40 audio, 175 images), A only.
- **One photo left out:** `Borda Berri_3.webp` shows a different bar (its glasses appear to read "Zeruko"; pintxos on the counter).
- **City** is the municipality: San Sebastián 35, Errenteria, Getaria, Astigarraga, Hernani and Pasaia 1 each.
- **Coordinates:** all as supplied. Koldo Mitxelena's folder had none; the contributor sent 43.3161417, -1.9815711 (on the
  building). `check-coordinates.py --drop` flagged Kursaal, Chillida Leku and Borda Berri: false alarms, checked by hand
  (17 m, 8 m from a sculpture in the park, 17 m). BIAS 13/20 north, median +5.5 m, p = 0.26: not significant. Monte Urgull sits on the hill, not at its foot, so its radius is 100 m.
- **Audio:** machine-transcribed and compared with the scripts; all 40 match, no "[beat]" spoken. Nobody listened by ear.
- **Transcript:** the scripts spell years out for the voice; the transcript shows figures.
- **Architect tags (Job 5), 15 new.** From the scripts: Charles Mewès, Francisco de Urcola, Selden Wornum, Nieto Sobejano,
  Luis Peña Ganchegui, Antonio Cortázar, José de Goicoa (and Rafael Moneo, existing). From other sources: Manuel de Echave and
  Ramón Cortázar (cathedral), Ramón Cortázar and Luis Elizalde (Koldo Mitxelena), Luis Elizalde (funicular station) and
  Julio Zapata (bridge), all from the city's PEPPUC sheets; Pedro Ignacio de Lizardi (basilica, Turismo Euskadi); Jon and Naiara
  Montero (Tabakalera, CIC Construcción); Mecanismo (Akelarre hotel, Metalocus); Joaquín Montero (Chillida Leku, Wallpaper).
  Not tagged: Chillida and Oteiza (sculptors), José Eugenio Ribera and Emilio Huici (engineers).

## Known errors in the narration, shipped on the contributor's instruction

- **Koldo Mitxelena** says twice it is beside Plaza Gipuzkoa; that is ~570 m north. It stands by the cathedral. The centre is
  also closed for works, reopening forecast for early 2027 (Noticias de Gipuzkoa, 2026-11-10).
- **Paseo Nuevo** puts the Aquarium at the opposite end from the Oteiza sculpture (they are ~220 m apart) and dates the whale
  to 1871 (most sources: 1878).
- **Elkano** says there is no tasting menu; Guía Repsol lists a €170 set menu.
- **Kursaal** says the old casino opened in 1922 (most sources: 1921).

## Tours

| # | Title | City | Category |
|---|---|---|---|
| 01 | Hotel María Cristina | San Sebastián | architecture |
| 02 | Hotel de Londres y de Inglaterra | San Sebastián | history |
| 03 | Akelarre | San Sebastián | foodAndDrink |
| 04 | Arzak | San Sebastián | foodAndDrink |
| 05 | Bar Nestor | San Sebastián | foodAndDrink |
| 06 | La Cuchara de San Telmo | San Sebastián | foodAndDrink |
| 07 | Casa Urola | San Sebastián | foodAndDrink |
| 08 | Ganbara | San Sebastián | foodAndDrink |
| 09 | Borda Berri | San Sebastián | foodAndDrink |
| 10 | Txepetxa | San Sebastián | foodAndDrink |
| 11 | Mugaritz | Errenteria | foodAndDrink |
| 12 | Elkano | Getaria | foodAndDrink |
| 14 | La Viña | San Sebastián | foodAndDrink |
| 15 | Antonio Bar | San Sebastián | foodAndDrink |
| 16 | Bodega Donostiarra | San Sebastián | foodAndDrink |
| 17 | Petritegi Cider House \| Petritegi Sagardotegia | Astigarraga | foodAndDrink |
| 18 | Casa Ponsol | San Sebastián | culturalHeritage |
| 19 | Aitor Lasa Gaztategia | San Sebastián | foodAndDrink |
| 20 | Loreak Mendian | San Sebastián | hiddenGems |
| 21 | Casa Otaegui | San Sebastián | foodAndDrink |
| 22 | La Bretxa Market \| Mercado de la Bretxa | San Sebastián | foodAndDrink |
| 23 | Kaxilda | San Sebastián | literature |
| 24 | Kursaal | San Sebastián | architecture |
| 25 | San Telmo Museum \| San Telmo Museoa | San Sebastián | architecture |
| 26 | Tabakalera | San Sebastián | visualArt |
| 27 | Chillida Leku | Hernani | visualArt |
| 30 | The Comb of the Wind \| Peine del Viento | San Sebastián | visualArt |
| 31 | Empty Construction \| Construcción vacía | San Sebastián | visualArt |
| 32 | Miramar Palace \| Palacio de Miramar | San Sebastián | architecture |
| 33 | Cathedral of the Good Shepherd \| Catedral del Buen Pastor | San Sebastián | sacredSites |
| 34 | Basilica of Santa María del Coro \| Basílica de Santa María del Coro | San Sebastián | sacredSites |
| 35 | Victoria Eugenia Theatre \| Teatro Victoria Eugenia | San Sebastián | musicAndPerformance |
| 36 | Koldo Mitxelena Cultural Centre \| Koldo Mitxelena Kulturunea | San Sebastián | literature |
| 37 | Igueldo Funicular \| Funicular de Igueldo | San Sebastián | history |
| 38 | Mount Urgull \| Monte Urgull | San Sebastián | history |
| 39 | New Promenade \| Paseo Nuevo | San Sebastián | natureAndParks |
| 40 | Zurriola Beach \| Playa de la Zurriola | San Sebastián | natureAndParks |
| 41 | María Cristina Bridge \| Puente de María Cristina | San Sebastián | architecture |
| 42 | Cristina Enea Park \| Parque Cristina Enea | San Sebastián | natureAndParks |
| 44 | Albaola Maritime Factory \| Albaola Itsas Kultur Faktoria | Pasaia | culturalHeritage |
