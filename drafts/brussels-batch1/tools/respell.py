# phrase or word | respelling. Lowercase words, no hyphens, no all-caps. Longest match wins.
RAW = """
51N4E|fifty one en four ee
IBM|eye bee em
BNP Paribas Fortis|bee en pee Pareebah Fortiss
CBR|see bee ar
ING|eye en jee
ORG|Org
UNESCO|Younesko
Rotor DC|Rotor dee see
MOK|Mock
humus x hortense|Humus and Ortonss
Boulevard du Souverain|Boolevar dew Soovran
Royale Belge|Rwah yal Belj
Lionel Jadot|Leeonel Zhaddo
Jadot|Zhaddo
Botanique|Bottaneek
brocantes|brokkonts
Chaussée de Charleroi|Showsay de Sharl rwah
Chaussée de Wavre|Showsay de Vahvr
Chaussée de la Hulpe|Showsay de la Oolp
Chaussée de Haecht|Showsay de Hahkt
Saint-Luc|San Lewk
Olivia Gustot|Olivia Goosto
Saint-Gilles|San Zheel
Saint-Gilloise|San Zheelwahz
Rue Américaine|Rew Amerry ken
Rue Royale|Rew Rwah yal
Henri van Dievoet|Onree van Deevoot
Rue du Finistère|Rew dew Finnis tair
Rue Neuve|Rew Nerve
Espérance|Espairawnce
Léon Govaerts|Layon Hovarts
Govaerts|Hovarts
Buuren|Bewren
Buurens|Bewrens
Uccle|Ewkl
Avenue Léo Errera|Avenue Layo Errayra
Rue de Flandre|Rew de Flondr
Nico Corbesier|Neeko Corbeseeyay
béton brut|bayton brewt
Sainte-Catherine|Sant Catreen
Maison de la Bellone|Mayzon de la Bellon
Boulevard d'Ypres|Boolevar deepr
Boulevard de Dixmude|Boolevar de Deeksmewd
Dixmude|Deeksmewd
Ypres|Eepr
Grégoire Gillard|Graygwahr Zheelar
Salsify|Salsify
Citroën|Sitro en
Kanal|Kannal
Rue de Vergnies|Rew de Vairnyee
Ixelles|Eeksell
Place Flagey|Plass Flazhay
Flagey|Flazhay
Nicolas Decloedt|Nicolas Deckloot
Caroline Baerten|Caroline Barten
Dries Delanote|Drees Dellanote
Le Tournant|Le Toornon
rillettes|ree yet
Porte de Namur|Port de Namewr
Matongé|Mattongay
Kinshasa|Kinshahsa
Nénuphar|Naynewfar
Nénu|Naynew
Rue Dejoncker|Rew Deyonker
Avenue Louise|Avenue Loo eez
Tutu Pham|Tootoo Fam
anh nhau|an nyow
Place Stéphanie|Plass Stayfanee
Hôtel Solvay|Otel Solvay
Hôtel Tassel|Otel Tassel
Hôtel Max Hallet|Otel Max Allay
hôtel|otel
Rue de Tamines|Rew de Tammeen
Obbrussel|Ob brussel
Obb|Ob
Cédric Mosbeux|Saydreek Mosber
Mosbeux|Mosber
Parvis de Saint-Gilles|Parvee de San Zheel
Verschueren|Vair skewren
Louis-François|Looee Fronswah
Noordzee|Nordzay
Mer du Nord|Mare dew Nor
Galerie de la Reine|Gallery de la Ren
Galerie des Princes|Gallery day Pranss
Galerie du Roi|Gallery dew Rwah
Galerie Ravenstein|Gallery Rahvenstine
Rue Ravenstein|Rew Rahvenstine
Saint-Hubert|Sant Ewbair
Taverne du Passage|Tavairn dew Passarj
Charles Kaisin|Sharl Kayzan
vol-au-vent|volovon
waterzooi|wahterzoy
Ghent|Gent
Baudelaire|Bodelair
Verlaine|Vairlen
Rimbaud|Rambo
L'Archiduc|Larsheedewk
Rue Antoine Dansaert|Rew Ontwan Dansart
Rue Dansaert|Rew Dansart
Dansaert|Dansart
Stijl|Style
Rue des Alexiens|Rew dayz Alexian
Sablon|Sabblon
Geert van Bruaene|Gairt van Brewahner
Van Bruaene|Van Brewahner
Magritte|Magreet
Hergé|Airzhay
Hugo Claus|Hewgo Klowss
Notre-Dame de la Chapelle|Notr Dahm de la Shappell
Pieter Bruegel|Peeter Broygel
Bruegel|Broygel
Rue de la Bourse|Rew de la Boorss
Francesco Cirio|Franchesko Chirrio
Cirio|Chirrio
half en half|harf on harf
Rodin|Roddan
kriek|kreek
gueuze|gerz
faro|farro
lambic|lambick
Rue Gheude|Rew Gerd
Anderlecht|Anderlekt
Cantillon|Contee yon
Marie Troch|Maree Trosh
Senne|Sen
Générale|Zhaynay ral
Bernard Leboucq|Bairnar Le Book
Yvan De Baets|Eevan de Bahts
Zinnebir|Zinnabeer
zinneke|zinnaker
Zennebar|Zennabar
Tour and Taxis|Toor ay Taxee
Gare Maritime|Gar Marriteem
Leuven|Lurven
Jens Crabbé|Yens Krabbay
Crabbé|Krabbay
matcha|match a
kvass|kvass
Rue des Éperonniers|Rew dayz Epperonyay
Minet Frères|Meenay Frair
Antoine Cornil|Ontwan Cornee
Horta's|Orta's
Horta|Orta
Evere|Ayver
Avenue de Bâle|Avenue de Bahl
Peinture Fraîche|Pantewer Fresh
Peinture fraîche|Pantewer fresh
Rue Lesbroussart|Rew Laybroossar
Châtelain|Shattalan
Margiela|Marzhella
Sonja Noël's|Sonya Noell's
Sonja Noël|Sonya Noell
Aya Noël|Aya Noell
Noël|Noell
Sonja's|Sonya's
Stéphane Aisinber|Stayfan Eyezinbair
Aisinber|Eyezinbair
Tropismes|Tropeezm
Brigitte de Meeûs|Brizheet de Mayuss
Jacques Bauduin|Zhack Bodwan
Dries Van Noten|Drees van Noten
Ann Demeulemeester|Ann de Merlermayster
Rue Franz Merjay|Rew Fronz Mairzhay
Spazio Nobile|Spatsio Nobbilay
Lise Coirier|Leez Kwahryay
Gian Giuseppe Simeone|Jan Joo seppay Simmay ohnay
Avenue Brugmann|Avenue Brewgman
Avenue de la Jonction|Avenue de la Zhonksyon
Maison Hannon|Mayzon Annon
Hannon|Annon
Place du Jeu de Balle|Plass dew Zher de Bal
Marolles|Marroll
Vossenplein|Vossen pline
Rue des Renards|Rew day Renar
Joseph Poelaert|Joseph Poolart
Armand Solvay|Armon Solvay
Théo van Rysselberghe|Tayo van Risselbairg
Wittamer|Vittamer
Avenue Palmerston|Avenue Palmerston
Edmond van Eetvelde|Edmon van Aytvelder
Van Eetvelde|Van Aytvelder
Square Ambiorix|Square Ambiorix
Maison Saint-Cyr|Mayzon San Seer
Édouard Hannon|Aydwar Annon
Jules Brunfaut|Zhewl Brunfo
Brunfaut|Brunfo
Paul Baudouin|Pol Bodwan
Émile Gallé|Aymeel Gallay
Nancy|Nonsee
Victor Rousseau|Victor Roosso
Schaerbeek|Skarbake
Eugène Autrique|Erzhenn Oatreek
sgraffito|zgraffeeto
Saint-Servais|San Sairvay
Avenue Louis Bertrand|Avenue Looee Bairtron
Square Sainctelette|Square Sanktellet
Louis Empain|Looee Ompan
Empain|Ompan
Michel Polak|Meeshell Polack
Boghossian|Boggossian
Boghossians|Boggossians
Bois de la Cambre|Bwah de la Kombr
La Cambre Abbey|La Kombr Abbey
Gustave van de Woestyne|Gustav van de Woostiner
Raoul Dufy|Raool Dewfee
René Pechère|Renay Pesh air
Pechère|Pesh air
Avenue Van Volxem|Avenue van Volksem
Wielemans-Ceuppens|Weelemans Kerpens
Adrien Blomme|Adreean Blom
Wiel's|Wheels
Wiels|Wheels
Bozar|Bozahr
Henry Le Boeuf|Onree le Berf
Abattoir|Abbatwar
Grand-Place|Gron Plass
Rue Ropsy Chaudron|Rew Ropsee Showdron
Avenue de Tervueren|Avenue de Tairvewren
Stoclet|Stocklay
Adolphe Stoclet|Addolf Stocklay
Josef Hoffmann|Yosef Hoffman
Woluwe Park|Wolloowee Park
Constantin Brodzki|Constanteen Brodskee
Brodzki|Brodskee
Marcel Lambrichs|Marsell Lambricks
Corten|Cor ten
René Stapels|Renay Stappels
Pierre Dufau|Pyair Dewfo
Avenue Marnix|Avenue Marnix
Le Corbusier|Le Korbewzyay
Léon Lambert|Layon Lombair
Medici|Meddichee
Giacometti|Jackometty
travertine|travverteen
Rue Montagne du Parc|Rew Montanye dew Park
Baumschlager Eberle|Bowmshlahger Ayberler
Atomium|Atomium
Alexis Dumont|Alexee Dewmon
Philippe Dumont|Fileep Dewmon
Alexis|Alexee
Neutelings Riedijk|Nurtelings Reedike
Joseph Diongre|Joseph Deeongr
Diongre|Deeongr
Saint-Jean-Baptiste|San Zhon Bateest
Parvis|Parvee
Molenbeek|Mohlenbake
Watermael-Boitsfort|Wahtermahl Bwahfor
Le Logis|Le Lozhee
Floréal|Floray al
Jean-Jules Eggericx|Zhon Zhewl Eggericks
Eggericx's|Eggericks's
Louis Van der Swaelmen|Looee van der Swahlmen
Berchem-Sainte-Agathe|Bairkem Sant Aggat
Berchem|Bairkem
Cité Moderne|Seetay Modairn
Victor Bourgeois|Victor Boorzhwah
Bauhaus|Bowhouse
Rue de la Gérance|Rew de la Zhayronss
Lucien Kroll|Lewsyan Kroll
Simone|Seemon
La Mémé|La Maymay
Maison Médicale|Mayzon Maydeekal
Jean|Zhon
Belga|Belga
Doré|Doray
Rue Sainte-Catherine|Rew Sant Catreen
Rue|Rew
Saint-Martin|San Martan
Hoffmann|Hoffman
café|caffay
cafés|caffays
naïve|naive
château|shatto
"""
RESPELL = {}
for l in RAW.strip().splitlines():
    a, b = l.split("|")
    if a != b: RESPELL[a] = b
