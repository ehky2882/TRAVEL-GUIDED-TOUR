"""Budapest city guide: 31 single-stop scripts in the Architecture Hunter mould (Stay, Dine, Drink,
Shop, Visit, Observe), written as a local's guide. Places Bourdain visited in Budapest are excluded.
Clean text is authored here; `python3 build.py tours_budapest` writes the .md / .txt files into
drafts/budapest-city-guide/ and derives the TTS-safe versions."""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "budapest-city-guide")

# Shared pronunciations. Hungarian stress is always on the first syllable; respellings aim at that.
HU = {
    "Budapest": "boodapesht", "Budapest's": "boodapesht's", "Pest": "pesht", "Buda": "booda",
    "utca": "ootsa", "Zsolnay": "zholnoy", "Pécs": "paych", "Lechner": "lekner", "Ödön": "urdurn",
    "Miksa Róth": "meeksha roht", "Andrássy": "ondrahshi", "Danube": "danube", "Kodály": "kodye",
    "Bartók": "bartok", "Árkay": "arkoy", "Aladár": "oladar", "Bertalan": "bertolon",
    "Makovecz": "makovets", "Imre": "imreh", "Kós": "kohsh", "Károly": "karoy",
    "Casino Mocca": "casino mocka", "Keleti": "keleti", "Astoria": "astoria",
    "Sisi": "sissy", "Erzsébet": "erzhaybet",
}

def R(**extra):
    d = dict(HU)
    d.update(extra)
    # Drop entries that only lower-case an English-readable proper noun: they change nothing a voice says.
    return {k: v for k, v in d.items() if k.lower() != v.lower()}

OSM = lambda q: ("Nominatim/OpenStreetMap search used for the coordinate", "https://www.openstreetmap.org/search?query=" + q.replace(" ", "%20"))

