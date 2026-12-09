"""The Budapest scripts, from Bourdain's Parts Unknown 'Budapest' (CNN, season 5, first aired 7 June 2015).
Clean text is authored here; `python3 build.py tours_budapest` writes the .md / .txt files into
drafts/bourdain-budapest/ and derives the TTS-safe versions.

Only the Budapest stops are written. The episode's two Szeged stops (Öreg Korössy Halászcsárda, and the
cinema now named for Vilmos Zsigmond) are 170 km away, written in tours_szeged.py; the two dinners were in private homes.
See drafts/bourdain-budapest/README.md."""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "bourdain-budapest")

EP = ("CNN rush transcript, Anthony Bourdain: Parts Unknown, 'Budapest' (transcript dated 10 June 2015; all quoted lines read here)",
      "https://transcripts.cnn.com/show/abpu/date/2015-06-10/segment/01")
CUFF = ("Explore Parts Unknown, Bourdain, off the cuff: Budapest (CNN's own cleaned-up quotations from the episode; used where it differs from the rush transcript)",
        "https://explorepartsunknown.com/budapest/bourdain-off-the-cuff-budapest/")
EAT = ("Explore Parts Unknown, Eat like Bourdain: Budapest (venues, addresses, what Bourdain ate, who he ate with)",
       "https://explorepartsunknown.com/budapest/eat-like-bourdain-12")
NOTES = ("Explore Parts Unknown, Bourdain's field notes: Budapest",
         "https://explorepartsunknown.com/budapest/bourdains-field-notes-budapest/")
WLB = ("We Love Budapest, CNN's Anthony Bourdain visits Pléh Csárda in Budapest (9 June 2015: aired 7 June, filmed in January; also New York Café, Belvárosi Disznótoros, Gellért Baths)",
       "https://welovebudapest.com/en/article/2015/06/09/cnn-s-anthony-bourdain-visits-pleh-csarda-in-budapest/")

BOURDAIN = {"Bourdain": "bordain", "Bourdain's": "bordain's"}
ZS = {"Vilmos Zsigmond": "vil mosh zhig mond", "Zsigmond": "zhig mond", "Zsigmond's": "zhig mond's", "Vilmos": "vil mosh"}