TOURS = [
# ----------------------------------------------------------------- STAY
{
"slug": "budapest_01_brody_house",
"title": "Brody House",
"subtitle": "Stay · Bródy Sándor utca, Palace District",
"address": "Bródy Sándor utca 10, 1088 Budapest",
"coord": "47.492327, 19.063142",
"body": """\
There's no lift in this building, and no reception you'd recognise. That's rather the point.

Bródy Sándor utca, in the Palace District, behind the National Museum. Find number ten, a tall belle-époque front from 1896. Stand back on the opposite pavement and look up at the carving: flowers, and the faces of small cherubs, still there under the soot.

That facade has had a hard century. Two world wars, the revolution of 1956, and forty years of communist-era neglect all left their marks on it, and you can still read the damage if you look closely. Next door, at number eight, Hungary's parliament once met, before the great building on the Danube was finished. This street was meant to be grand.

In 2009 two friends, William Clothier and Peter Grundberg, turned the place into a small hotel. They'd been living here already, sharing the palace with artists and hosting salons and long dinners, and the hotel grew out of that habit. The name comes from the street, and the street takes its name from the writer Sándor Bródy.

Inside, you climb a wrought-iron staircase lit by stained glass. Each of the eleven rooms was designed by a different artist or curator, and most of them have no television. The reception desk is built from mismatched scrap wood. There's an honesty bar, unmanned, pouring red wine from Etyek, just outside the city. The Wi-Fi card asks you, gently, to "try to ignore work if you can."

[beat]

What I like about it is that nobody here tried to make the building look new. They let the old palace stay a bit worn, filled it with art, and simply moved in.

If you've a few minutes, cross over to the gardens of the National Museum, just behind you. Turn round at the gate and you'll get the best view of this whole row of palaces, the one the district was named for.
""",
"respell": R(**{"Brody": "brody", "Bródy": "brody", "Sándor": "shahndor", "Clothier": "clothier",
                "Grundberg": "grundberg", "Etyek": "etyek", "Wi-Fi": "wifi", "belle-époque": "bell epock"}),
"sources": [
 ("We Love Budapest, Guest experience: Brody House (Feb 2015: 1896 building, carved facade, damage, founders, 2009 opening, eleven artist-designed rooms, scrap-wood desk, honesty bar, Etyek wine, Wi-Fi card, Parliament met next door, overlooks museum gardens)", "https://welovebudapest.com/en/article/2015/02/18/guest-experience-brody-house"),
 ("Afar, Brody House (former artists' residence; named for the author Sándor Bródy)", "https://www.afar.com/places/brody-house-budapest"),
 OSM("Brody House Budapest"),
],
"notes": "brodyhouse.com returned 503 on every attempt, so the venue's own copy could not be read; facts come from We Love Budapest (2015, flagged as possibly dated) and Afar. Afar says the name honours Sándor Bródy; the street is Bródy Sándor utca, so the script says the name comes from the street, which comes from the writer. Room count: Afar reader review says 8, WLB and Afar's own text say 11; eleven used. 'Next door, at number eight, Hungary's parliament once met' rests on WLB's 'the neighbouring building'; the old House of Representatives is at Bródy Sándor utca 8 (now the Italian Cultural Institute). The script does not name the institute, which was not read. No claim is made about prime-ministerial use.",
},
{
"slug": "budapest_02_hotel_rum",
"title": "Hotel Rum Budapest",
"subtitle": "Stay · Királyi Pál utca, Belváros",
"address": "Királyi Pál utca 4, 1053 Budapest",
"coord": "47.490415, 19.059137",
"body": """\
Some of the best hotels in this city are hiding in plain sight, behind ordinary front doors on narrow streets. This is one of them.

Királyi Pál utca, a quiet cobbled lane just off Egyetem tér, the University Square, in the old inner city on the Pest side. Number four. Look for the big wooden doors, and the lightboxes studded with bulbs on either side. That's the whole of the sign, more or less.

Behind the doors is a Pest townhouse of seven floors, and its heart is a stone spiral staircase that climbs right through the building. The house is protected as heritage, which is why there's no step-free access, and why the stair stays as it is. Forty rooms are fitted in around it, designed with Budapest's own designers and architects, part post-industrial and part antique.

What earns it a place in this guide, though, are the two restaurants at either end of the building. On the ground floor is Salt, run by the chef and co-owner Szilárd Tóth. It holds a Michelin star and a green star too, and it cooks a long tasting menu around foraged herbs and bread baked in the house. Seven floors up is Solid, the rooftop, with windows all the way round and a roof that opens when the weather's warm. Breakfast is served up there, which is reason enough to stay.

And here's the thing about the name. This hotel has a sister round the corner called Gin. Rum and Gin. Somebody in that family has a sense of humour.

[beat]

From the door, walk to the end of the lane and out into Egyetem tér. It's a small square with a long history, the university's old heart, and in the evening it's one of the gentler places to stand still in central Pest.
""",
"respell": R(**{"Királyi Pál": "keerahyi pahl", "Egyetem tér": "edjetem tayr", "Szilárd Tóth": "seelard toht",
                "Rum": "rum", "Solid": "solid"}),
"sources": [
 ("Hotel Rum Budapest, official site (design hotel, forty rooms, Budapest designers and architects, SOLID rooftop on the seventh floor with opening roof and breakfast, SALT with one Michelin and one Green Michelin Star, sister Hotel Gin)", "https://hotelrumbudapest.com/"),
 ("Mr & Mrs Smith, Hotel Rum Budapest (Pest townhouse, seven floors, stone spiral staircase, cobbled lane off Egyetem square, wooden doors and bulb-studded lightboxes, Salt run by chef and co-owner Szilárd Tóth, foraged herbs and home-baked bread)", "https://www.mrandmrssmith.com/luxury-hotels/hotel-rum-budapest"),
 OSM("Hotel Rum Királyi Pál utca 4 Budapest"),
],
"notes": "The building's age conflicts (Michelin search snippet: 19th-century; Mr & Mrs Smith: 1920s); the script says only 'a Pest townhouse'. Heritage status and the resulting lack of wheelchair access are from the Michelin hotel listing as summarised in search; the Michelin page itself returned an empty body when fetched, so the script phrases it as protected heritage with no step-free access, which Mr & Mrs Smith's stair description supports. 'Rum and Gin' is an observation, not a claim about how the hotels were named. 'The university's old heart' for Egyetem tér is a light characterisation (egyetem = university); no further history of the square is claimed.",
},
{
"slug": "budapest_03_gresham_palace",
"title": "Four Seasons Hotel Gresham Palace Budapest",
"subtitle": "Stay · Széchenyi István tér, at the Chain Bridge",
"address": "Széchenyi István tér 5-6, 1051 Budapest",
"coord": "47.499862, 19.048055",
"body": """\
An English insurance company built this, and it was named after a man who died in London in the fifteen hundreds.

Széchenyi István tér, the square at the Pest end of the Chain Bridge. Put the bridge behind you and look at the long Art Nouveau front facing the river. You're looking at the Gresham Palace, now a Four Seasons hotel.

The story starts in 1880, when the Gresham Life Assurance Company of London bought an older house on this spot. It took them more than twenty years to replace it. Two local architects, Zsigmond Quittner and József Vágó, designed the new building, construction began in 1904, and it was finished in 1906. It was an office block, with flats for senior staff, and it was named after Sir Thomas Gresham, the merchant who founded the Royal Exchange in the City of London.

On the ground floor was the Gresham café, where a circle of painters met so often they became known as the Gresham Circle. That's the life this building was made for. Pest money, London money and artists, all under one roof.

Then the century happened. After the Second World War the Red Army used it as a barracks. Under the communists it was split into flats and slowly fell apart. In 1990 the state handed it to the city, a first attempt to make a hotel collapsed after legal battles with the residents, and it wasn't until June 2004 that it reopened, restored, with its staircase, stained glass, mosaics and ironwork brought back.

[beat]

So when you look at that front, you're looking at about fifty years of glamour and about fifty years of damp. The restoration simply decided which half to remember.

Before you go, walk north along the river for five minutes, past the Academy of Sciences. A little before the Parliament, on the embankment, you'll find a row of iron shoes. That one deserves your time too.
""",
"respell": R(**{"Széchenyi István tér": "saychenyi ishtvahn tayr", "Zsigmond Quittner": "zhigmond kvitner",
                "József Vágó": "yohzhef vahgo", "Gresham": "gresham"}),
"sources": [
 ("Wikipedia, Gresham Palace (Nákó house site; Gresham Life Assurance bought it in 1880; Quittner and Vágó; built 1904–1906; named after Sir Thomas Gresham; office block with staff flats; Red Army barracks; flats under communism; 1990 handover; Oberoi withdrawal; restored staircase, stained glass, mosaics, ironwork; reopened June 2004)", "https://en.wikipedia.org/wiki/Gresham_Palace"),
 ("Hungarian Wikipedia, Gresham-palota (the ground-floor Gresham café and the Gresham circle of artists; nationalised after 1947; part of the Danube-bank World Heritage site)", "https://hu.wikipedia.org/wiki/Gresham-palota"),
 ("Wikipedia, Shoes on the Danube Bank (about 300 m south of Parliament; for the closing pointer)", "https://en.wikipedia.org/wiki/Shoes_on_the_Danube_Bank"),
 OSM("Four Seasons Gresham Palace Budapest"),
],
"notes": "Completion year conflicts: EN Wikipedia 1906 (opened 1907), HU Wikipedia 1907, Lonely Planet snippet 1907; script says finished in 1906. The architects: EN Wikipedia names Quittner and József Vágó; HU says Quittner and the Vágó brothers; script names only József Vágó. The famous peacock gates are deliberately NOT described: none of the primary pages that could be read (fourseasons.com and Lonely Planet returned 403) mention them. Thomas Gresham died in 1579 (London); 'died in London in the fifteen hundreds' is safe. 'Fifty years of glamour, fifty of damp' is editorial, not a sourced figure. The Academy of Sciences sits on the same square's north side; the shoes are about 450 m north of the pin.",
},
# ----------------------------------------------------------------- DINE
{
"slug": "budapest_04_stand",
"title": "Stand Étterem",
"subtitle": "Dine · Székely Mihály utca, District VI",
"address": "Székely Mihály utca 2, 1061 Budapest",
"coord": "47.500265, 19.059497",
"body": """\
Nine months. That's how long this restaurant had been open when the Michelin inspectors gave it its first star.

Székely Mihály utca, a short side street in the sixth district, between the Great Synagogue and the Opera. Number two is on the corner. It's a calm frontage that doesn't shout, which suits what happens inside.

Stand opened in the summer of 2018. It belongs to two chefs, Szabina Szulló and Tamás Széll, who'd cooked together for years at Onyx, one of the city's earlier fine-dining rooms, and who both carried Hungary's colours at the Bocuse d'Or, the competition that is about as close as cooking gets to the Olympics. The first star came nine months after opening. The second came in November 2022.

What they set out to do sounds simple. Their own words are "simple, thoughtful dishes," built on Hungarian producers, Hungarian ingredients and the seasons. One reviewer put it neatly: "Hungarian flavours, redesigned." So the dishes your grandmother might have known, the paprika and the sour cream and the river fish, come back to the table lighter and sharper, and, in the restaurant's phrase, "without pomp and circumstance."

And here's what I find rather lovely about that. For decades, ambitious cooking in this city meant French cooking. Stand is part of a generation that decided the most interesting thing to do with all that technique was to turn it back on their own kitchen.

[beat]

You'll need a booking to eat here, and it's a special-occasion bill. If that's not tonight, the same couple run a bistro, Stand twenty-five, in the market hall on Hold utca, about fifteen minutes' walk west. Same ideas, smaller plates, and you can watch the market going on around you.
""",
"respell": R(**{"Székely Mihály": "saykay meehigh", "Szabina Szulló": "sobeena soollo", "Tamás Széll": "tamahsh sayl",
                "Onyx": "onyx", "Bocuse d'Or": "bokooz dor", "Stand25": "stand twenty five", "Hold": "hold",
                "Étterem": "ayterem"}),
"sources": [
 ("Stand, official site, About (first Michelin star nine months after opening; two stars from the Michelin Guide in November 2022; 'Egyszerű, átgondolt ételeket'; Hungarian producers and seasons; Bocuse d'Or)", "https://standrestaurant.hu/rolunk/"),
 ("Stand, official site, About in English ('comfortable and tranquil'; 'without pomp and circumstance')", "https://standrestaurant.hu/en/rolunk/"),
 ("We Love Budapest, Stand étterem (opened summer 2018; Szulló and Széll worked together at Onyx and competed at the Bocuse d'Or; Stand25 bistro at the Downtown Market; 'Expect Hungarian flavours, redesigned')", "https://welovebudapest.com/en/venue/stand-etterem-1"),
 OSM("Stand Székely Mihály utca Budapest"),
],
"notes": "'Simple, thoughtful dishes' translates the Hungarian About page. No specific dish names were found in any read source, so the script names only broad Hungarian ingredients as a framing, not as menu items. Location wording 'between the Great Synagogue and the Opera' is geography, not a source claim; both are within a few hundred metres. Michelin's own page returned an empty body, so the 2026 star status is not re-confirmed; the script says 'the second came in November 2022', which is the restaurant's own statement. Stand25 is in the Belvárosi Piac (Downtown Market) at Hold utca 13, about 1.2 km west.",
},
{
"slug": "budapest_05_kispiac",
"title": "Kispiac Bisztró",
"subtitle": "Dine · Hold utca, by the Downtown Market",
"address": "Hold utca 13, 1054 Budapest",
"coord": "47.504717, 19.052632",
"body": """\
The name means "little market," and the menu depends on what the chef carried back from the big one next door.

Hold utca, in the fifth district, just behind Szabadság tér, Liberty Square. The large hall beside you is the Downtown Market. The small bistro tucked into its flank is Kispiac. If it's lunchtime you'll probably see a queue, and you'll smell it before you see it.

Inside there are about half a dozen tables, squeezed in next to an open kitchen. Behind the counter, meat is roasting where everyone can watch. This is not a light lunch. One guide calls the cooking "always meat-heavy," and they're being polite.

The thing to order first comes in small jars. Spreads and dips: a spiced blue-cheese cream, a foie gras pâté, a game pâté, a goat's cheese dip, all with bread. Then the pickles, which come straight from the market stalls a few metres away, and which you'll need, because after that comes the meat. The menu changes with whatever was good in the hall that morning.

What makes it special isn't cleverness. It's proximity. The market is the larder, the kitchen is in the room, and the whole thing, as one writer put it, "almost feels as if you are dining at somebody's kitchen table."

[beat]

Book if you can, because the room is tiny. And before you leave Hold utca, walk a few doors along to number four. That green-and-yellow tiled roof is the old Postal Savings Bank, by Ödön Lechner. Look for the beehives.
""",
"respell": R(**{"Kispiac": "kishpeeots", "Hold": "hold", "Szabadság tér": "sobodshahg tayr", "foie gras": "fwah grah",
                "pâté": "pattay", "Bisztró": "bistro"}),
"sources": [
 ("Frommer's, Kispiac Bisztró (fifth district behind Szabadság tér, next to the Hold Street Market; half-dozen tables by the open kitchen; meat roasting in view; menu follows the market; 'always meat-heavy'; jars of spiced blue-cheese spread, foie gras pâté, game pâté, goat cheese dip; pickles from the market; reservations essential; 'dining at somebody's kitchen table')", "https://www.frommers.com/destinations/budapest/restaurants/kispiac-bisztro"),
 ("Wikipedia, Hungarian Postal Savings Bank (Lechner; Zsolnay; ceramic beehives on the green patterned roof; Hold utca 4)", "https://en.wikipedia.org/wiki/Hungarian_Postal_Savings_Bank"),
 OSM("Kispiac Bisztró Hold utca 13 Budapest"),
],
"notes": "The venue's own site (kispiac.eu) did not resolve and Fodor's returned 403, so Frommer's is the single primary read; its prices are not used because they may be dated. 'Kispiac' = small market (kis + piac), plain Hungarian. Frommer's calls the hall 'Hold Street Market'; OSM names it Belvárosi Piac (Downtown Market); script uses 'Downtown Market'. The queue is a soft 'probably'. The Postal Savings Bank at Hold utca 4 is about 50 m away.",
},
{
"slug": "budapest_06_rosenstein",
"title": "Rosenstein Vendéglő",
"subtitle": "Dine · Mosonyi utca, by Keleti station",
"address": "Mosonyi utca 3, 1087 Budapest",
"coord": "47.498376, 19.082371",
"body": """\
"Not a restaurant, but a vendéglő." That's how the man who founded this place describes it, and the difference matters.

Mosonyi utca, a plain side street a few minutes from Keleti, the great eastern railway station. Number three. There's nothing grand about the street, and nothing grand about the front, either. That's your first clue.

A vendéglő is the Hungarian word for a family eating house, somewhere between an inn and a dining room, where the owners are in the room. Tibor Rosenstein had cooked at another Budapest restaurant from 1980. Around 1990 he started a small food bar in a corner of a chimney-cake shop on this street. He bought the flats on the ground floor one by one, knocked through, and in 1996 opened the restaurant with his family's name over the door. This year it turned thirty.

It's still a family affair. His son Robi runs it now. Robi's wife Timi makes the cakes. Tibor's wife Judit has long looked after the front of house. Over two floors and several rooms, they cook Hungarian-Jewish food: roast goose leg with braised cabbage and prunes, and sólet, the slow-baked bean dish that Jewish Budapest made its own. Some days of the week have long been known for a particular dish, the kind of thing regulars plan their week around.

[beat]

Here's what I'd say about it. This city is full of new restaurants with a story to tell. Rosenstein doesn't need one. It's been quietly feeding the neighbourhood, and a fair few famous visitors, since the days when the country was still learning what a private restaurant was.

When you leave, walk to the end of the street and turn towards Keleti. Stand in front of the station and look up at the arched glass and iron front. If you've arrived in Budapest by train, this is where your journey ends, or begins.
""",
"respell": R(**{"Rosenstein": "rosenstine", "Vendéglő": "vendayglur", "vendéglő": "vendayglur", "Mosonyi": "moshonyi",
                "Tibor": "tibor", "Robi": "robby", "Timi": "timmy", "Judit": "yoodit", "sólet": "shohlet"}),
"sources": [
 ("HVG, Harminc éve ülünk elégedetten Rosensteinék asztalánál (May 2026, Hungarian: Tibor at Kispipa from 1980; Kürtös Ételbár around 1990 in a chimney-cake shop; bought the ground-floor flats; opened 1996; thirtieth anniversary; son Robi runs it; quote 'nem étterem, hanem vendéglő'; weekday dishes)", "https://hvg.hu/360/20260517_rosenstein-vendeglo-evfordulo"),
 ("Time Out Budapest, Rosenstein (near Keleti; goose leg with braised cabbage and prunes; cholent; family roles including Judit front of house and Timi on pastry)", "https://www.timeout.com/budapest/restaurants/rosenstein"),
 ("We Love Budapest, Rosenstein (rooms over two floors; long wine list)", "https://welovebudapest.com/en/venue/rosenstein-2"),
 OSM("Rosenstein Mosonyi utca 3 Budapest"),
],
"notes": "The venue's own site served only a bot-verification page. The founding quote is translated from HVG. The 1984 founding date in one French listing is treated as an outlier. HVG's specific weekday dishes (szalontüdő on Tuesdays, pacal on Thursdays) are summarised rather than named, to avoid offal names a listener may not want explained. 'Sólet' (cholent) is described as Jewish Budapest's dish, a fair cultural framing. Celebrity names conflict between sources and are not named; 'a fair few famous visitors' covers it. 'Since the year the country was still learning what a private restaurant was' refers to the 1990 start of the food bar, just after the change of system; it is framing, not a sourced claim. Keleti station's facade is common knowledge; no detail beyond 'arched glass and iron' is claimed.",
},
{
"slug": "budapest_07_mazel_tov",
"title": "Mazel Tov",
"subtitle": "Dine · Akácfa utca, the old Jewish Quarter",
"address": "Akácfa utca 47, 1073 Budapest",
"coord": "47.500231, 19.065616",
"body": """\
From the street, you'd never guess there's a garden in there.

Akácfa utca, in the seventh district, the heart of the old Pest Jewish Quarter. Number forty-seven. Look for the open gateway in an ordinary run of apartment fronts. Go on, step through it.

This is how so much of the seventh district works. The street front is a wall of nineteenth-century tenement blocks. Behind each one is a courtyard, and behind some of those, the old workshops and yards that the neighbourhood used to run on. For years a lot of that space sat empty. Then, from the early two-thousands, people started filling it with bars, gardens and restaurants, and the quarter's back rooms became its front rooms.

Mazel Tov has been here since 2014, in a garden space that's flooded with light in the daytime and turns into one of the busier rooms in the city by night. The kitchen calls itself New Jewish: shakshuka, falafel and hummus are the dishes everyone knows it for. But have a look at the chef's specials too. The Mazel Tov sólet comes with chickpeas, barley, white beans, beef neck and smoked goose breast, a Budapest Jewish classic given a Middle Eastern accent.

There's music, too. Live sets and DJs in the garden, and on Wednesday nights a jam session.

[beat]

Here's what I think is worth noticing. The name is a toast, congratulations, good luck. And that's rather what this courtyard is: a neighbourhood that had a very hard twentieth century, raising a glass in its own back garden.

From the gate, head south-west through the quarter towards Kazinczy utca. Five minutes or so, and you'll find Szimpla Kert, the bar that started all this.
""",
"respell": R(**{"Akácfa": "akahtsfa", "Mazel Tov": "mazzle tov", "sólet": "shohlet", "shakshuka": "shak shooka",
                "Király": "keerahy", "Kazinczy": "kozintsi", "Szimpla Kert": "simpla kert"}),
"sources": [
 ("Mazel Tov, official site in English (since 2014; heart of the old Pest Jewish Quarter; garden bathed in light by day; New Jewish Kitchen; shakshuka, falafel, hummus; live music, DJs, Wednesday Off the Record jam sessions)", "https://mazeltov.hu/en"),
 ("Mazel Tov, Chef's Offer (Mazel Tov Sólet: chickpeas, barley, white beans, beef neck, smoked goose breast, Israeli egg)", "https://mazeltov.hu/chefs-offer"),
 ("Wikipedia, Szimpla Kert (ruin bar pioneer, 2002; closing pointer)", "https://en.wikipedia.org/wiki/Szimpla_Kert"),
 OSM("Mazel Tov Akácfa utca 47 Budapest"),
],
"notes": "The commonly repeated 'glass-roofed ruin building' description is deliberately NOT used: none of the read sources state it. The general account of District VII courtyards filling with bars from the early 2000s rests on Szimpla Kert's 2002 founding as the first ruin pub (Wikipedia); it is framed generally. 'Mazel tov' as a congratulation is common usage. Route to Szimpla is approximate; the two pins are about 400 m apart.",
},
# ----------------------------------------------------------------- DRINK
{
"slug": "budapest_08_szimpla_kert",
"title": "Szimpla Kert",
"subtitle": "Drink · Kazinczy utca, District VII",
"address": "Kazinczy utca 14, 1075 Budapest",
"coord": "47.496930, 19.063314",
"body": """\
This building was due to be demolished. A bar saved it, and in doing so it gave the city a whole new kind of place.

Kazinczy utca, number fourteen, in the seventh district. A tired-looking two-storey front, usually with a crowd at the door. The name means "simple garden," and the garden is through the arch.

Here's how it happened. Szimpla opened in 2002, a few blocks from here. In 2004 this building, old homes and a former stove factory, was falling apart and waiting for the wrecking ball. Four people took it on and moved the bar in. Its first name was Szimpla Kertmozi, the open-air cinema, because the courtyard was big enough to show films in.

What they did was very simple, in the best sense. They didn't renovate. They filled the broken rooms with salvaged furniture and odd objects, strung lights across the yard and opened the doors. People called it a romkocsma, a ruin pub, and it's usually described as the first in Budapest. Today it holds about six hundred people, and on a busy night thousands come through.

[beat]

And here's why I'd send an architect here. For forty years after the war, much of this quarter was simply left to decay. Szimpla showed that a broken building didn't have to be fixed or flattened. It could just be used. Half the district followed, and a lot of old houses that might have gone are still standing because of it.

Come back in daylight, too, when the market stalls are out and you can actually see the rooms. Then walk west along Kazinczy towards the Rumbach Street Synagogue, about five minutes away, to see a very different kind of rescue.
""",
"respell": R(**{"Kazinczy": "kozintsi", "Szimpla Kert": "simpla kert", "Szimpla": "simpla", "Kertmozi": "kertmozi",
                "romkocsma": "romkochma", "Rumbach": "roombahk"}),
"sources": [
 ("Wikipedia, Szimpla Kert (ruin bar; 'Simple Garden'; opened 2002 a few blocks away; 2004 move into the dilapidated building of homes and a stove factory slated for demolition; four owners; first named Szimpla Kertmozi for its open-air cinema; capacity 600, around 5,000 visitors a night; farmers' market)", "https://en.wikipedia.org/wiki/Szimpla_Kert"),
 ("Szimpla Kert, official site and info page (programme, drinks and design shop; no history text)", "https://szimpla.hu/info.html"),
 OSM("Szimpla Kert Budapest"),
],
"notes": "Founders' names were not found and are not given. The farmers' market day is not stated in the sources read, so the closing says 'when the market stalls are out' and does not name a day. 'Thousands come through' softens Wikipedia's 'about 5,000 visitors a night'. The decay of the quarter after the war is general framing (Hungarian Conservative on the area's neglect after WWII, read for Kelet, is a different district; this line is kept general). The Trabant often photographed here is not mentioned: only a photo caption supports it. The Rumbach synagogue is about 340 m west.",
},
{
"slug": "budapest_09_boutiq_bar",
"title": "Boutiq'Bar",
"subtitle": "Drink · Paulay Ede utca, off Andrássy út",
"address": "Paulay Ede utca 5, 1061 Budapest",
"coord": "47.499497, 19.056053",
"body": """\
Ask a Budapest bartender where the city's cocktail scene began, and there's a good chance they'll send you here.

Paulay Ede utca, a few steps off Andrássy út, the city's grand boulevard. Number five. There's no big sign to speak of, and no window display. It's a small, dark, red room, and it calls itself a neo-speakeasy, which is a polite way of saying you might walk past it twice.

It opened in September 2009. The founders, Zoltán Nagy and Lilla Kocsis, wanted to bring serious, London-style bartending home. Nagy had worked behind the bar at Lab, in Soho. The place started out under another name, Mini Bar, and found its identity as it went along. Within a few years it was on the World's Fifty Best Bars list, and in 2025 it turned sixteen. In bar years, that's ancient.

The menu changes every spring, but two drinks give you the idea. The Peppe Garibaldi is made with Unicum, Hungary's dark, bitter herbal liqueur, in its orange version, with vermouth and orange juice. And there's one called the Budapest Barbeque, gin with lime, maple, cranberry and peach. Some drinks are set on fire, so keep your sleeves clear.

[beat]

What I like is that this bar doesn't dress up as Budapest. No goulash on the walls, no folk costume. It just does what it does very well, and lets the Unicum do the talking.

When you come out, walk the few steps up to Andrássy út and head away from the river. Within a few minutes you'll reach the Opera House. At night, with the lamps lit, it's the best walk home in the city.
""",
"respell": R(**{"Paulay Ede": "powlay edeh", "Boutiq'Bar": "bootique bar", "Zoltán Nagy": "zoltahn nodj",
                "Lilla Kocsis": "lilla kochish", "Unicum": "oonicoom", "Peppe Garibaldi": "peppy garibaldi",
                "Barbeque": "barbecue", }),
"sources": [
 ("The World's 50 Best / the50.com, Boutiq Bar (formerly Mini Bar; founded by Zoltán Nagy, the bartender behind LAB in Soho; minimally decorated; on past World's 50 Best Bars lists)", "https://www.the50.com/discovery/Establishments/Hungary/Budapest/Boutiq-Bar.html"),
 ("Time Out Budapest, best cocktail bars (Boutiq'Bar: founders Zoltán Nagy and Lilla Kocsis, 2009, turned sixteen in September 2025; Peppe Garibaldi with Unicum Orange bitter, Moena vermouth and orange juice; Budapest Barbeque; signature menu changes each spring)", "https://www.timeout.com/budapest/bars/best-cocktail-bars-in-budapest"),
 ("In Your Pocket, Boutiq Bar (opened September 2009; small, dark red room a few steps off Andrássy út; 'neo-speakeasy'; drinks set on fire)", "https://www.inyourpocket.com/Boutiq-Bar_124348v"),
 OSM("Boutiq'Bar Paulay Ede utca 5 Budapest"),
],
"notes": "boutiqbar.hu returned 503 and Falstaff 403. 'Nagy had worked behind the bar at Lab, in Soho' simplifies the50's 'the bartender behind London's LAB, Soho'. Time Out spells the drink 'Budapest Barbeque'. 'Unicum, Hungary's dark, bitter herbal liqueur' is common knowledge. The Opera House is on Andrássy út, roughly 400 m north-east of the bar.",
},
{
"slug": "budapest_10_kelet",
"title": "Kelet Kávézó és Galéria",
"subtitle": "Drink · Bartók Béla út, Buda",
"address": "Bartók Béla út 29, 1114 Budapest",
"coord": "47.479785, 19.050972",
"body": """\
"Kelet" means East. The name is a joke, and the punchline is directly across the road.

Bartók Béla út, on the Buda side, a few minutes' walk from the Liberty Bridge. Number twenty-nine. Look for the terrace tables on the pavement and the windows full of books. Now turn round and look at the other side of the street.

Over there is the Hadik café, which, in the years before the Second World War, was a haunt of the writers around Nyugat, the great literary magazine of the age. Nyugat means West. So when this café opened in 2014, facing it, it called itself East. Two literary cafés looking at each other across a tramline, like old rivals.

Step inside and the walls are lined with books, between five and six thousand of them, and the whole lot is a swap. You bring one, you take one, nobody checks. The coffee comes from Casino Mocca, a Budapest roaster. The hot chocolate is from Tibor Szántó, one of the city's serious chocolate makers. And the food is a bit of a surprise: alongside the toasted sandwiches, the kitchen does an egg curry masala and a smoked catfish platter, which is about as East as Budapest gets.

[beat]

What I love about this stretch of Bartók Béla út is that it's waking up again. After the war, much of it was left half-used for more than fifty years. Now it's a street of cafés, galleries and bookshops, and Kelet is one of the places that made the case for it.

Have your coffee, then cross the road and look at the Hadik for yourself. Then walk down towards the river, and you'll come out at the foot of the Liberty Bridge, with the old covered market hall waiting on the other side.
""",
"respell": R(**{"Kelet": "kelet", "Kávézó és Galéria": "kahvayzoh aysh gollayria", "Bartók Béla út": "bartok bayla oot",
                "Hadik": "hoddik", "Nyugat": "nyoogot", "Tibor Szántó": "tibor sahntoh"}),
"sources": [
 ("Hungarian Conservative, Kelet Café & Gallery (2023: born in 2014; named East because it faces the Hadik, haunt of the Nyugat writers; book-lined interior; book swap; pavement terrace; area largely unused for over half a century after WWII)", "https://www.hungarianconservative.com/articles/culture_society/kelet-cafe-gallery_bartok-bela-road_budapest_history_art_culture/"),
 ("We Love Budapest, Kelet Cafe and Gallery (updated Nov 2023: 5,000–6,000 books in a self-service exchange; Casino Mocca coffee; Tibor Szántó chocolate; egg curry masala; smoked catfish)", "https://welovebudapest.com/en/venue/kelet-cafe-and-gallery"),
 OSM("Kelet Kávézó Budapest"),
],
"notes": "The venue's own site returned 503. Current opening is supported only by 2023 sources and undated listings; check before recording. 'Nyugat means West' is plain Hungarian. 'Before the Second World War' for the Hadik's Nyugat era is a safe simplification (Nyugat ran 1908–1941). Liberty Bridge and the Central Market Hall at its Pest end are geography; the Central Market Hall is already a catalogue pin, which is fine for a pointer.",
},
{
"slug": "budapest_11_fekete",
"title": "FEKETE",
"subtitle": "Drink · Múzeum körút, near Astoria",
"address": "Múzeum körút 5, 1053 Budapest",
"coord": "47.493489, 19.059953",
"body": """\
It started in a room of eleven square metres. You could just about lie down in it, if you didn't mind the espresso machine.

Múzeum körút, the stretch of the Small Ring Road between Astoria and Kálvin tér. Number five. Look for the arched entrance into the building's courtyard. Walk through, and you'll find Fekete, which simply means "black," as in black coffee.

The first Fekete opened in 2013, a tiny espresso bar with a few tables looking out over the traffic on the boulevard. Two years later the owners took the courtyard as well, and turned it into a proper brew-and-food bar. The founder, András Gerzsenyi, is a coffee obsessive in the best sense: the team cups the beans themselves, and they publish an English-language coffee magazine called Standart, which is read in cafés a long way from here.

So order something that shows off the beans. The shakerato, espresso shaken over ice. Or an espresso tonic, which sounds odd and works. And if you're hungry, the salmon brioche has a following of its own.

[beat]

But the real reason I'd send you here is the courtyard itself. Pest is built in blocks like this one: a stern, grand front on the street, and behind it a yard ringed with open walkways, where the flats look in on each other. For most of the twentieth century those yards were just for drying laundry and arguing with the neighbours. Sitting in one with a good coffee, you see how pleasant they could always have been.

When you've finished, walk south along Múzeum körút. In a couple of minutes you'll reach the National Museum and its garden. Bródy Sándor utca runs along the garden's far side, and at number ten there's a palace that's become a very unusual hotel.
""",
"respell": R(**{"FEKETE": "fekete", "Fekete": "fekete", "Múzeum körút": "moozayoom kuhroot", "Kálvin tér": "kahlvin tayr",
                "András Gerzsenyi": "ahndrahsh gerzhenyi", "Standart": "standart", "shakerato": "shakerahto",
                "Bródy Sándor": "brody shahndor"}),
"sources": [
 ("FEKETE, official site (Hungarian: first opened 2013 as an 11 m² espresso bar; the brew&food bar in the courtyard two years later; beans cupped in-house; publishes STANDART magazine)", "https://feketekv.hu/"),
 ("We Love Budapest, The many faces of Fekete (2019: launched 2013 overlooking the Small Boulevard; moved into the courtyard; owner András Gerzsenyi; shakerato, espresso tonic; salmon brioche)", "https://welovebudapest.com/en/article/2019/07/31/the-many-faces-of-fekete-budapest-s-versatile-specialty-cafe/"),
 OSM("Fekete Múzeum körút 5 Budapest"),
],
"notes": "Fekete = black (plain Hungarian). The drink names come from a 2019 menu; the menu may have changed, so they are offered as suggestions. The description of the Pest courtyard type (open access walkways, 'gangs') is general architectural framing, not a claim about this building's date. The National Museum's garden is on Múzeum körút; Bródy Sándor utca runs along its north side; Brody House is about 200 m away.",
},
# ----------------------------------------------------------------- SHOP
{
"slug": "budapest_12_printa",
"title": "Printa",
"subtitle": "Shop · Rumbach Sebestyén utca, District VII",
"address": "Rumbach Sebestyén utca 10, 1075 Budapest",
"coord": "47.497503, 19.058753",
"body": """\
When the woman who started this shop moved to the neighbourhood, she called it "dark and run-down." She stayed anyway, because of the buildings.

Rumbach Sebestyén utca, in the seventh district. Number ten, a ground-floor shop with big windows. Diagonally across the street is the Rumbach synagogue, with its striped towers. Keep it in view, because it's part of the story.

Zita Majoros came to District Seven in 1999. In those days this was a quarter of empty shops and peeling facades, and she was drawn to it for the architecture rather than in spite of it. After an earlier project in 2006, she opened Printa here in 2009. It was one of the first shops in the city to call itself eco-friendly, and it's several things at once: a design shop, a gallery, a café, and a working screen-printing studio.

Have a look at what's on the shelves. A label called Hétker, which simply means "District Seven," prints the quarter's own buildings onto T-shirts, jumpers, cushions and canvas bags. There are prints of the neighbourhood's manhole covers, too, the ones stamped with the district's crest. In other words, the souvenir here is the street you're standing on.

[beat]

And that's the clever part. Printa spent years telling visitors that this ordinary, battered district was beautiful. In 2021, the synagogue across the road reopened after decades as a ruin. The neighbourhood caught up with the shop.

So when you come out, cross over and look properly at the synagogue's front: the stripes, the little domed towers, the tablets of Moses in the middle. Then look down at your feet for a manhole cover. You'll recognise it.
""",
"respell": R(**{"Rumbach Sebestyén": "roombahk shebeshtyayn", "Rumbach": "roombahk", "Zita Majoros": "zeeta moyorosh",
                "Hétker": "haytker", "Printa": "printa"}),
"sources": [
 ("We Love Budapest, New collection at Printa celebrates the Jewish Quarter (Jan 2022: founded 2009 by Zita Majoros after Bolt Műhely in 2006; she moved to District VII in 1999, 'dark and run-down', drawn to its architecture; Hétker T-shirts, sweaters, cushion covers and bags of District VII buildings; manhole covers with the municipal logo; diagonally opposite the reopened Rumbach synagogue)", "https://welovebudapest.com/en/article/2022/01/19/shopping-new-collection-at-cool-design-store-printa-celebrates-budapest-s-jewish-quarter/"),
 ("Time Out Budapest, best places to go shopping (Printa: boutique, café, gallery and screen-printing studio; eco-friendly; 2009)", "https://www.timeout.com/budapest/shopping/best-places-to-go-shopping-in-budapest"),
 ("Hungarian Wikipedia, Rumbach utcai zsinagóga (facade stripes, towers, tablets of Moses; handed over June 2021)", "https://hu.wikipedia.org/wiki/Rumbach_utcai_zsinag%C3%B3ga"),
 OSM("Printa Budapest"),
],
"notes": "printa.hu/en/pages/studio returned 404 and the Budapest Flow interview was behind a bot check. 'Hétker' is read as 'hetedik kerület' (seventh district) shortened; this is the plain reading of the label name, not a sourced statement. Address: WLB gives 10A, Time Out 10.",
},
{
"slug": "budapest_13_paloma",
"title": "Paloma",
"subtitle": "Shop · Kossuth Lajos utca, behind Astoria",
"address": "Kossuth Lajos utca 14-16, 1053 Budapest",
"coord": "47.494109, 19.057713",
"body": """\
The doorway is small. What's behind it isn't.

Kossuth Lajos utca, one of the busiest shopping streets in the centre, a couple of minutes' walk from Astoria. Find numbers fourteen to sixteen, and look for a modest door in the run of shopfronts. Go through. You'll come out in a wide courtyard with staircases and arched galleries rising on every side, as if you'd stepped from a traffic jam into an Italian palazzo.

This is the courtyard of the Wagner house, and since 2014 its ground-floor shop units have been given over to Paloma, a kind of design village. In 2023 it was relaunched as Paloma Artspace. The idea is simple: dozens of young Hungarian designers, each with a small showroom, all sharing one courtyard and one front door.

Have a wander and look at the names over the doors. Vadjutka makes fine metal jewellery. New Accent makes jewellery out of polished concrete, which is a very Budapest thing to do. Handrea makes bags, CQ Brand works in leather, and there's even a shop called Polka Dog for the city's well-dressed dogs. You'll usually find the designers themselves behind the counter.

[beat]

What I like about Paloma is that it uses the building exactly as it was meant to be used. These Pest courtyards were always little worlds of their own, with workshops, traders and families all looking onto the same yard. Paloma has simply filled it with makers again.

Before you leave, look for Auguszt, the confectioner that shares this courtyard. Then step back out onto Kossuth Lajos utca and turn right towards the river, and in five minutes you'll be at Semmelweis utca and the Röser passage, where there's another shop full of Hungarian design.
""",
"respell": R(**{"Kossuth Lajos": "koshoot loyosh", "Paloma": "paloma", "Wagner": "vahgner", "Vadjutka": "vodyootka",
                "Handrea": "handrea", "CQ Brand": "see queue brand", "Auguszt": "owgoost", "Semmelweis": "semmelvice", "Röser": "rurser",
                "palazzo": "palatso"}),
"sources": [
 ("We Love Budapest, Paloma Artspace újranyit (May 2023, Hungarian: opened 2014 in the street-level units of the Wagner-ház; relaunched 2023 as Paloma Artspace; named designers including vadjutka, Handrea, New Accent polished-concrete jewellery, CQ Brand leather, Polka Dog)", "http://welovebudapest.com/cikk/2023/05/12/shopping-paloma-artspace-ujranyit-divat-design"),
 ("Time Out Budapest, best places to go shopping (Paloma: hidden Italianate courtyard just behind Astoria; designers in micro-boutiques; Auguszt confectionery in the same courtyard)", "https://www.timeout.com/budapest/shopping/best-places-to-go-shopping-in-budapest"),
 OSM("Paloma Budapest"),
],
"notes": "The 'small doorway opening onto a wide courtyard with staircases and arched colonnades' description comes from a search-result snippet of a directory listing; Time Out's 'hidden Italianate courtyard' (read) supports the same picture. The Wagner house's architect and date were not found and are not given. Designer count varies (about 50 vs about 100); the script says 'dozens'. 'You'll usually find the designers themselves' is a soft framing of shared showrooms. Rododendron (Semmelweis utca 19) is about 150 m away.",
},
{
"slug": "budapest_14_massolit",
"title": "Massolit Books & Café",
"subtitle": "Shop · Nagy Diófa utca, the Jewish Quarter",
"address": "Nagy Diófa utca 30, 1072 Budapest",
"coord": "47.498547, 19.063953",
"body": """\
This bookshop is named after a fictional organisation of very bad writers. It takes a certain confidence to do that.

Nagy Diófa utca, number thirty, in the seventh district. A narrow street of tall old blocks. Look for the shop window stacked with English-language books, and the café tables inside.

The name comes from The Master and Margarita, Mikhail Bulgakov's great Soviet novel, the one in which the Devil arrives in Moscow. In the book, MASSOLIT is the official literary association, a bureaucracy of comfortable, mediocre writers who have rather lost sight of what literature is for. The Devil makes short work of its chairman in the very first chapter. So naming a bookshop after it is a wink to anyone who's read the novel.

Inside it's a café and a bookshop in one room. Most of the books are in English, new and second-hand, chosen for subjects that are hard to find elsewhere in this part of Europe. Look near the front for Hungarian novels in English translation. If you've been meaning to read some Hungarian literature, this is the place to start.

[beat]

And then go to the back. There's a little garden there, just a small patch of green behind the shop, and in the afternoon it catches the sun. In a district where almost every square metre is building, a quiet garden with a book in it is worth more than it sounds.

When you leave, turn left and walk a couple of minutes down to Kazinczy utca. The battered building with the crowd outside is Szimpla Kert. The two places are the same district's two moods: one for reading, one for anything but.
""",
"respell": R(**{"Nagy Diófa": "nodj deeohfa", "Massolit": "massoleet", "MASSOLIT": "massoleet",
                "Mikhail Bulgakov": "mikhail bulgahkov", "Margarita": "margarita", "Kazinczy": "kozintsi",
                "Szimpla Kert": "simpla kert"}),
"sources": [
 ("We Love Budapest, Massolit Books & Café (updated Nov 2023: name from the literary association in Bulgakov's The Master and Margarita; new and used foreign-language books on subjects hard to find in Eastern Europe; Hungarian novels in English at the front; garden at the back with afternoon sun; readings)", "https://welovebudapest.com/en/venue/massolit-books-cafe-1"),
 ("Time Out Budapest, best places to go shopping (Massolit: 'the literary bureaucracy' in the novel; terrace greenery)", "https://www.timeout.com/budapest/shopping/best-places-to-go-shopping-in-budapest"),
 OSM("Massolit Budapest"),
],
"notes": "Founding year and the Kraków sister shop were not found in any read source and are not mentioned. The plot details of The Master and Margarita (the Devil in Moscow; MASSOLIT's chairman Berlioz killed in chapter one) are from the novel itself, common knowledge. Szimpla Kert is about 185 m away.",
},
{
"slug": "budapest_15_rododendron",
"title": "Rododendron Art & Design Shop",
"subtitle": "Shop · Semmelweis utca, Röser passage",
"address": "Semmelweis utca 19, 1052 Budapest",
"coord": "47.495319, 19.057622",
"body": """\
If you want to take Budapest home without buying a fridge magnet, this is where I'd come.

Semmelweis utca, a short street between Deák tér and Astoria. Number nineteen is the Röser passage, an old covered way through the block. Step in off the street, and you'll find the shop window on your left, bright with prints and ceramics.

Rododendron began in the spring of 2008 as a little gallery over on Madách Imre út, and moved into this passage in 2010. Its owner and curator is Andrea Gál, and her rule is simple: the shop shows Hungarian makers, around a hundred of them, from jewellers to potters to printmakers. There's a sprinkling of things from abroad too, like the Israeli jewellery of Ayala Bar, but the heart of it is local.

The thing to look for is a series of prints called Grand Budapest. Gál made it with a young animator, Philip Cselényi, and it turns the city's big set pieces, the Parliament, the Gellért hotel, the Gresham Palace, Heroes' Square, into bright, flat illustrations. They come as prints and as postcards, and they're the best answer I know to the question of what to bring back.

[beat]

Here's what I like about it. Most souvenir shops sell you the city's image. This one sells you its people, the hundred or so designers and illustrators who are quietly making contemporary Budapest. The postcard just happens to be pretty, too.

When you step back out, turn towards Kossuth Lajos utca. Two minutes away, behind a small door at numbers fourteen to sixteen, is the courtyard of the Paloma designers. If you've got a taste for it now, that's your next stop.
""",
"respell": R(**{"Rododendron": "rhododendron", "Semmelweis": "semmelvice", "Röser": "rurser", "Deák tér": "dayahk tayr",
                "Madách Imre út": "modahch imreh oot", "Andrea Gál": "ondrea gahl", "Ayala Bar": "ayala bar",
                "Philip Cselényi": "philip chelaynyi", "Gellért": "gellayrt", "Kossuth Lajos": "koshoot loyosh",
                "Paloma": "paloma"}),
"sources": [
 ("Rododendron, official About page (founded spring 2008 as a small gallery on Madách Imre út; moved to Semmelweis utca in spring 2010; in the Röser udvar near Deák tér; over 120 Hungarian artists and designers; Ayala Bar jewellery)", "https://rododendronart.com/rolunk/"),
 ("We Love Budapest, Rododendron and the Grand Budapest series (Oct 2024: owner-curator Andrea Gál; around 100 local makers; Grand Budapest collaboration with animator Philip Cselényi featuring Parliament, Hotel Gellért, Gresham Palace and Heroes' Square)", "https://welovebudapest.com/en/article/2024/10/08/shopping-budapest-illustrations-souvenir-grand-budapest-rododendron-art-design-shop/"),
 OSM("Rododendron Budapest"),
],
"notes": "Maker count conflicts (120+ on the 2020-dated About page, about 100 in WLB 2024); 'around a hundred' used. 'Shop window on your left' is an orientation guess; verify on site before recording. 'A young animator' paraphrases WLB's 'animator, a student at Ringling College'. Paloma (Kossuth Lajos utca 14–16) is about 150 m away.",
},
{
"slug": "budapest_16_ecseri",
"title": "Ecseri Piac",
"subtitle": "Shop · Nagykőrösi út, south Pest",
"address": "Nagykőrösi út 156, 1194 Budapest",
"coord": "47.436048, 19.145890",
"body": """\
Time Out calls it Hungary's largest junkyard. They mean it kindly, and so do I.

Nagykőrösi út, far out in the south of Pest, in Kispest. You've probably come on the fifty-four or fifty-five bus from Boráros tér. In front of you is a big, fenced yard of low stalls and covered sheds, and, if it's a Saturday morning, a lot of people looking very carefully at very old things.

This is Ecseri, the city's great flea market. It isn't pretty, and it doesn't pretend to be. It's a place where the twentieth century comes to be sold off, one item at a time. Have a walk down the rows and see what turns up: old furniture, military uniforms, paintings, records, Austro-Hungarian lampshades, Soviet Army fur hats with the ear flaps, and stacks of Hungarian pop singles.

The serious dealers are here early, which is why, on Saturdays, the gates open at five in the morning, and why the first buses leave the city at a quarter past five. Weekends bring out the most stalls. And whatever you're quoted, you are expected to haggle. That's part of the deal, in every sense.

[beat]

For anyone who looks at buildings for a living, Ecseri is a strange kind of archive. The door handles, light fittings, tiles and fireplaces of apartments that were modernised or pulled down end up here. Walk the rows and you're walking through a hundred years of Budapest interiors, dismantled.

If you're out this far, it's worth carrying on. A short bus ride north-west, still in the nineteenth district, is the Wekerle estate, a garden city of the nineteen-tens, with its own extraordinary gates. You'll have spent the morning on the city's cast-offs. Spend the afternoon on one of its best ideas.
""",
"respell": R(**{"Ecseri Piac": "echeri peeots", "Ecseri": "echeri", "Nagykőrösi út": "nodjkurrurshi oot",
                "Kispest": "kishpesht", "Boráros tér": "borahrosh tayr", "Wekerle": "vekerleh",
                "Austro-Hungarian": "austro hungarian"}),
"sources": [
 ("Time Out Budapest, best places to go shopping (Ecseri: 'Hungary's largest junkyard' in south Pest; furniture, uniforms, paintings, vinyl, Austro-Hungarian lampshades, Soviet Army trapper hats, Hungarian pop 45s; haggling; buses 54 and 55 from Boráros tér; first buses 5:15 am; more vendors at weekends; Saturday 5:00–15:00)", "https://www.timeout.com/budapest/shopping/best-places-to-go-shopping-in-budapest"),
 OSM("Ecseri piac Budapest"),
],
"notes": "No Wikipedia article exists under any tried title and two other guides returned 403/404, so Time Out (dated 25 Nov 2026) is the single primary source; the market's history and move date are therefore NOT stated. The 'archive of interiors' passage is an editorial reading of what is sold (furniture, lampshades), with door handles, tiles and fireplaces offered as the kind of thing found, not as Time Out's list; soften on recording if wanted. OSM places the market in District XIX (Kispest); Wekerletelep is about 2.6 km north-west, also District XIX.",
},
# ----------------------------------------------------------------- VISIT
{
"slug": "budapest_17_postal_savings_bank",
"title": "Former Postal Savings Bank",
"subtitle": "Visit · Hold utca, Lipótváros",
"address": "Hold utca 4, 1054 Budapest",
"coord": "47.504343, 19.052301",
"body": """\
Look right up, past the windows, to the roofline. There are bees up there, and beehives, and they're there to teach you to save money.

Hold utca, in the fifth district, between Szabadság tér and the Downtown Market. Number four. Cross to the far pavement and step back as far as you can, because the best of this building is at the very top, and the street is narrow.

This was the Royal Postal Savings Bank, a state bank for ordinary people's savings, founded in 1886. The design competition was announced at the end of 1899, and the building went up in about a year. It opened in 1901. The architect was Ödön Lechner, the man who more or less invented a Hungarian style of architecture, out of folk embroidery, Eastern ornament and brand-new industrial ceramics.

Now have a look at the roof. The tiles are green and yellow, glazed, made by the Zsolnay works in Pécs. Along the ridge, there are ceramic dragons, and on the gable there are large ceramic beehives. The bees are on the facade too. A bee, for a savings bank, means thrift: small contributions, patiently stored. One writer noticed something odd about them, which is that from the pavement they look much bigger than they are. Lechner drew them for exactly this view.

[beat]

What's remarkable is where he put his best work. The site is awkward, and the street is tight, so he gave the most ornament to the part almost nobody looks at: the skyline. It's a building that rewards anyone who bothers to look up.

The building now houses the Hungarian State Treasury, so the inside isn't usually open. But if you walk round the corner to the end of Hold utca, you can catch the roof from a different angle, and there are more of Lechner's dragons to find.
""",
"respell": R(**{"Hold": "hold", "Szabadság tér": "sobodshahg tayr"}),
"sources": [
 ("Wikipedia, Hungarian Postal Savings Bank (founded 1 February 1886; head office by Ödön Lechner opened 1901; Zsolnay tiles; Hungarian folk motifs; large ceramic beehives atop the green patterned roof; now the Hungarian State Treasury)", "https://en.wikipedia.org/wiki/Hungarian_Postal_Savings_Bank"),
 ("We Love Budapest, The secret history of the Royal Postal Savings Bank (2021: tender announced late December 1899, built in about 12 months; green and yellow ceramic roof tiles and dragon ornaments; bees and hives; ornaments look bigger from the pavement than they are; Lechner's folk language of form; interior details by Miksa Róth)", "https://welovebudapest.com/en/article/2021/03/25/sights-culture-hidden-budapest-the-secret-history-of-the-royal-postal-savings-bank"),
 OSM("Hold utca 4 Budapest"),
],
"notes": "WLB says Gyula Berczik won the first round and that Lechner shared the commission with Sándor Baumgarten; the script credits Lechner, as Wikipedia does, and keeps the competition mention neutral. The bee-equals-thrift reading is supported by a guide quoted in search results ('bees symbolise frugality') and by the building's function; it is widely stated. 'The man who more or less invented a Hungarian style' is editorial framing of Lechner's stated aim (WLB). 'Lechner drew them for exactly this view' is inference from the WLB observation; soften if wanted. Interior access: neither source gives current hours; the script says 'isn't usually open'.",
},
{
"slug": "budapest_18_geological_institute",
"title": "Hungarian Geological Institute",
"subtitle": "Visit · Stefánia út, Zugló",
"address": "Stefánia út 14, 1143 Budapest",
"coord": "47.505481, 19.097587",
"body": """\
The roof is blue, and it's shaped like a crystal. For a building full of rocks, that seems only fair.

Stefánia út, a long, leafy avenue on the Pest side, east of the City Park. Number fourteen. Stand on the opposite pavement, as far back as the trees allow, and look up. You can't miss it.

This is the Geological Institute, built for an organisation founded in 1869 to map and study the ground under Hungary. The building was finished in 1899, and it was paid for by the state, with a great deal of help from a wealthy landowner and collector called Andor Semsey. The architect, again, was Ödön Lechner, the same man who did the Postal Savings Bank in the city centre a couple of years later.

Here he did something wonderfully literal. The roof is tiled in blue, and its peaks are meant to imitate the pyramids of mineral crystals, the shapes you'd see in a geode cracked open. At the very top there's a globe. And down on the walls, have a look at the ceramic details, made by the Zsolnay factory in Pécs, glazed so they catch the light even on a grey day.

[beat]

Here's the thing about Lechner. People sometimes call his buildings fantasy. But look again, and almost everything on this one is about what goes on inside. Crystals for geologists, the Earth on the top. It's ornament with a job to do.

Inside there's a museum, with minerals, the history of mining and some very old footprints. Its opening has been uncertain in recent years, so check before you plan to go in. Either way, walk along the avenue a little in each direction and look back. The roof changes shape as you move, which is rather the point of a crystal.
""",
"respell": R(**{"Stefánia út": "shtefahnia oot", "Andor Semsey": "ondor shemshay", "Zugló": "zooglo"}),
"sources": [
 ("Wikipedia, Geological Museum of Budapest (Lechner; Royal Hungarian Geological Institute founded 1869; completed 1899; state-funded largely through Andor Semsey; blue tiled roof imitates pyramids of mineral crystals, topped by a globe; Zsolnay majolica; exhibitions on minerals, mining, geology; prehistoric footprints)", "https://en.wikipedia.org/wiki/Geological_Museum_of_Budapest"),
 ("Hungarian Wikipedia, Magyar Állami Földtani Intézet (built 1898–1899 to Lechner's plans; Semsey donation; listed monument; 2021 and 2024 reports on renovation and the building's future)", "https://hu.wikipedia.org/wiki/Magyar_%C3%81llami_F%C3%B6ldtani_Int%C3%A9zet"),
 OSM("Stefánia út 14 Budapest"),
],
"notes": "The Atlas figures often said to carry the globe are NOT mentioned: no read source states them. 'A couple of years later' for the Postal Savings Bank: 1899 vs 1901. Museum opening status is unverified; the script tells listeners to check. 'East of the City Park' is approximate geography; Stefánia út runs south-east from the park's edge. 'Very old footprints' paraphrases 'prehistoric footprints'.",
},
{
"slug": "budapest_19_rumbach_synagogue",
"title": "Rumbach Street Synagogue",
"subtitle": "Visit · Rumbach Sebestyén utca, District VII",
"address": "Rumbach Sebestyén utca 11-13, 1075 Budapest",
"coord": "47.497871, 19.058890",
"body": """\
For forty years, this building had no use, then no roof. Now look at it.

Rumbach Sebestyén utca, in the seventh district. Stand on the opposite pavement, in front of the shops, and take in the whole front: stripes of red brick across a pale yellow wall, two slim towers with little domes, and in the middle, carved in stone, the two tablets of Moses.

It was designed by a young Viennese architect called Otto Wagner, years before he became the great name of Viennese modernism. This was one of his first important buildings, and it was built between about 1870 and 1872. The style is called Moorish Revival, borrowing from Spanish Islamic palaces like the Alhambra, which nineteenth-century Jewish communities across Central Europe adopted as their own. The two towers, by the way, are said to stand for the two pillars of Solomon's Temple.

Inside, the plan is an octagon. Eight slender iron columns hold up the space, with capitals modelled on the Alhambra's, and the walls glow red, blue and gold. In the centre there's a platform for reading the Torah that can be raised and lowered by hydraulics. That's a rare thing to find in any synagogue.

[beat]

And then the twentieth century. The congregation stopped using the building in 1959. In 1979 the roof fell in. In 1982 it was looted. For decades it stood here as a ruin, in the middle of a city that walked past it every day. It was finally restored and handed over in June 2021, and it's now used for worship again, and for concerts and exhibitions.

Before you go, have a look across the road at Printa, the shop that spent those ruined years telling people how beautiful this street was. Then walk a couple of minutes south to Dohány utca and the Great Synagogue. You'll spot the family resemblance in the colours straight away.
""",
"respell": R(**{"Rumbach Sebestyén": "roombahk shebeshtyayn", "Rumbach": "roombahk", "Otto Wagner": "otto vahgner",
                "Alhambra": "alhambra", "Alhambra's": "alhambra's", "Torah": "torah", "Printa": "printa",
                "Dohány": "dohahn"}),
"sources": [
 ("Wikipedia, Rumbach Street Synagogue (Otto Wagner; 1869–1872; Moorish Revival; restored and inaugurated in June 2021)", "https://en.wikipedia.org/wiki/Rumbach_Street_Synagogue"),
 ("Hungarian Wikipedia, Rumbach utcai zsinagóga (Wagner's early major work in Budapest; building master Buzzi Bódog; built 1870–1872/73; octagon with eight slender iron columns and Alhambra-style capitals; facade of grey-yellow plaster with red brick stripes and blue glazed bricks; Jachin and Boaz towers with small domes; tablets of Moses; gold, blue and red interior; hydraulic Torah platform; out of religious use from 1959; roof collapse 1979; looted 1982; handed over 10 June 2021; concerts and exhibitions; colour motif matching Dohány Street)", "https://hu.wikipedia.org/wiki/Rumbach_utcai_zsinag%C3%B3ga"),
 OSM("Rumbach utcai zsinagóga Budapest"),
],
"notes": "Dates conflict (EN 1869–1872; HU 1870–1873, consecrated 1872); the script says 'about 1870 and 1872'. HU Wikipedia calls the hydraulic platform unique in the world; softened to 'a rare thing'. 'Forty years ... no use, then no roof' compresses 1959–1979. The account of Moorish Revival as adopted by Central European Jewish communities is common architectural history. Ludwig Förster is NOT credited (no read source mentions him for this building). Printa is diagonally opposite. The Great Synagogue on Dohány utca is about 200 m south.",
},
{
"slug": "budapest_20_fasori_church",
"title": "Fasori Református Templom",
"subtitle": "Visit · Városligeti fasor, District VII",
"address": "Városligeti fasor 7, 1071 Budapest",
"coord": "47.507560, 19.073702",
"body": """\
Two towers, and they don't match. One's square and one's round, one's tall and one's short. It's deliberate.

Városligeti fasor, the tree-lined avenue that runs towards the City Park. Find the church on the north side and stand on the far pavement, facing it. The square tower with the tall pointed spire should be on your left; the round, lower one with the double cone, on your right.

This is the Reformed church of the Fasor, built just before the First World War, between 1911 and 1913, by the architect Aladár Árkay. Most of the money came from a local benefactor, Adolf Laky, and you'll find his statue in the church garden.

Have a look at the front. It's not quite like anything else in the city. In the middle, a steep triangular gable with five narrow windows, and a big round window above a pointed doorway. And all over it, ceramic decoration made at the Zsolnay works in Pécs, with patterns that echo Hungarian folk art: the kind of motifs you'd find embroidered on a shirt or carved into a farmhouse gate.

Inside, under a dome nearly fourteen metres across, the windows were painted by Miksa Róth, the great stained-glass maker of the age. The plan is a Greek cross, with galleries on three sides, and room for about a thousand people.

[beat]

What I find moving about this church is the ambition behind it. Árkay and his generation believed a modern nation should have a modern architecture rooted in its own villages, not borrowed from Paris or Vienna. Twenty years later, the same Árkay would draw a church in Buda that looks nothing like this at all.

If you're curious, that's your next stop: the Városmajor church, across the river. Before that, walk on up the fasor towards the City Park, and look at the villas along the way. This was one of the smartest streets in Pest, and it still shows.
""",
"respell": R(**{"Városligeti fasor": "vahroshligeti foshor", "fasor": "foshor", "Fasor": "foshor",
                "Adolf Laky": "adolf lokky", "Városmajor": "vahroshmoyor", "Református Templom": "reformahtoosh templom"}),
"sources": [
 ("Hungarian Wikipedia, Fasori református templom (Árkay Aladár, 1911–1913; asymmetrical facade with square taller tower and pyramid spire on the left, round lower tower with double conical spire on the right; triangular gable with five slit windows; pointed-arch doorway; large round window; Zsolnay pyrogranite inspired by folk art; Róth Miksa painted glass; Greek-cross plan; dome 13.7 m; about 1,000 seats; Laky Adolf statue in the garden)", "https://hu.wikipedia.org/wiki/Fasori_reform%C3%A1tus_templom"),
 ("Wikipedia, Reformed Church of Fasor (Árkay; mostly funded by Adolf Laky, whose bust stands in the garden; facade covered in Zsolnay majolica echoing folk art; Miksa Róth stained glass; Greek cross with galleries on three sides)", "https://en.wikipedia.org/wiki/Reformed_Church_of_Fasor"),
 OSM("Fasori református templom Budapest"),
],
"notes": "Dates conflict (HU 1911–1913, EN 1910–1912); HU used. Laky's memorial: HU says statue, EN says bust; 'statue' used, could be 'bust'. Which side of the avenue the church stands on is from the OSM position relative to the street and should be confirmed on site, as should 'left/right' (taken from HU Wikipedia's description of the main facade). The 'modern architecture rooted in its own villages' passage is editorial framing of the national-romantic movement, supported by the folk-art sources. The Városmajor church link is Árkay's own later work (1932–33, see tour 21).",
},
{
"slug": "budapest_21_varosmajor_church",
"title": "Városmajori Jézus Szíve-templom",
"subtitle": "Visit · Csaba utca, Városmajor, Buda",
"address": "Csaba utca 5, 1122 Budapest",
"coord": "47.506048, 19.021133",
"body": """\
The bell tower stands apart from the church, on its own. There's a stream underneath that explains why.

Csaba utca, on the Buda side, at the edge of the Városmajor park. Find the plain, pale church with the flat roof, and the tall, separate tower beside it. Stand where you can see both.

This is the Városmajor Church of the Heart of Jesus, consecrated in June 1933. It's one of the buildings where Hungarian church architecture turned modern. The plans were begun by Aladár Árkay at the end of the nineteen-twenties. He died in 1932, just as the foundation stone went down, and his son Bertalan finished the job.

Have a look at the materials. The structure is reinforced concrete, and the walls are faced in travertine, a pale stone with little holes in it. The roof is flat. There's no dome, no spire, no folk ornament. Then look at the tower. It stands on its own because an old stream, the Devil's Ditch, runs in a vault right underneath the site, and the builders couldn't put the tower where tradition would have it. So they linked it to the church with a concrete arcade, finished in 1936.

Inside, by the way, it's anything but plain. In 1938 the painter Vilmos Aba-Novák covered the coffered ceiling with the Seven Days of Creation, and the sculptor Pál Pátzay made twelve apostles for the arch.

[beat]

Now, here's why it's worth the trip. Twenty years before this, the same Aladár Árkay built the Fasor church in Pest, with its mismatched towers and Zsolnay folk patterns. Put the two side by side in your mind. One man's career, spanning the leap from national romanticism to modernism.

Before you go, look at the angels carved around the main door, by Béla Ohmann. Then take a walk into the Városmajor park right beside you, one of the oldest public parks in Buda.
""",
"respell": R(**{"Városmajori Jézus Szíve-templom": "vahroshmoyori yayzoosh seeveh templom", "Városmajor": "vahroshmoyor",
                "Csaba": "chobba", "Vilmos Aba-Novák": "vilmosh obba novahk", "Pál Pátzay": "pahl pahtsoy",
                "Béla Ohmann": "bayla ohmann", "travertine": "travverteen", "Fasor": "foshor"}),
"sources": [
 ("Hungarian Wikipedia, Városmajori Jézus Szíve-plébániatemplom (Aladár Árkay's plans from 1927/28; his death in 1932; completed by his son Bertalan Árkay; foundation stone June 1932; consecrated 4 June 1933; reinforced-concrete hall clad in travertine with a flat roof; separate bell tower because the vaulted Ördög-árok runs beneath the site; arcade to the 1923 small church completed in 1936; Aba-Novák's 1938 Seven Days of Creation frescoes; Pátzay's twelve apostles; Béla Ohmann's angel reliefs at the entrance)", "https://hu.wikipedia.org/wiki/V%C3%A1rosmajori_J%C3%A9zus_Sz%C3%ADve-pl%C3%A9b%C3%A1niatemplom"),
 ("Hungarian Wikipedia, Fasori református templom (Árkay, 1911–1913; for the comparison)", "https://hu.wikipedia.org/wiki/Fasori_reform%C3%A1tus_templom"),
 OSM("Városmajori Jézus Szíve templom Budapest"),
],
"notes": "Ördög-árok is rendered as 'the Devil's Ditch', its literal meaning. 'One of the oldest public parks in Buda' for Városmajor is a soft common claim, not read in a source; cut if strict. 'Twenty years before' compresses 1911–13 vs 1932–33. Public opening times were not found; the script does not promise entry.",
},
{
"slug": "budapest_22_farkasret_chapel",
"title": "Farkasréti temető – Makovecz ravatalozó",
"subtitle": "Visit · Németvölgyi út, Farkasrét, Buda",
"address": "Németvölgyi út 99, 1124 Budapest",
"coord": "47.484430, 19.005225",
"body": """\
"I wanted to make the interior of the chapel resemble the inside of a person's chest." That's how the architect described the building in front of you.

Németvölgyi út, in the Buda hills, at the main gate of the Farkasrét cemetery. Go in through the entrance and find the funeral chapel, the mortuary hall where services are held, close by. This is a working cemetery, so do keep your voice low and give way to any mourners.

The cemetery opened in 1894. The original chapel here was built in 1938, and badly damaged in the war. Between 1975 and 1977 it was transformed by Imre Makovecz, working with the interior designer Gábor Mezei. Makovecz was the father of what Hungarians call organic architecture: buildings that look grown rather than built, often from timber, often shaped like living things. This was one of his earliest important works, made at a time when the state preferred its architecture concrete and square.

If the hall is open and no service is under way, look inside. You'll see what he meant. The space curves over you like a ribcage. And he finished the thought himself: "The deceased lies where the heart is."

[beat]

Here's what I think is extraordinary about that. Most funeral buildings try to be neutral. Makovecz did the opposite. He wrapped the dead, and the people mourning them, inside a body. It's an intensely human idea, and it was built in the nineteen-seventies, when buildings like this were not supposed to happen.

Makovecz himself was buried here in 2011, not far from his chapel. So is Béla Bartók, and Zoltán Kodály, and the conductor Georg Solti. If you've the time, ask at the gate for a plan, and go and find them.
""",
"respell": R(**{"Farkasréti temető": "forkoshrayti temmetur", "Farkasrét": "forkoshrayt", "Makovecz ravatalozó": "makovets rovvotollozoh",
                "Németvölgyi út": "naymetvurldji oot", "Gábor Mezei": "gahbor mezzay", "Béla Bartók": "bayla bartok",
                "Zoltán Kodály": "zoltahn kodye", "Georg Solti": "georg sholti"}),
"sources": [
 ("Budapest100, Németvölgyi út 99 (Makovecz and VÁTI; 1977; the 1938 complex by Ferenc Módos and Virgil Krassói; Makovecz quotes: the chapel interior resembling the inside of a person's chest, 'The deceased lies where the heart is')", "https://budapest100.hu/en/house/nemetvolgyi-ut-99"),
 ("Hungarian Wikipedia, A Farkasréti temető ravatalozója és új árkádsora (Makovecz with interior designer Gábor Mezei; built 1975–1977; biomorphic organic style; the 1938 chapel destroyed by a bomb)", "https://hu.wikipedia.org/wiki/A_Farkasr%C3%A9ti_temet%C5%91_ravataloz%C3%B3ja_%C3%A9s_%C3%BAj_%C3%A1rk%C3%A1dsora"),
 ("Wikipedia, Farkasréti Cemetery (opened 1894; graves of Béla Bartók, Zoltán Kodály, Georg Solti and others)", "https://en.wikipedia.org/wiki/Farkasr%C3%A9ti_Cemetery"),
 ("Hungarian Wikipedia, Makovecz Imre (buried at Farkasrét; funeral 8 October 2011; organic architecture)", "https://hu.wikipedia.org/wiki/Makovecz_Imre"),
 ("Nominatim/OSM: Ravatalozó, Németvölgyi út 99 (47.48443, 19.00522)", "https://www.openstreetmap.org/search?query=N%C3%A9metv%C3%B6lgyi%20%C3%BAt%2099%20Budapest"),
],
"notes": "EN Wikipedia says the mortuary hall was 'built in the 1980s'; HU Wikipedia and Budapest100 say 1975–77; the latter used. The fate of the 1938 chapel conflicts (destroyed vs later restored); the script says 'badly damaged in the war'. The ribcage image is an inference from Makovecz's own 'inside of a person's chest' quote; no source describes timber ribs specifically, so the script says only that the space 'curves over you like a ribcage', which should be checked on site. 'Not far from his chapel' is soft; his plot number was not verified. 'When the state preferred its architecture concrete and square' is editorial framing of the 1970s context.",
},
{
"slug": "budapest_23_wekerle_estate",
"title": "Wekerletelep – Kós Károly tér",
"subtitle": "Visit · the Wekerle estate, Kispest",
"address": "Kós Károly tér, 1192 Budapest",
"coord": "47.455572, 19.126004",
"body": """\
Fifty thousand trees, a thousand houses and a square with eight roads running into it, like spokes into a wheel. All of it built for workers, more than a century ago.

Kós Károly tér, the main square of the Wekerle estate, in Kispest, out in the south-east of the city. Stand in the green at the centre. Turn slowly, and count the roads. There should be eight of them, all meeting here. And at the end of two of them, a pair of gates over the road.

At the start of the last century, Budapest's population had nearly tripled in a generation, and the housing market simply couldn't keep up. The prime minister, Sándor Wekerle, backed a radical answer: the state would build homes for workers, and it would build them as an English-style garden city, with cottages, gardens and trees. Building began in 1908. By 1925 there were a thousand and seven houses here, with more than four thousand flats, and around fifty thousand trees had been planted.

This central square was a separate competition, and in 1912 the architect Károly Kós won it. He laid out the whole square, and designed the gate at its eastern end, in a style borrowed from the villages of Transylvania: steep roofs, timber, the feeling of a country town. The gate at the western end is by Dezső Zrumeczky, built in fieldstone and heavy timber.

[beat]

Here's the thing I always come back to. This was public housing. And instead of blocks, the state built an idyll, because somebody believed that the people who worked in the city's factories deserved a village of their own. It's still lived in, still loved, and in 2011 the square was listed as a monument.

Before you go, walk out under one of the two gates and look back. Then find the statue of Kós himself on the square, put up in 1987, the year the square took his name.
""",
"respell": R(**{"Wekerletelep": "vekerletelep", "Wekerle": "vekerleh", "Kós Károly tér": "kohsh karoy tayr",
                "Kispest": "kishpesht", "Sándor": "shahndor", "Dezső Zrumeczky": "dezhur zroometski",
                "Transylvania": "transylvania"}),
"sources": [
 ("Wikipedia, Wekerletelep (Budapest's population nearly tripled in the last quarter of the 19th century; garden-city model; construction from 1908; about 50,000 trees)", "https://en.wikipedia.org/wiki/Wekerletelep"),
 ("Hungarian Wikipedia, Wekerletelep (Sándor Wekerle as prime minister initiated it; by end of 1925, 1,007 houses with 4,412 flats; west gate a structure of fieldstone, log and beam)", "https://hu.wikipedia.org/wiki/Wekerletelep"),
 ("Hungarian Wikipedia, Kós Károly tér (separate competition won by Károly Kós in 1912; general layout; east gate by Kós; west gate by Dezső Zrumeczky; radial plan with eight roads; renamed and Kós statue unveiled 1987; listed in 2011)", "https://hu.wikipedia.org/wiki/K%C3%B3s_K%C3%A1roly_t%C3%A9r"),
 OSM("Kós Károly tér Budapest"),
],
"notes": "'Nearly tripled in a generation' paraphrases 'nearly tripled in the last quarter of the 19th century'. 'English-style garden city' is the movement's origin (Ebenezer Howard), framing. Kós's 'Transylvanian village style' is widely documented; the read sources describe him designing the layout and east gate but do not use the word Transylvanian, so treat that adjective as framing. The 2011 listing covered the square's residential buildings and the church. Gates are described in HU Wikipedia as arching over the Hungária út ends of the square.",
},
{
"slug": "budapest_24_rudas_baths",
"title": "Rudas Gyógyfürdő",
"subtitle": "Visit · Döbrentei tér, at the Elisabeth Bridge",
"address": "Döbrentei tér 9, 1013 Budapest",
"coord": "47.489066, 19.047800",
"body": """\
Under that dome, people have been sitting in the same hot water for about four hundred and fifty years.

Döbrentei tér, on the Buda side, at the foot of the Elisabeth Bridge. The long building along the river is the Rudas Baths. Its front is nineteenth-century. But at the north end, closest to the bridge, hidden behind it all, is something much older.

In the fifteen-seventies, when Buda was an Ottoman city, the governor, Sokollu Mustafa Pasha, rebuilt a bath on this spot over the hot springs. It was known as the Green Pillar Bath. A Turkish traveller of the next century, Evliya Çelebi, described a great pool surrounded by eight arches, and one of the eight columns holding up the vault was green. The octagonal pool and its dome are still there. You can bathe in them today.

Over the centuries the rest grew around it. The architect Miklós Ybl remodelled the interior in 1876. It became an official medicinal bath in 1933. And on the roof there's now an outdoor pool, looking straight out over the embankment and the Danube.

[beat]

That's what I love about this building. It's a very Budapest kind of layering. The Ottomans built over the hot springs, the Habsburgs built round the Ottomans, and now there's a rooftop pool with a view of all of it. Nobody ever pulled the old part down. They just kept bathing in it.

One practical note. On weekdays the Turkish bath isn't mixed: Tuesday is for women, Wednesday for men, so check the day before you bring your towel. And when you come out, walk up onto the Elisabeth Bridge and look back. You'll see the bath's long front, and behind it, the hill rising straight up out of the water that made all this possible.
""",
"respell": R(**{"Rudas Gyógyfürdő": "roodosh djohdjfewrdur", "Rudas": "roodosh", "Döbrentei tér": "durbrentay tayr",
                "Sokollu Mustafa Pasha": "sokollu mustafa pasha", "Evliya Çelebi": "evleeya chelebi",
                "Miklós Ybl": "meeklohsh ibble", "Habsburgs": "habsburgs"}),
"sources": [
 ("Wikipedia, Rudas Baths (commissioned by Sokollu Mustafa Pasha, governor of Buda 1566–1578; Ottoman dome and octagonal pool; reopened 2006)", "https://en.wikipedia.org/wiki/Rudas_Baths"),
 ("Hungarian Wikipedia, Rudas gyógyfürdő (rebuilt as the Zöldoszlopos fürdő, the Green Pillar Bath; Evliya Çelebi's description of a large pool with eight arches and a green column; 1876 interior by Ybl Miklós; medicinal bath from 1933; outdoor pool at the south end of the roof overlooking the Danube; layout with the Turkish dome at the north end)", "https://hu.wikipedia.org/wiki/Rudas_gy%C3%B3gyf%C3%BCrd%C5%91"),
 ("Rudas Gyógyfürdő, official site (Turkish bath not mixed on weekdays; Tuesday women's day, Wednesday men's day; '450 éve')", "https://www.rudasfurdo.hu/"),
 OSM("Döbrentei tér 9 Budapest"),
],
"notes": "Founding date conflicts (EN: 1571/72; HU: Ali Pasha repaired in 1556, then Sokollu rebuilt it); the script says 'in the fifteen-seventies ... rebuilt' and 'about four hundred and fifty years', which matches the official site's '450 éve'. Weekday single-sex rules are from the official site as read in December 2026; mixed days over the holidays (14 Dec 2026 – 6 Jan 2027) are an exception. The rooftop pool's opening year was not found and is not given.",
},
{
"slug": "budapest_25_mupa",
"title": "Müpa Budapest",
"subtitle": "Visit · Komor Marcell utca, Millennium Quarter",
"address": "Komor Marcell utca 1, 1095 Budapest",
"coord": "47.469644, 19.071632",
"body": """\
The ceiling of the concert hall in there weighs forty-two tonnes, and it moves.

Komor Marcell utca, on the Pest bank of the Danube, near the Rákóczi Bridge. The big glass-and-stone block in front of you is Müpa, the Palace of Arts. Next door, the building that looks as if it's been assembled from several others is the National Theatre.

Müpa was designed by the Budapest practice Zoboki, Demeter and Partners, and built in just twenty-eight months. It opened in March 2005. It holds three institutions under one roof: a festival theatre, the Ludwig Museum of contemporary art at the river end, and, the reason most people come, the Béla Bartók National Concert Hall.

That hall is a box twenty-five metres high, twenty-five metres wide and fifty-two metres long, with sixteen hundred and fifty-six seats. The acoustics were designed by the American Russell Johnson, one of the great names in the field. And the room is adjustable. Fifty-eight resonance chambers around the walls can be opened and closed, and that forty-two-tonne canopy over the stage can be raised and lowered, so the hall can be tuned to a string quartet or a full orchestra with choir. Behind the stage there's an organ with more than six thousand pipes, opened in 2006.

[beat]

Here's what I'd say about it. From outside, this is a fairly sober building. All of the ambition went inside, into a room you can't see from the street, built to do one thing perfectly. That's a rather good principle for a concert hall.

If you can, come back for a concert, even a cheap seat. In the meantime, walk round to the river side and along the embankment. The view upstream towards the Rákóczi Bridge and the city is one of the best from this bank.
""",
"respell": R(**{"Müpa": "mewpa", "Komor Marcell": "komor martsell", "Rákóczi": "rahkohtsi", "Zoboki": "zoboki",
                "Demeter": "demeter", "Béla Bartók": "bayla bartok", "Russell Johnson": "russell johnson",
                "Ludwig": "ludwig"}),
"sources": [
 ("Wikipedia, Müpa Budapest (Zoboki, Demeter and Partners; built 2002–2005 in 28 months; opened 14 March 2005; Bartók National Concert Hall 25 m high, 25 m wide, 52 m long, 1,656 seats; acoustics by Russell Johnson; 58 movable resonance chambers; suspended 42-tonne canopy; organ inaugurated 22 May 2006 with 5,028 tin and 1,214 reed pipes plus 470 wooden; Ludwig Museum; Festival Theatre; National Theatre next door)", "https://en.wikipedia.org/wiki/Palace_of_Arts_(Budapest)"),
 ("Müpa, The building (architects; developer; three institutions; Ludwig Museum nearest the Danube)", "https://mupa.hu/en/about/the-building"),
 OSM("Müpa Budapest"),
],
"notes": "Organ pipe total: 5,028 + 1,214 + 470 = 6,712, so 'more than six thousand' is safe. 'The building that looks as if it's been assembled from several others' describes the National Theatre's eclectic exterior; it is an observation and could be cut. 'Glass-and-stone block' is a general description not taken from a source (no read page describes the facade); check on site. The river-side walk is geography.",
},
# ----------------------------------------------------------------- OBSERVE
{
"slug": "budapest_26_erzsebet_lookout",
"title": "Erzsébet-kilátó",
"subtitle": "Observe · János-hegy, the highest point in Budapest",
"address": "Jánoshegyi út, 1121 Budapest",
"coord": "47.518226, 18.959300",
"body": """\
You're standing on the highest point in Budapest, five hundred and twenty-seven metres up. The tower in front of you would normally take you higher still.

János-hegy, in the Buda hills. You've probably come up on the chairlift, or on the children's railway, or on foot from Normafa. In front of you is a round stone tower, white and turreted, a bit like a castle in a picture book. This is the Elizabeth Lookout.

It's named for Empress Elisabeth, the Sisi of every Habsburg souvenir shop, who climbed this hill three times in 1882. There's a plaque recording her visits. The tower itself came later. It was designed by Frigyes Schulek, the architect of the Fisherman's Bastion down on Castle Hill, and if you know that building you'll recognise the family likeness: the same pale stone, the same fairy-tale turrets. It was begun in 1908 and opened in September 1910.

Now, the honest part. Since February 2026 the tower has been closed. Its plaster has been coming away and the drainage has failed, and the top two levels need to be rebuilt. So for now you'll have to admire it from the ground, and I'm sorry about that.

[beat]

But it's worth admiring. Schulek built a lookout that's also a monument, and a monument that's also a bit of theatre. On a clear day, from the top, people have seen the Mátra hills, eighty kilometres away. It will be that way again.

In the meantime, walk round the tower once and read Sisi's plaque. Then take the chairlift back down towards the city. On the way, as the trees open out, you'll get a long view over Buda and across the river to Pest. It's not the top of the tower, but it's not bad.
""",
"respell": R(**{"Erzsébet-kilátó": "erzhaybet kilahtoh", "János-hegy": "yahnosh hedj", "Normafa": "normafa",
                "Elisabeth": "elisabeth", "Frigyes Schulek": "freedjesh shoolek", "Mátra": "mahtra",
                "Habsburg": "habsburg"}),
"sources": [
 ("Wikipedia, Elizabeth Lookout (Frigyes Schulek, reworking a 1906 plan; begun 7 June 1908; opened 8 September 1910; 23.5 m; hill 527 m, Budapest's highest point; views to the Mátra about 80 km away; top two levels must be rebuilt, no reopening date as of November 2026)", "https://en.wikipedia.org/wiki/Elizabeth_Lookout"),
 ("Hungarian Wikipedia, Erzsébet-kilátó (closed by the municipality in February 2026 over plaster loss and drainage; similarity to Schulek's Fisherman's Bastion; Sisi's visits on 30 April, 16 May and 9 October 1882 recorded by an 1884 plaque; access by chairlift, children's railway or from Normafa)", "https://hu.wikipedia.org/wiki/Erzs%C3%A9bet-kil%C3%A1t%C3%B3"),
 OSM("Erzsébet-kilátó Budapest"),
],
"notes": "Closure status is perishable: re-check before recording or publishing, and edit the 'honest part' paragraph if the tower has reopened. 'White and turreted' and 'pale stone' are descriptive (stone type conflicts between sources: sandstone/limestone). The chairlift descent view is general. The children's railway is already a catalogue pin; mentioning it is fine.",
},
{
"slug": "budapest_27_kodaly_korond",
"title": "Kodály körönd",
"subtitle": "Observe · Andrássy út",
"address": "Kodály körönd, 1062 Budapest",
"coord": "47.509643, 19.070019",
"body": """\
Four statues, four corners, and one of them is the only survivor of the original set.

Kodály körönd, the round space halfway along Andrássy út, the grand avenue between the city centre and Heroes' Square. Stand in the middle of the pavement on any of the four sides and turn slowly. Four big apartment buildings curve around you, each one bending to follow the circle, and in front of each, a statue on a plinth.

The circle was laid out in the eighteen-seventies, and for a long time it was simply called Körönd, the round. Its names since then tell the century's story. In 1938 it became Adolf Hitler Square. In 1945 it went back to plain Körönd. And in 1971 it was named after the composer Zoltán Kodály, who lived here, on the square itself.

Now look at the statues. They're Hungarian heroes of the wars against the Ottomans and the Habsburgs: György Szondy, the poet and soldier Bálint Balassi, Vak Bottyán, "Blind Bottyán," and Miklós Zrínyi. Three of them were put up in the late nineteen-fifties. Only Zrínyi, the bronze one, has stood here since 1902. The figure he originally shared the square with, István Bocskai, was moved up the avenue to Heroes' Square.

[beat]

What I love about the körönd is how it slows the avenue down. Andrássy út is all straight lines and forward motion. Here, for a moment, the buildings turn and face each other, and the whole street takes a breath.

From here, carry on up Andrássy út towards Heroes' Square, ten minutes or so on foot, or two stops on the little yellow metro, the old line that opened in 1896 and has a station right under your feet. At Heroes' Square, look for Bocskai. He's still on duty, just in a different place.
""",
"respell": R(**{"Kodály körönd": "kodye kuhrund", "körönd": "kuhrund", "Körönd": "kuhrund", "Zoltán Kodály": "zoltahn kodye",
                "György Szondy": "djurdj sondi", "Bálint Balassi": "bahlint bolloshi", "Vak Bottyán": "vok bottyahn",
                "Bottyán": "bottyahn", "Miklós Zrínyi": "meeklohsh zreenyi", "Zrínyi": "zreenyi",
                "István Bocskai": "ishtvahn bochkai", "Bocskai": "bochkai", "Habsburgs": "habsburgs"}),
"sources": [
 ("Hungarian Wikipedia, Kodály körönd (square proposed in the 1870s; named Körönd; renamed Hitler Adolf tér in 1938, Körönd in 1945, Kodály körönd on 6 March 1971; four buildings; statues of Szondy György (1958, replacing Bocskai, who moved to Heroes' Square), Balassi Bálint (1959), Vak Bottyán (1958) and the bronze Zrínyi Miklós (1902), the only original; Kodály lived on the square; M1 metro station on the square, line opened 1896)", "https://hu.wikipedia.org/wiki/Kod%C3%A1ly_k%C3%B6r%C3%B6nd"),
 ("Wikipedia, Kodály körönd (painted old buildings on Andrássy út)", "https://en.wikipedia.org/wiki/Kod%C3%A1ly_k%C3%B6r%C3%B6nd"),
 OSM("Kodály körönd Budapest"),
],
"notes": "The sgraffito facades and the Kodály Memorial Museum are not described: no read source covers them. 'Heroes of the wars against the Ottomans and the Habsburgs' is correct for this set (Szondy, Zrínyi and Balassi fought the Ottomans; Bottyán was a kuruc general against the Habsburgs). The M1 runs Kodály körönd → Bajza utca → Hősök tere: two stops. 'Little yellow metro' describes the M1's yellow line colour.",
},
{
"slug": "budapest_28_margaret_island_water_tower",
"title": "Margitszigeti Víztorony",
"subtitle": "Observe · Margaret Island",
"address": "Margitsziget, 1007 Budapest",
"coord": "47.530226, 19.050107",
"body": """\
It's a water tank, fifty-seven metres up in the air. And it's one of the prettiest buildings on the island.

Margaret Island, in the middle of the Danube, about halfway along the island's length. The tall tower in front of you, pale, slender, with its balconies near the top, is the water tower. Right beside it, the rows of seating are the island's open-air theatre.

It was built in 1911, and it's an early landmark of reinforced concrete in Hungary. The engineer was Szilárd Zielinski, a professor who did more than anyone to bring the material into the country, and the architect who gave it its looks was Rezső Vilmos Ray. They gave a utility building an Art Nouveau face, and they also gave it a second job: it was a lookout from the start.

Some numbers. The tower stands fifty-seven metres above the ground. The tank inside held six hundred cubic metres of water, enough to supply the island. And near the top, eight balconies give you a view in every direction, over the river, Buda and Pest.

[beat]

And here's why I like it so much. In 1911, a water tower could have been a plain concrete stalk. Instead, someone decided that if you were going to put something this tall in the middle of the city's favourite park, it had better be worth looking at. The Victorian engineers in Britain thought that way too. It's a good principle, and a rare one now.

In summer it has been open to visitors, who can climb part of the way up at their own risk; check before you go, because opening has varied over the years. Either way, walk round to the open-air theatre beside it, and if there's a performance on, stay. There aren't many places where you can watch an opera with a water tower for a backdrop.
""",
"respell": R(**{"Margitszigeti Víztorony": "morgitsigeti veeztorony", "Szilárd Zielinski": "seelard zielinski",
                "Rezső Vilmos Ray": "rezhur vilmosh rye"}),
"sources": [
 ("Hungarian Wikipedia, Margit-szigeti víztorony (built 1911 in reinforced concrete, Art Nouveau; Dr. Szilárd Zielinski, who introduced reinforced concrete to Hungary; architect Rezső Vilmos Ray; 57 m above ground; 600 m³ tank, 13 m diameter; lookout with eight balconies and a 360° view; visitors may climb to the fourth level at their own risk; summer exhibitions; the open-air stage beside it; protected since 1977)", "https://hu.wikipedia.org/wiki/Margitszigeti_V%C3%ADztorony"),
 ("Wikipedia, Margaret Island (water tower built 1911, now a lookout tower and exhibition hall; open-air theatre for 3,500 beside it)", "https://en.wikipedia.org/wiki/Margaret_Island"),
 OSM("Margitszigeti víztorony Budapest"),
],
"notes": "The UNESCO claim in EN Wikipedia is unsourced and NOT used. 'Enough to supply the island' is inference from function. 'Half way along the island's length' is approximate. HU Wikipedia's opening and exhibition details only run to 2015, so current access is unverified; the script tells listeners to check. The British Victorian engineers line is editorial framing. 'Watch an opera' — the open-air theatre stages opera among other things; soften to 'a performance' if strict.",
},
{
"slug": "budapest_29_gul_baba",
"title": "Gül Baba türbéje",
"subtitle": "Observe · Rózsadomb, Buda",
"address": "Mecset utca 14, 1023 Budapest",
"coord": "47.515979, 19.034926",
"body": """\
This is said to be the northernmost place of Islamic pilgrimage in the world. And it's at the top of a very steep lane in Buda.

Mecset utca, on the Rózsadomb, the Hill of Roses, above the Buda end of the Margaret Bridge. If you've walked up from the river, you'll know it, because the last stretch is steep. At the top, in a little terraced garden, is a small octagonal building with a shallow dome. This is the tomb of Gül Baba.

Gül Baba was a Bektashi dervish, a holy man and poet, born in Merzifon, in Anatolia, who came to Buda with the army of Suleiman the Magnificent. He died here in 1541, the year the Ottomans took the city. Suleiman made him the patron saint of Buda. The tomb was built for him between 1543 and 1548.

His name is usually translated as "Father of Roses," and you'll hear that the hill took its name from the roses he grew. It's a lovely story. It may not be true. One theory is that his name was originally "Kel Baba," the bald father, and the roses came later. I'd keep the story, and the roses, for the garden.

[beat]

What I find touching is how many lives this small building has had. After the Ottomans were driven out, in 1686, the Jesuits turned it into a chapel. It became a national monument in 1914, and it was restored again and again, most recently in 2018, when it reopened with its garden, fountain and tilework renewed. It now belongs to the Republic of Turkey, and pilgrims still come.

Before you go, look at the fountain and the tiles with their calligraphy. Then walk back down Gül Baba utca, the cobbled lane, and keep going to the river. At the bottom is the Margaret Bridge, and the island beyond it.
""",
"respell": R(**{"Gül Baba türbéje": "gewl baba tewrbayeh", "Gül Baba": "gewl baba", "Mecset": "mechet",
                "Rózsadomb": "rozhadomb", "Bektashi": "bektashi", "Merzifon": "merzifon", "Anatolia": "anatolia",
                "Suleiman": "suleiman", "Kel Baba": "kel baba", "Jesuits": "jesuits", "Margaret": "margaret"}),
"sources": [
 ("Wikipedia, Tomb of Gül Baba (octagonal tomb, 1543–1548, shallow dome; Mecset utca on Rózsadomb, a steep walk from Margaret Bridge; Jesuit chapel from 1686; national monument 1914; renovation completed October 2018; property of the Republic of Turkey; 'the northernmost Islamic pilgrimage site in the world'; fountain and ceramic calligraphy)", "https://en.wikipedia.org/wiki/Tomb_of_G%C3%BCl_Baba"),
 ("Wikipedia, Gül Baba (Bektashi dervish poet, companion of Suleiman I, born in Merzifon, died 1541 in Buda; declared patron saint of Buda; 'Father of Roses' likely a misunderstanding, possibly from 'Kel Baba')", "https://en.wikipedia.org/wiki/G%C3%BCl_Baba"),
 OSM("Gül Baba türbéje Budapest"),
],
"notes": "'Said to be the northernmost' softens Wikipedia's flat claim. Rózsadomb = Rose Hill; the folk link to Gül Baba's roses is presented as a story. Address from OSM (Mecset utca 14). 'Turkish-funded' is NOT stated. 'Gül Baba utca' as the cobbled lane down is geography; confirm the street name on site.",
},
{
"slug": "budapest_30_shoes_on_the_danube",
"title": "Cipők a Duna-parton",
"subtitle": "Observe · the Pest embankment, south of Parliament",
"address": "Id. Antall József rakpart, 1054 Budapest",
"coord": "47.503972, 19.044791",
"body": """\
Sixty pairs of shoes, in iron, at the very edge of the river. Nobody is coming back for them.

The Pest embankment, between the Academy of Sciences and the Parliament, about three hundred metres south of the Parliament building. Along the river's edge, set into the stone, is a long row of shoes. Men's work boots, women's heels, a child's small pair. Behind them, a stone bench forty metres long.

This is a memorial. In the winter of 1944 and 1945, the Arrow Cross, Hungary's own fascist militia, rounded up people in this city, most of them Jews, marched them to the Danube and shot them into the water. They were made to take off their shoes first. Shoes were valuable. They could be sold on. Thousands died like this along the river, many in December and January, in the last weeks before the siege ended.

The memorial was conceived by the film director Can Togay and made with the sculptor Gyula Pauer. It was unveiled in April 2005. The shoes are in the style of the nineteen-forties, and they're fixed where they are, as if their owners had stepped out of them a moment ago. On the bench, three small plaques, in Hungarian, English and Hebrew, read: "To the memory of the victims shot into the Danube by Arrow Cross militiamen in 1944–1945."

[beat]

What makes this so powerful is that it doesn't show you a single body, or a single gun. Only what was left behind. And the river, which is still right there.

You may notice small stones, candles or flowers placed in the shoes. People leave them. If you'd like to, you can too. Then, when you're ready, walk north towards the Parliament, and take your time about it.
""",
"respell": R(**{"Cipők a Duna-parton": "tsipurk o doona porton", "Can Togay": "john togoy", "Gyula Pauer": "djoola power",
                "nineteen forty four–nineteen forty five": "nineteen forty four to nineteen forty five"}),
"sources": [
 ("Wikipedia, Shoes on the Danube Bank (conceived by Can Togay, made with sculptor Gyula Pauer; erected 16 April 2005; sixty pairs of 1940s-style shoes in iron; 40 m stone bench; about 300 m south of Parliament; Arrow Cross killings of 1944–45, most in December 1944 and January 1945; victims made to remove their shoes, which were resold; three plaques in Hungarian, English and Hebrew; English plaque text)", "https://en.wikipedia.org/wiki/Shoes_on_the_Danube_Bank"),
 OSM("Cipők a Duna-parton Budapest"),
],
"notes": "Casualty totals are deliberately not given: the figure reported from the source read in this session looked unreliable (it conflicts with commonly cited figures), so the script says 'thousands', which no account disputes. Material: Wikipedia says iron, a 2014 theft report says bronze; 'in iron' kept per Wikipedia. 'A child's small pair' and 'women's heels' describe the variety of shoe types widely documented; verify on site. The plaque text includes '1944–1945', which the TTS build converts to 'nineteen forty four, nineteen forty five'. Note the respelling of Can (Turkish name, pronounced 'jahn'): 'john' is close for a British voice.",
},
{
"slug": "budapest_31_kopaszi_gat",
"title": "Kopaszi-gát",
"subtitle": "Observe · the Kopaszi Dam, Újbuda",
"address": "Kopaszi gát, 1117 Budapest",
"coord": "47.463064, 19.061580",
"body": """\
This park is built on a dam, and the dam was built to tame the river. Now it's where Budapest comes to sit by it.

Kopaszi-gát, in the eleventh district, on the Buda bank, just upstream of where the railway bridge crosses the Danube. You're on a long, narrow tongue of land. On one side is the river itself, wide and moving. On the other is the calm water of the Lágymányos bay. In front of you, lawns, trees, cafés, and people doing nothing in particular, very happily.

The story here is engineering. In the eighteen-seventies, as Budapest straightened and walled its stretch of the Danube, engineers built a long parallel dam along this bank to control the current. Over the next century the land behind it filled with silt, dredgings and finally landfill, until the last open water of the old lake disappeared in 1993. This spit is what's left of that great river project.

Between 2004 and 2006 the dam was landscaped into the park you're standing in. Since then, a whole new district has been growing up behind it, called BudaPart, with offices and flats. Look inland and you'll see its tallest building, the MOL Campus tower, finished in 2022.

[beat]

That's the thing I like about this place. Most of the Danube in central Budapest is stone embankments and traffic. Here, for a few hundred metres, you can sit on the grass and put your feet near the water. A piece of nineteenth-century river engineering has turned into the city's back garden.

Walk out to the very tip of the dam, where it meets the river. Look downstream towards the railway bridge, then turn and look upstream towards the city. On a summer evening, with the sun going down over Buda, it's the best seat in the district.
""",
"respell": R(**{"Kopaszi-gát": "koposi gaht", "Lágymányos": "lahdjmahnyosh", "BudaPart": "boodapart", "MOL": "moll",
                "Újbuda": "ooybooda"}),
"sources": [
 ("Hungarian Wikipedia, Kopaszi-gát (runs into the Danube at the foot of the connecting railway bridge; separates the Lágymányos bay from the river; the Kopaszi parallel dam built 1870–76; the lake filled in stages, last open water filled in 1993; 2004–2006 reconstruction into the present park; BudaPart development from 2017; MOL Campus tower opened 2022)", "https://hu.wikipedia.org/wiki/Kopaszi-g%C3%A1t"),
 OSM("Kopaszi gát Budapest"),
],
"notes": "Dam length conflicts (900 m vs 750 m) and is not given. The HU article carries proofreading and neutrality tags; only structural facts are used. 'Just upstream of where the railway bridge crosses' should be checked on site: the dam meets the river at the foot of the connecting railway bridge. The MOL Campus is already a catalogue pin, which is fine for a pointer. Views of Müpa and the National Theatre across the river are NOT claimed: no source supports them.",
},
{
"slug": "budapest_32_torley",
"title": "Törley Pezsgőpincészet Látogatóközpont",
"subtitle": "Visit · Anna utca, Budafok",
"address": "Anna utca 5-7, 1221 Budapest",
"coord": "47.431062, 19.035857",
"body": """\
On New Year's Eve, 1899, a young winemaker in this suburb made a prediction. "They will also be welcoming in the next turn of the century with my champagne."

Anna utca, in Budafok, on the southern edge of Budapest. You're at the gates of the Törley sparkling-wine cellars, and the visitor centre that's been made inside them. The hill behind these buildings is hollow. Underneath your feet, cut into the limestone, are kilometres of cellar.

The man who made the prediction was József Törley. He was born in 1858, in what is now northern Serbia, studied commerce in Graz, and then went to Reims, in Champagne, to learn the trade at houses including Roederer. On a trip back home to buy base wine, he found this place, then a town called Promontor, with its vineyards above and its old quarried hillside below. Perfect conditions for making sparkling wine the French way. In 1882 he moved his business here from Reims, and in 1890 he moved it to this site on Anna utca.

Have a think about what's under you. The limestone dug from these hills went into the city's buildings, and some of it, it's said, into the Parliament. What the quarrymen left behind were tunnels, cool and steady all year, which is exactly what a bottle of sparkling wine needs while its second fermentation happens in the glass.

[beat]

And here's what made Törley different. He wasn't only a winemaker. He was one of the first great marketers in Hungary. He commissioned posters from the best graphic artists of the day, he built his own pavilion at the great Millennium Exhibition of 1896, and he insisted, as one writer put it, that "our brand name shan't be damaged by imperfect product." He died young, in 1907, at forty-nine. The firm was nationalised at the end of the nineteen-forties, bought by the German Henkell group in 1992, and it's still making sparkling wine here now, by the million bottles.

Visits to the cellars and the collection are guided, end with a tasting, and need booking, so check ahead. And before you leave Budafok, walk a few minutes west to Sarló utca. On the hillside there is the Törley family's mausoleum, an Art Nouveau tomb above the town his bottles made famous.
""",
"respell": R(**{"Törley Pezsgőpincészet Látogatóközpont": "turlay pezhgurpintsayset lahtogotohkurzpont",
                "Törley": "turlay", "Törley's": "turlay's", "József": "yohzhef", "Budafok": "boodafok",
                "Anna utca": "onna ootsa", "Graz": "grats", "Reims": "rahns", "Roederer": "roderer",
                "Promontor": "promontor", "Henkell": "henkel", "Sarló": "sharloh"}),
"sources": [
 ("Wikipedia, József Törley (born 10 January 1858 in Csantavér; Graz Academy of Trade; trained in Reims with Roederer and Delbeck; moved the factory from Reims to Budafok in 1882; quarried limestone used for Parliament; New Year's Eve 1899 quote; died 28 July 1907; nationalised 1949; Henkell 1992)", "https://en.wikipedia.org/wiki/J%C3%B3zsef_T%C3%B6rley"),
 ("Hungarian Wikipedia, Törley József (birth and death; the 1896 Millennium Törley pavilion; Art Nouveau mausoleum; the 2005 Törley Pezsgőpincészet Kft.)", "https://hu.wikipedia.org/wiki/T%C3%B6rley_J%C3%B3zsef"),
 ("Törley, company history (firm registered 1 August 1882; nationalisation; present company)", "https://torley.hu/cegtortenet"),
 ("Törley, official site (Törley Gyűjtemény és Látogatóközpont; ticket covers museum, production technology and a tasting; 2025 output)", "http://torley.hu/"),
 ("Telex English, Törley: the legendary Hungarian champagne maker and marketing genius (Jun 2023: base-wine trip found Promontor; posters by top graphic artists; quality-control quote)", "https://telex.hu/english/2023/06/26/the-legendary-hungarian-champagne-maker"),
 ("Showcaves.com, Törley (move to Anna utca in 1890; cellar of about 20,000 m²; méthode traditionnelle; guided tours about two hours with tasting; booking; individual visits limited)", "https://www.showcaves.com/english/hu/subterranea/Torley.html"),
 ("Budapest Business Journal, Törley to commemorate 140 years of bubbly in Budafok (2022: booking via torleymuzeum.hu; group visits; Henkell)", "https://www.bbj.hu/budapest/travel/tourism/toerley-to-commemorate-140-years-of-bubbly-in-budafok"),
 ("Nominatim/OSM: Törley Gyűjtemény és Látogatóközpont, Anna utca 5–7 (47.43106, 19.03586); Törley-mauzóleum, Sarló utca 6 (47.43149, 19.03205)", "https://www.openstreetmap.org/search?query=Anna%20utca%207%20Budapest"),
],
"notes": "Birthplace conflicts (Csantavér per Wikipedia; Szabadka/Subotica per Telex and Showcaves); both are in Vojvodina, so the script says 'what is now northern Serbia'. Place of death conflicts (Ostend vs on a train); not stated. Nationalisation year conflicts (1949 Wikipedia/Showcaves; 1950 company history and BBJ); script says 'at the end of the nineteen-forties'. Cellar length conflicts (72 km vs 45 miles) and is not given; 'kilometres of cellar' is safe. Parliament limestone is hedged with 'it's said'. 'Törley Talisman' is not mentioned: no read source supports it. No poster artist is named. The mansion next door is not described because its architect is disputed (Ray Rezső Jr per Showcaves, Sacelláry per HU Wikipedia) and it is not open. The mausoleum's date and designer were not found; only 'Art Nouveau' (HU Wikipedia) is used. Visit rules (Hungarian-language tours, booking, minimum age 18, limited individual dates) come from 2022 sources; the script says only 'guided, end with a tasting, and need booking'. The mausoleum is about 290 m west. The catalogue already has a link pin for the Törley Mausoleum.",
},
]