TOURS = [
{
"slug": "bourdain_budapest_01_gellert_hill",
"title": "Gellért Hill",
"subtitle": "Gellért-hegy, at the foot of the Liberty Statue",
"address": "Citadella sétány, 1118 Budapest (the terrace below the Liberty Statue)",
"coord": "47.486745, 19.048028",
"body": """\
"If you can look down, you're always in Buda. If you look up to something, then you're in Pest." Well, you're looking down. So you're in Buda.

You should be at the foot of the Liberty Statue, high on Gellért Hill: a bronze woman on a tall stone column, holding a palm leaf over her head. Put her at your back and the Danube below you. The white suspension bridge off to your left is Elisabeth Bridge. The green one, further round to your right, is Liberty Bridge. Everything across the water is Pest.

That rule of thumb came from the poet Péter Zilahy, who brought Anthony Bourdain up here in the winter of 2015. Bourdain looked out at all this. "It's beautiful here. They say that, of course, that Budapest is beautiful. But it is, in fact, almost ludicrously beautiful."

Now, the hill. It's named for Gellért, a Venetian monk who became one of Hungary's first bishops. He was killed in a pagan uprising in 1046, and the best-known version of the story says he was put in a barrel and thrown from this hill. You can find him further down, cast in bronze above Elisabeth Bridge, holding up a cross.

The big walls beside you are the Citadella. The Austrians built it after Hungary's revolution of 1848 was crushed, and they didn't build it to keep anyone out. They built it so that almost the whole city could be watched, and if need be shelled, from here. It held sixty cannon.

The statue came in 1947, put up to thank the Soviet army for driving out the Nazis. She's about fourteen metres tall, on a pedestal nearly twice that. And when the city rose against the Soviets in 1956, Soviet troops held this hilltop and fired down into the streets below.

[beat]

That's the thing about this view. Bourdain put it plainly: "They've all been here: the Celts, the Romans, the Mongols, the Ottoman Turks. All had their way or tried." Most of them, sooner or later, wanted to stand exactly where you are.

If you've got the legs for it, take the path down the Danube side of the hill to Gellért's statue, then on to the river. Or head the other way, down towards Liberty Bridge, and you'll come out by the Gellért Baths.
""",
"respell": {**BOURDAIN, "Gellért": "gell airt", "Gellért's": "gell airt's", "Péter Zilahy": "payter zee la hee",
            "Citadella": "tsitta della", "Danube": "dan yoob", "Pest": "pesht", "Budapest": "boo da pesht",
            "Ottoman": "otto man"},
"sources": [
 EP, CUFF, WLB,
 ("Explore Parts Unknown, Eat like Bourdain: Budapest (names the poet as Peter Zilahy; the rush transcript has 'Silahe (ph)')", "https://explorepartsunknown.com/budapest/eat-like-bourdain-12"),
 ("We Love Budapest, Faces behind the places: Szent Gellért (Venetian monk Gerard Sagredo, bishop of Csanád; killed in the 1046 uprising; barrel version 'the most widespread'; his statue above Elisabeth Bridge holds a cross)", "https://welovebudapest.com/en/article/2016/03/25/faces-behind-the-places-in-budapest-szent-gellert/"),
 ("Wikipedia, Citadella (built 1851-54 after the revolution of 1848; sixty cannons; Soviet troops occupied it in 1956 and fired down into the city; reopened 5 April 2026)", "https://en.wikipedia.org/wiki/Citadella"),
 ("Daily News Hungary, Citadella reopening (built in the 1850s after the Habsburgs crushed 1848-49; 'a powerful symbol of control over Pest-Buda'; Liberty Statue unveiled 1947)", "https://dailynewshungary.com/citadella-reopening-budapest-top-panorama-free-park-exhibition"),
 ("Wikipedia, Liberty Statue (Budapest) (1947, for the Soviet troops ending the Nazi occupation; 14 m bronze on a 26 m pedestal; palm leaf; Zsigmond Kisfaludi Strobl)", "https://en.wikipedia.org/wiki/Liberty_Statue_(Budapest)"),
 ("Nominatim/OSM: Szabadság-szobor, Citadella sétány (47.486745, 19.048028), used as the pin", "https://www.openstreetmap.org/search?query=Szabads%C3%A1g-szobor%20Budapest"),
],
"notes": "The Buda/Pest line is Zilahy's, not Bourdain's. The transcript gives the speaker as 'Peter Silahe (ph), Budapest born poet and performance artist'; Explore Parts Unknown names him Peter Zilahy, which is the Hungarian poet Péter Zilahy. Bourdain's 'From high up Gellért Hill...' is in the transcript, but the exact spot is not named; the script does not claim he stood at the statue, only that Zilahy brought him 'up here'. Filming was in January 2015 (We Love Budapest), hence 'the winter of 2015'. The Bourdain lines use the off-the-cuff wording ('Celts', not the transcript's 'Silts (ph)'). Statue height: Wikipedia says 14 m on a 26 m pedestal; the script says 'about fourteen metres' and 'nearly twice that'. The Citadella was built by Hungarian forced labour for the Austrian commander Haynau (Wikipedia); the script says 'the Austrians built it'. 'Shelled' is the editorial reading of a fort with sixty guns pointed at a city; the sources say 'symbol of control' and 'almost every part of the city is visible'. Left and right assume you face the river with the statue behind you: Elisabeth Bridge is north-east of the statue, Liberty Bridge east-south-east. Check on site.",
},
{
"slug": "bourdain_budapest_02_new_york_cafe",
"title": "New York Café",
"subtitle": "New York Kávéház, Erzsébet körút",
"address": "Erzsébet körút 9-11, 1073 Budapest",
"coord": "47.498678, 19.070464",
"body": """\
"The New York Café is one of the last remnants of a society where artists and writers were valued citizens, regardless of financial means." That was Anthony Bourdain, in 2015, about the building in front of you.

Erzsébet körút, the Grand Boulevard, at the corner of Dohány Street. The great carved palace on this corner is the New York Palace, and the café is on its ground floor. Before you go in, run your eye along the front. There are bronze devils up there, little faun-like figures holding lanterns. Fourteen of them, by the sculptor Károly Senyei.

The palace was finished in 1894, for the New York Life Insurance Company, which wanted a headquarters in Budapest grand enough to say so. The architect was Alajos Hauszmann. Inside, there are twisted marble columns, painted ceilings and Venetian chandeliers.

The famous story is that on opening night, someone threw the key into the Danube, so the place could never close. The café itself will tell you that's a legend, and probably about a later reopening, in 1927. It's still a good story.

What's true is that it became a home for writers. Bourdain came here with the poet Péter Zilahy, who described how it worked: "If you looked like a writer, they would bring you paper and ink." A coffee could buy you the whole day. Bourdain asked him why a café would bother. "It was a different time," said Zilahy. "It was not simply about the money." It was about identity.

Bourdain had the goose liver terrine, because "foie gras is everywhere in Hungary, all over every menu. And it's good, really good." And then a pork throttle stew, "mostly because I like the sound of throttle."

[beat]

At the end, the two of them agreed on one thing. "Those days will never return," said Bourdain. And it's true: the writers' tables are mostly tourists' tables now. But the room is still here, still open, still asking to be looked at.

From here, walk down Dohány Street, away from the boulevard, for about ten minutes. You'll come to the Dohány Street Synagogue, the largest in Europe, and worth seeing from the outside even if you don't go in.
""",
"respell": {**BOURDAIN, "Erzsébet körút": "er zhay bet kur oot", "Dohány": "doh hine", "Károly Senyei": "kar oy shen yay",
            "Alajos Hauszmann": "olloyosh house man", "Péter Zilahy": "payter zee la hee", "Zilahy": "zee la hee",
            "Venetian": "veneeshun", "foie gras": "fwah grah", "terrine": "terreen", "Danube": "dan yoob",
            "Budapest": "boo da pesht", "faun-like": "fawn like"},
"sources": [
 EP, CUFF, EAT, WLB,
 ("New York Café, History since 1894 (palace built 1892-94 for the New York Life Insurance Company; Hauszmann with Korb and Giergl; the key-in-the-Danube legend 'cannot be regarded as a proven historical fact', likely the 1927 reopening)", "https://newyorkcafe.hu/en/history-since-1894/"),
 ("New York Café, Palace and architecture (fourteen bronze devil figures holding lanterns, by Károly Senyei; twisted marble columns, frescoes, Venetian chandeliers; block of Erzsébet Boulevard, Dohány Street and Osváth Street)", "https://newyorkcafe.hu/en/palace-and-architecture/"),
 ("New York Café, home page (open daily from 7am; walk-ins until 6pm, booking advised for dinner)", "https://newyorkcafe.hu/en/"),
 ("Wikipedia, Dohány Street Synagogue (Dohány utca 2; the largest synagogue in Europe)", "https://en.wikipedia.org/wiki/Doh%C3%A1ny_Street_Synagogue"),
 ("Nominatim/OSM: New York Café, Erzsébet körút 9-11 (47.498678, 19.070464), used as the pin", "https://www.openstreetmap.org/search?query=New%20York%20K%C3%A1v%C3%A9h%C3%A1z%20Budapest"),
],
"notes": "All Bourdain quotes are from the episode. The opening line and the foie gras line use the off-the-cuff wording; the rush transcript has 'foie gras is all everywhere'. 'Pork throttle stew' is how both the transcript and Explore Parts Unknown give the dish. The 'paper and ink' line and 'It was a different time... It was not simply about the money', and 'Identity', are Zilahy's, from the transcript. 'Those days will never return' is said by Bourdain and echoed by Zilahy. 'A coffee could buy you the whole day' paraphrases Bourdain's 'a few cents or a few bucks could buy you space all day long'. The transcript's figure of 'more than 500 cafes in this neighborhood' is NOT used: it is an unattributed line in the rush transcript and is not checked. The devils' position on the facade is not given by the source, so the script only says 'up there'. 'The largest in Europe' for the Dohány Street Synagogue: Wikipedia and History Hit (Dohány utca 2, consecrated 1859, about 3,000 seats). The synagogue is at the far, Astoria end of Dohány Street, about 700 m west.",
},
{
"slug": "bourdain_budapest_03_pleh_csarda",
"title": "Pléh Csárda",
"subtitle": "The 'Tin Gundel', Kolozsvár utca market, District XV",
"address": "Kolozsvár utca 48, 1155 Budapest",
"coord": "47.536334, 19.114691",
"body": """\
"If the big wave came, I could surf this thing back to my hotel." Anthony Bourdain, about a schnitzel he was served in here.

Kolozsvár utca, out in the fifteenth district, on the working-class north-eastern edge of Pest, where very few visitors ever come. Pléh Csárda is the little eatery at the Kolozsvár utca market. Have a look for the house rules, because they're the best introduction you'll get.

No tips: don't even try, we won't take them. No Coke: there's homemade raspberry syrup instead. And no half portions, because, as the sign puts it, "Do they give you half a car at the Mercedes dealership?"

The name means, more or less, the Tin Tavern. Locals also call it the Bádog Gundel, the Tin Gundel, which is a joke at the expense of Gundel, the grandest old restaurant in Budapest. István Bábel opened it in 1988, and it has refused to change ever since.

Bourdain came here in 2015, on a local food writer's tip, and of everything in the episode, this was the scene Budapest talked about most. First, a golden pancake filled with chicken livers and drowned in bone marrow sauce. He'd had complaints that he didn't describe food any more, so he obliged. "Look at it. It's chicken livers, bone marrow, paprika. It's a delicious pancake."

Then the schnitzel arrived. "Good lord," he said. "Behold the massiveness, the surfboard-sized schnitzel of justice." It's sold by weight here, and it hangs off the plate. Hardly anyone finishes one. Whatever's left goes home in a carrier bag, which Hungarians call the bag of shame, and wear with pride.

[beat]

"I kid you not," said Bourdain, "this is a testament to a great culture." And then he added, "also gout. But who's counting?"

Before you go, have a wander round the market itself. And if you're coming back to eat, come hungry, and not on a Sunday or Monday, when it's shut.
""",
"respell": {**BOURDAIN, "Pléh Csárda": "playh char da", "Kolozsvár utca": "ko lozh var oot sa", "Bádog Gundel": "bah dog goon del",
            "Gundel": "goon del", "István Bábel": "isht vahn bah bel", "Budapest": "boo da pesht", "Pest": "pesht",
            "schnitzel": "shnitsel", "north-eastern": "north eastern", "working-class": "working class"},
"sources": [
 EP, CUFF, EAT, WLB,
 ("Pléh Csárda, official site (house rules: no tips, no Coke, homemade syrup, no half portions, the Mercedes line; schnitzel and cordon bleu sold by the kilo; Tue-Fri 7:00-19:00, Sat 7:00-15:00, closed Sun and Mon; 1155 Bp., Kolozsvár u. 48)", "https://pleh-csarda.hu/"),
 ("Hungary Unlocked, The best schnitzel in Budapest (updated 24 Sep 2026: 'Tin Tavern', 'Bádog Gundel', a wink at Gundel; 15th district, working-class edge of Pest; the szégyen zacskó, 'bag of shame')", "https://hungaryunlocked.com/best-schnitzel-in-budapest/"),
 ("We Love Budapest, Bádog Gundel (Pléh Csárda) venue page (the schnitzel 'sometimes weighing over a kilogram')", "https://welovebudapest.com/en/venue/badog-gundel-pleh-csarda-1"),
 ("Nominatim/OSM: Pléh Csárda, Kolozsvár utca, Rákospalota, XV. kerület (47.536334, 19.114691), used as the pin", "https://www.openstreetmap.org/search?query=Pl%C3%A9h%20Cs%C3%A1rda%20Budapest"),
],
"notes": "Bourdain quotes are from the episode; the pancake and gout lines use the off-the-cuff wording. The 'writing porn' comparison in the pancake speech is deliberately left out; the script paraphrases it as 'he'd had complaints that he didn't describe food any more'. 'Behold the massiveness, the surfboard-sized... schnitzel of justice' is cut down from the transcript's 'the surfboard-sized fried to order in a pan to only the highest standards schnitzel of justice'. 'Good lord' is from the transcript's run of exclamations as the plate arrives ('Good -- holy -- really? Good lord. Geez.'). 'The scene Budapest talked about most' is We Love Budapest's own claim ('the program segment that is getting the most attention'). 'On a local food writer's tip' is from We Love Budapest, which names András Jókuti. Bábel opened it in 1988 per We Love Budapest (2015); his involvement today is not confirmed, so the script does not say he still runs it. Note there is an unrelated 'Pléh Csárda' restaurant in Dunakeszi (plehcsarda.hu); the right site is pleh-csarda.hu. The house closes for a summer break in late August (16-31 Aug 2026). The market's name and layout were not checked on site.",
},
{
"slug": "bourdain_budapest_04_belvarosi_disznotoros",
"title": "Belvárosi Disznótoros",
"subtitle": "Károlyi utca, Inner City",
"address": "Károlyi utca 17, 1053 Budapest",
"coord": "47.491524, 19.057768",
"body": """\
"A field of dreams, a landscape of braised, and fried, and cured delights that seem, under glass, to go on forever." Anthony Bourdain wasn't describing a fancy restaurant. He was describing the counter just inside this door.

Károlyi utca, in the old Inner City of Pest, at number seventeen. Belvárosi Disznótoros is the shop with the long glass counter of meat. Across the street is the long neoclassical palace of the Károlyi family, which is now the Petőfi Literary Museum.

The name translates, roughly, as the downtown pig-killing. A disznótor is the old country feast that follows a family's pig slaughter, when everything gets made at once: sausages, black puddings, roasts, the lot. This place brings that to the city, and you eat it standing up. There are no chairs, just high tables and counters, and at lunchtime a queue of office workers.

Bourdain was brought here by Daniel Maté, an economist with an unusual hobby: Budapest's butcher shops. He goes two or three times a week, and his fan club for butchers has thousands of followers. "Wherever you are," Bourdain was told, "in five minutes, you can find a butcher where you can eat something."

That's the point. A good Hungarian butcher, he heard, should be able to cut meat, cure meat, make sausage, and cook as well. Bourdain noticed that in France, in Germany and at home in the States, "the old school butchers who know how to do all of these things, they're disappearing." Here, cooking is part of how they've survived.

They were making blood sausage that day. Paprika, marjoram, allspice, rice, and then the blood. He ate it with red cabbage and pickles.

[beat]

"Let there be blood," said Bourdain, "delicious, delicious blood, in tube form, served still steaming."

Before you go, cross over and find the Károlyi garden, the palace's old park, now a public one. It's a quiet patch of green, and a good place to finish whatever you've bought.
""",
"respell": {**BOURDAIN, "Belvárosi Disznótoros": "bel var oh shee dees no toh rosh", "disznótor": "dees no tor",
            "Károlyi utca": "kar oy ee oot sa", "Károlyi": "kar oy ee", "Petőfi": "peh tur fee", "Maté": "mah tay",
            "Pest": "pesht", "Budapest's": "boo da pesht's", "pig-killing": "pig killing", "marjoram": "mar jor um",
            "allspice": "all spice"},
"sources": [
 EP, CUFF, EAT, WLB,
 ("Offbeat Budapest, Belvárosi Disznótoros (Károlyi utca) (Károlyi utca 17, the original branch; no seating, high tables and standing counters; office-worker queue at midday; across the street, the Károlyi palace and its park, now the Petőfi Literary Museum; lunch only)", "https://www.offbeatbudapest.com/places/belvarosi-disznotoros/"),
 ("We Love Budapest, Pigs in Király Street (2015: 'Belvárosi Disznótoros (Downtown Pig Slaughter)'; the Károlyi Mihály Street original; 'Hungarian sausage and black pudding is the best of Hungarian cuisine when eaten standing on our feet')", "https://welovebudapest.com/en/article/2015/03/05/pigs-in-kiraly-street-the-new-belvarosi-disznotoros-is-heaven-for-meat-lovers"),
 ("Belvárosi Disznótoros, official site (inspired by rural pig slaughters; Károlyi utca, Király utca and Etele Pláza branches)", "https://www.belvarosidisznotoros.hu/"),
 ("Nominatim/OSM: Belvárosi Disznótoros, Károlyi utca 17 (47.491524, 19.057768), used as the pin", "https://www.openstreetmap.org/search?query=Belv%C3%A1rosi%20Diszn%C3%B3toros%20K%C3%A1rolyi%20utca"),
],
"notes": "Bourdain's lines are from the episode; the closing line uses the off-the-cuff wording, which has 'heaving' where the rush transcript has 'heating', and the script stops before either word. The 'stand by for...' joke is not used. Daniel Maté is named by Explore Parts Unknown ('writer, economist, and Budapest butcher shop connoisseur'); the transcript has 'Daniel Matta (ph)'. Several lines in the rush transcript are labelled 'UNIDENTIFIED MALE', so the script attributes them as things Bourdain 'was told' or 'heard', not to Maté by name: the seventy butchers, 'in five minutes', the cut-cure-sausage-cook line, 'two or three times a week', and the Facebook fan club ('nearly 10,000 likes', given in the script as 'thousands of followers'). The 'disappearing' line is Bourdain's. The blood sausage seasoning list is as spoken on camera; salt and sugar also go in. 'The old country feast that follows a family's pig slaughter' is the standard meaning of disznótor; the shop's own site says its food comes from 'vidéki disznóvágások', rural pig slaughters. Which branch: Explore Parts Unknown gives Károlyi u. 17. Hours vary, and it is closed Sundays; the script does not give hours.",
},
{
"slug": "bourdain_budapest_05_gellert_baths",
"title": "Gellért Baths",
"subtitle": "Gellért gyógyfürdő, at the Buda end of Liberty Bridge",
"address": "Kelenhegyi út 4, 1118 Budapest",
"coord": "47.483816, 19.050953",
"body": """\
There's been a bath on this spot, give or take, since the Middle Ages. The one in front of you is closed, but only for a while.

Kelenhegyi út, just round the corner from the Buda end of Liberty Bridge. The long, pale building rising against the hill is the Hotel Gellért, and the baths are part of the same building, with their own entrance here at number four. Since the first of October 2025, the doors have been shut for a full renovation. The plan is to reopen in 2028.

Anthony Bourdain came here in 2015 with the cinematographer Vilmos Zsigmond, the man who shot The Deer Hunter and Close Encounters of the Third Kind. "One thing that hasn't changed through the years," said Bourdain, "is the Hungarian affection for taking the waters: marinating in thermal baths, a tradition going back to the Romans, continued by the Ottomans, and something that survived right through two wars and communism."

The hot springs here come straight out of Gellért Hill, at around thirty-five to forty degrees. The Ottomans bathed in them in the sixteenth century. For a long time this was known as the muddy bath, because of the mineral mud that settled at the bottom of the pools.

The building you see went up between 1912 and 1918, in Hungarian Art Nouveau, full of Zsolnay tiles and mosaics, with a great glass-roofed hall inside and a wave pool added in the twenties. Bourdain called the city's grand baths "elaborate wedding cakes," and said there were "none more storied than the Gellért."

Zsigmond arrived in Budapest as a film student at twenty-one, just after the war, when half the city was still in ruins and he was often too poor for lunch. Bourdain asked who came here back then. Everybody, he said. It was cheap.

[beat]

That's what I like about it. A palace, built round a bath that ordinary people could afford.

While the Gellért is closed, the Rudas is the nearest of the old baths, about fifteen minutes north along the river, at the Buda end of Elisabeth Bridge. And the footpath up Gellért Hill starts just behind this building.
""",
"respell": {**BOURDAIN, **ZS, "Gellért": "gell airt", "Kelenhegyi út": "kelen hedge ee oot", "Zsolnay": "zhol noy",
            "Rudas": "roo dosh", "Ottomans": "otto mans", "Art Nouveau": "ar noo voh", "Budapest": "boo da pesht",
            "glass-roofed": "glass roofed", "thirty-five": "thirty five", "twenty-one": "twenty one"},
"sources": [
 EP, CUFF, WLB,
 ("Gellért gyógyfürdő, official site (closed from 1 October 2025; expected to reopen in 2028)", "https://www.gellertfurdo.hu/en"),
 ("Time Out, One of Budapest's most iconic thermal baths is closing for renovations until 2028 (1 Oct 2025: art nouveau, Zsolnay tiling, first opened 1918; the hotel closed since November 2021; Széchenyi, Rudas and Lukács remain open)", "https://www.timeout.com/news/one-of-budapests-most-iconic-thermal-baths-is-closing-for-renovations-until-2028-100125"),
 ("Wikipedia, Gellért Baths (built 1912-18, Secession; healing waters recorded from the 13th century; used by the Turks in the 16th-17th centuries; 'Sárosfürdő', the muddy bath; glass-roofed main hall; wave pool 1927; water 35-40 C; part of the Hotel Gellért)", "https://en.wikipedia.org/wiki/Gell%C3%A9rt_Baths"),
 ("We Love Budapest, Faces behind the places: Szent Gellért (a hike up the hill can start near the Gellért Bath)", "https://welovebudapest.com/en/article/2016/03/25/faces-behind-the-places-in-budapest-szent-gellert/"),
 ("Explore Parts Unknown, Bourdain's field notes: Budapest (Zsigmond shot The Deer Hunter, Close Encounters of the Third Kind, McCabe & Mrs. Miller)", "https://explorepartsunknown.com/budapest/bourdains-field-notes-budapest/"),
 ("Nominatim/OSM: Szent Gellért Gyógyfürdő és Uszoda, Kelenhegyi út 4 (47.483816, 19.050953), used as the pin", "https://www.openstreetmap.org/search?query=Gell%C3%A9rt%20gy%C3%B3gyf%C3%BCrd%C5%91"),
],
"notes": "The 'taking the waters' line uses the off-the-cuff wording. The 'wedding cakes' line in the rush transcript reads 'Baroque, elaborately wedding cakes, built atop mineral rich hot springs gurgling from the earth. None more storied than the Geller (ph)'; the script quotes only 'elaborate wedding cakes' and 'none more storied than the Gellért', and makes 'elaborately' 'elaborate'. Recheck against the broadcast if you can. Zsigmond's 'everybody could afford basically, it was cheap' is partly inaudible in the transcript; the script paraphrases it. 'Age 21', the ruins of 1945 and skipping lunch are Zsigmond's own words in the episode. 'Since the Middle Ages': Wikipedia records healing waters here from the 13th century and a medieval hospital on the site. 'The doors': the hotel shares the building but has been closed since November 2021. The Rudas is at the Buda end of Elisabeth Bridge, roughly 1.2 km north along the river; check the walking time. Thirty-five to forty degrees is the water in the thermal pools, per Wikipedia.",
},
]
