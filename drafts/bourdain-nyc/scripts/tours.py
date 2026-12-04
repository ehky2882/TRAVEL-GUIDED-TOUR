"""The five New York scripts. Clean text is authored here; build.py writes the
.md / .txt files and derives the TTS-safe versions."""

TOURS = [
{
"slug": "bourdain_nyc_01_veselka",
"title": "Veselka",
"subtitle": "Second Avenue and East Ninth Street, East Village",
"address": "144 Second Avenue, New York, NY 10003",
"coord": "40.729016, -73.987114",
"body": """\
The name over the door means rainbow. In Ukrainian. Which tells you most of what you need to know about who built this place, and why.

Find the corner of Second Avenue and East Ninth Street and stand back far enough to take in the whole frontage: the name in big letters, the windows running round the corner, and through them a room that is very rarely empty. The opposite pavement gives you the best view.

In 1954 a couple called Volodymyr and Olha Darmochwal bought a little sweet shop and newsstand on this corner. They had come to New York as refugees after the Second World War, and they settled here because this stretch of the East Village was, at the time, Little Ukraine. The shop was partly a way of helping Plast, the Ukrainian scouting movement, raise the money for a headquarters building. In 1960 they knocked through into the luncheonette next door, and that is more or less the room you're looking at.

Have a look at what people are eating. Pierogi, mostly. Little filled dumplings, still made by hand, and in their thousands every single day. Borscht by the bucket. Veselka has been open round the clock for long stretches of its life, starting in 1990, and it is now back to serving through the night at weekends.

In 2018 Anthony Bourdain sat in here for the last episode of his show, with Danny Fields, the music man who managed the Ramones. They talked about the old neighbourhood. Bourdain had the pierogi. He summed up the whole episode in three short sentences: "This is a show about a very special place. A very special time. And some very special people."

And here's the thing. This corner has done the same job twice. In the fifties it gave a refugee family a foothold in a strange city. Then, in 2022, when Russia invaded Ukraine, the queues here went round the block, and the restaurant raised hundreds of thousands of dollars for Ukraine. A sweet shop bought to fund a scout hall turned out to be an embassy.

[beat]

If you've a few minutes, walk two blocks south to East Seventh Street, where the dome of St George's Ukrainian Catholic Church sits above the street. That's the other half of Little Ukraine. Then come back here, hungry.
""",
"respell": {"Veselka": "vesselka", "Volodymyr": "vollodimeer", "Olha": "olga", "Darmochwal": "darmo hval",
            "Plast": "plahst", "Pierogi": "pyerogee", "pierogi": "pyerogee", "Borscht": "borsht",
            "Ramones": "ramoans", "Bourdain": "bordain"},
"sources": [
 ("Veselka, About (founding 1954, Darmochwals, refugees, name, 24 hours from 1990, 2022 fundraising)", "https://www.veselka.com/about"),
 ("Wikipedia, Veselka (candy shop and newsstand to help Plast, 1960 luncheonette, weekend 24-hour return, Danny Fields interview in the final Parts Unknown)", "https://en.wikipedia.org/wiki/Veselka"),
 ("Explore Parts Unknown, Eat like Bourdain: Lower East Side (Danny Fields, pierogies)", "https://explorepartsunknown.com/lower-east-side/eat-like-bourdain-lower-east-side"),
 ("Explore Parts Unknown, Bourdain's field notes: Lower East Side (the quoted narration)", "https://explorepartsunknown.com/lower-east-side/bourdains-field-notes-lower-east-side/"),
 ("Mic, the finale review (Danny Fields, Veselka pierogi)", "https://www.mic.com/articles/192378/anthony-bourdains-parts-unknown-season-12-finale-is-a-love-letter-to-new-york-the-city-he-called-home"),
 ("EV Grieve, Veselka bringing back 24/7 service (April 2026)", "https://evgrieve.com/2026/04/veselka-bringing-back-247-service-on.html"),
],
"notes": "Sources disagree on pierogi output (3,000 a day in a 2009 cookbook; 7,500 on the restaurant's own page), so the script says 'thousands'. The Daily Beast says Bourdain had soup; the show's own site says pierogies, which the script follows.",
},
{
"slug": "bourdain_nyc_02_rays_candy_store",
"title": "Ray's Candy Store",
"subtitle": "Avenue A, opposite Tompkins Square Park",
"address": "113 Avenue A, New York, NY 10009",
"coord": "40.726249, -73.983575",
"body": """\
No egg. No cream. That's the first thing to know about an egg cream, and Ray's has been making them on this spot since 1974.

Stand with Tompkins Square Park behind you, looking across Avenue A, between Seventh Street and St Marks Place. The narrow little shopfront is Ray's. It is the kind of place you could walk past a hundred times. Please don't.

Ray himself was born Asghar Ghahraman, in Tabriz, in Iran, in 1933. He served in the Iranian navy, and in 1963, with his ship off the coast of Virginia, he jumped. He went to Miami first, then New York, and somewhere along the way he became Ray Alvarez, because a Puerto Rican name drew fewer questions. In 1974 he put his savings, about thirty thousand dollars, into this shop. He only became an American citizen in 2011.

Now the drink. A good squirt of chocolate syrup, a splash of milk, then a long pour of soda water, stirred until it froths. It's the New York trick of making something that tastes like a treat out of almost nothing. Ray once told an interviewer he used to sell maybe five hundred a day.

In April 2018 Anthony Bourdain came here with Harley Flanagan, of the hardcore band the Cro-Mags, who grew up in this neighbourhood. They drank chocolate egg creams. Bourdain's own caption for the photograph was short: "Egg creams with NY Hard Core pioneer." In the episode's narration, he described the neighbourhood they had both known: "But it was dangerous. If you lived down here, you had to be tough and talented — and often very quick."

What's worth knowing, standing here, is that Ray's has lasted by simply not closing. When the park behind you erupted into a riot in the summer of 1988, Ray kept the lights on. His reasoning was that everyone fighting was a customer.

[beat]

Before you go, cross into the park and look for the Temperance Fountain, a little canopy on columns put up in the 1880s to persuade people to drink water rather than beer. It's a fine place to finish your egg cream.
""",
"respell": {"Asghar": "ass gar", "Ghahraman": "gah ra mahn", "Tabriz": "tabreez", "Cro-Mags": "crow mags",
            "Bourdain": "bordain", "NY": "en why"},
"sources": [
 ("Wikipedia, Ray's Candy Store (birth name, Tabriz, 1933, navy, 1963, Miami, New York 1964, Ray Alvarez, 1974, $30,000, citizenship 2011, 1988 riot, Bourdain and Flanagan in the finale)", "https://en.wikipedia.org/wiki/Ray%27s_Candy_Store"),
 ("ABC7, Ray's Candy Store video (born in Iran in 1933, jumped ship at Norfolk, 24-hour spot, still working Dec 2025)", "https://abc7ny.com/videoClip/17870763/"),
 ("TASTE, The best egg cream in Alphabet City (no egg or cream; recipe; 'maybe 500 egg cream a day')", "https://tastecooking.com/the-best-egg-cream-in-alphabet-city/"),
 ("Patch, Bourdain's April 2018 Instagram caption at Ray's", "https://patch.com/new-york/east-village/anthony-bourdain-visits-east-village-spots-cnn-show"),
 ("Explore Parts Unknown, Eat like Bourdain: Lower East Side (Harley Flanagan, chocolate egg cream)", "https://explorepartsunknown.com/lower-east-side/eat-like-bourdain-lower-east-side"),
 ("Explore Parts Unknown, Bourdain's field notes: Lower East Side (the quoted narration)", "https://explorepartsunknown.com/lower-east-side/bourdains-field-notes-lower-east-side/"),
 ("EV Grieve, Ray sees his shop on the show (Nov 2018)", "https://evgrieve.com/2018/11/ray-gets-to-see-rays-candy-store-on.html"),
],
"notes": "The widely repeated line 'That is a superb egg cream' is NOT used: it appears only on Wikipedia, whose cited source does not contain it. Sources disagree on whether Ray swam ashore or left his ship in port at Norfolk, so the script says only that he 'jumped'. Purchase price is $30,000 (Wikipedia) or $33,000 (ABC7): 'about thirty thousand'. Ray was still working in Dec 2025; re-check before recording that the shop and Ray are as described.",
},
{
"slug": "bourdain_nyc_03_johns_of_12th_street",
"title": "John's of 12th Street",
"subtitle": "East 12th Street, between First and Second Avenues",
"address": "302 East 12th Street, New York, NY 10003",
"coord": "40.730718, -73.985479",
"body": """\
At the back of this restaurant there is a candle that was first lit on the fifth of December 1933, the day Prohibition ended. It has been dripping ever since, and the wax has grown into something closer to a small hill than a candle.

You'll find the place on the south side of East Twelfth Street, a few doors in from Second Avenue. Look for the red neon sign with the name in it.

John's has been here since 1908. It was opened by John Pucciatti, who came from Bevagna, a small hill town in Umbria, and his family ran it until the early 1970s. During Prohibition, so the story goes, the floor upstairs was a speakeasy. Downstairs, it was and is a red-sauce kitchen. The menu still talks about gravy, the Italian-American word for tomato sauce, and still means it.

There's a small surprise on the menu, too. For more than fifteen years John's has offered a full vegan menu alongside the meatballs. A hundred-and-something-year-old Italian restaurant quietly keeping up with the neighbourhood is very East Village.

In 2018 Anthony Bourdain sat down in here with the artist Joe Coleman, for the final episode of his show. They ordered the old-fashioned things: spaghetti and meatballs, and sausage parmigiana. Coleman talked about the city's extremes, "Wall Street tycoons fighting for huge amounts of wealth," as he put it, "and bums fighting over pennies." And Bourdain, narrating the episode, made the case for this whole part of town: "The Lower East Side was in many ways the cradle of New York."

And here's the thing about that candle. Every city keeps its history somewhere. Most of it goes into museums and plaques. John's keeps it in wax: one evening's dinner on top of another, for more than ninety years, in a room that has politely declined to change.

[beat]

If you go in, ask to see the candle; it's at the back, and people do. Then walk three blocks south and west to the corner of Second Avenue and Ninth Street, where Veselka, another stop on the same episode, is very likely still open.
""",
"respell": {"Pucciatti": "poo chatty", "Bevagna": "bevanya", "Umbria": "oombria", "parmigiana": "parmajahna",
            "Bourdain": "bordain"},
"sources": [
 ("John's of 12th Street, homepage (established 1908)", "https://www.johnsof12thstreet.com/"),
 ("John's of 12th Street, About (red-sauce since 1908, full vegan menu for 15+ years, hosted Bourdain and Joe Coleman for the final episode)", "https://www.johnsof12thstreet.com/about/"),
 ("EV Grieve, John's of 12th Street label (founder John Pucciatti from Bevagna; candle lit 5 Dec 1933 for the end of Prohibition; upstairs speakeasy; ownership history; red neon sign)", "https://evgrieve.com/search/label/John%27s%20of%2012th%20Street"),
 ("Uproxx, the finale review (spaghetti and meatballs and sausage parm with Joe Coleman)", "https://uproxx.com/life/the-last-anthony-bourdain-parts-unknown-lower-eastside"),
 ("Mic, the finale review (Joe Coleman's quote)", "https://www.mic.com/articles/192378/anthony-bourdains-parts-unknown-season-12-finale-is-a-love-letter-to-new-york-the-city-he-called-home"),
 ("Explore Parts Unknown, Bourdain's field notes: Lower East Side (the quoted narration)", "https://explorepartsunknown.com/lower-east-side/bourdains-field-notes-lower-east-side/"),
],
"notes": "The candle date and founder come from EV Grieve quoting the restaurant itself; the restaurant's own site does not mention the candle. The building at 302 E 12th St was listed for sale in Jan 2025; re-check that John's is trading before recording. 'South side' of 12th Street is from the even street number (even = south on Manhattan cross streets).",
},
{
"slug": "bourdain_nyc_04_emilios_ballato",
"title": "Emilio's Ballato",
"subtitle": "East Houston Street, between Mott and Mulberry",
"address": "55 East Houston Street, New York, NY 10012",
"coord": "40.724553, -73.994504",
"body": """\
There are no bookings at Emilio's Ballato, bar a back room for family and old friends. Everyone else waits, rock stars included, and the queue on Houston Street can run to a couple of hours.

You're on the north edge of Nolita, on East Houston Street, between Mott Street and Mulberry Street. Look for a modest shopfront with the name above it, and quite possibly that queue outside. Nothing about the frontage tries very hard. That's deliberate.

The restaurant began as Ballato's, opened in 1956, by most accounts, by a John Ballato, and it's said to have fed Andy Warhol and John Lennon in its day. Around the turn of the nineties it was taken over by Emilio Vitolo, who put his own first name on the door and has run it ever since, these days with his sons, one of them in the kitchen. Emilio sums up the business model in four words: "I am the restaurant." He means it. He's usually there.

Have a look, if you go in, at what's on the tables. The famous one is the veal Antonio, a breaded veal cutlet roughly the size of the plate, and there's mozzarella in carrozza, cheese fried in bread, the way it's done round Naples.

In 2018 Anthony Bourdain had lunch here with Debbie Harry and Chris Stein of Blondie, for the last episode of his show. The talk was about New York in the seventies, when Blondie were just starting out down here. Bourdain put it plainly in his narration: "It seemed, at the time, everybody was a star. And for a while at least it was a golden time."

The interesting bit is this. Emilio's is one of the oldest kinds of restaurant there is: one man, standing in his own dining room, deciding who sits where. No app, no reservation line. On a street that has changed completely around it, that's the thing that hasn't.

[beat]

From here, walk one block south down Mulberry Street to the corner of Prince Street, and you'll find the brick walls of Old St Patrick's Cathedral, New York's first Catholic cathedral, which was here long before any of the restaurants.
""",
"respell": {"Houston": "howston", "Ballato": "ballahto", "Ballato's": "ballahtoes", "Nolita": "nohleeta",
            "Vitolo": "vittolo", "carrozza": "carrotsa", "Bourdain": "bordain"},
"sources": [
 ("Reporter Gourmet, Emilio's Ballato (opened 1956 by John Ballato; Warhol and Lennon; Vitolo took over 1989; no reservations; two-hour waits; veal Antonio; mozzarella in carrozza; sons; 'I am the restaurant')", "https://reportergourmet.com/en/news/8712-emilio-s-ballato-the-italian-restaurant-in-new-york-with-two-hour-waits-outside-it"),
 ("Time Out New York, Emilio's Ballato (55 E Houston, between Mott and Mulberry; Nolita; owner hosts in a private room)", "https://www.timeout.com/newyork/restaurants/emilios-ballato"),
 ("Michelin Guide listing (still listed)", "https://guide.michelin.com/us/en/new-york-state/new-york/restaurant/emilio-s-ballato"),
 ("Explore Parts Unknown, Eat like Bourdain: Lower East Side (lunch with Debbie Harry and Chris Stein)", "https://explorepartsunknown.com/lower-east-side/eat-like-bourdain-lower-east-side"),
 ("Uproxx, the finale review (Italian food and New York in the 70s with Harry and Stein)", "https://uproxx.com/life/the-last-anthony-bourdain-parts-unknown-lower-eastside"),
 ("Explore Parts Unknown, Bourdain's field notes: Lower East Side (the quoted narration)", "https://explorepartsunknown.com/lower-east-side/bourdains-field-notes-lower-east-side/"),
],
"notes": "The 1956 founding and the John Ballato name come from one source, so the script says 'by most accounts'. Vitolo's takeover is given as 1989, 1991 or 1992 depending on the source: 'around the turn of the nineties'. The fan map gives the city as New York; the address is the Nolita/SoHo border. Old St Patrick's is at Mulberry and Prince (one block south). The Michelin page could not be read from here; the restaurant was confirmed open in the Dec 2026 status check.",
},
{
"slug": "bourdain_nyc_05_masa",
"title": "Masa",
"subtitle": "Deutsche Bank Center, Columbus Circle",
"address": "10 Columbus Circle, 4th floor, New York, NY 10019",
"coord": "40.768530, -73.983046",
"body": """\
Somewhere above you, on the fourth floor of a shopping centre, is one of the most expensive meals in America, served at a single counter of pale Japanese cypress.

Stand on Columbus Circle with the statue of Columbus on its column in the middle, and look west, at the two glass towers that fill that side of the circle. That's the Deutsche Bank Center, which most New Yorkers still call the Time Warner Center. Masa is inside, four floors up. There's no grand entrance from the street. You have to go in, past the shops, and up.

The room opened in 2004. It has about twenty-six seats and no windows, and it is quiet in a way very little in Midtown is. The sushi bar is a single piece of hinoki, a Japanese cypress, which is reported to have cost about a quarter of a million dollars. Diners sit along it and the chef decides what they eat. In 2009 the Michelin guide gave it three stars, its highest rating.

The chef is Masa Takayama. He grew up in Kuroiso, a small town north of Tokyo that's now part of Nasushiobara, in a family that sold fish. He spent eight years as an apprentice at Ginza Sushiko in Tokyo, then went to Los Angeles, and came here.

Anthony Bourdain counted him as a friend. In 2016 they went to Japan together for an episode of his show: to Masa's home town, his family, and the places that made him as a cook. Bourdain called that hour "a portrait of an artist and his journey," and of the man himself he wrote: "He is — and always was — different." He was honest about the food, too. Once you've eaten here, he said, "it kind of ruins you for life… even just the rice alone. You can't go back anymore."

What's worth knowing, standing here, is that the most serious meal in the city sits in a building full of shops, with no sign out front. Masa never needed the street to find him.

[beat]

Before you go, cross to the park corner of the circle, where a tall monument with a gilded figure on top marks the edge of Central Park. That's the Maine Monument. Walk in past it, and in about two minutes the noise you've just been standing in will be gone.
""",
"respell": {"Masa": "mahssa", "Takayama": "tahkayahma", "Kuroiso": "kooro eeso", "Nasushiobara": "nasoo shee oh bara",
            "hinoki": "hinnokey", "Ginza": "ginza", "Sushiko": "sushi ko", "Michelin": "mishlan", "Bourdain": "bordain",
            "Deutsche": "doytsha"},
"sources": [
 ("Wikipedia, Masa (restaurant) (opened 2004; fourth floor of the Deutsche Bank Center, 10 Columbus Circle; 26 seats; $260,000 hinoki sushi bar; three Michelin stars from the 2009 guide)", "https://en.wikipedia.org/wiki/Masa_(restaurant)"),
 ("Wikipedia, Masa Takayama (born in Kuroiso, Tochigi; eight-year apprenticeship at Sushiko, Ginza; Los Angeles; New York 2004)", "https://en.wikipedia.org/wiki/Masa_Takayama"),
 ("Time Out New York, Masa (windowless room; fourth floor)", "https://www.timeout.com/newyork/restaurants/masa"),
 ("Explore Parts Unknown, Bourdain's field notes: Masa's Japan (by Bourdain; 'He is — and always was — different'; 'a portrait of an artist and his journey'; Nasushiobara; Ginza Sushiko)", "https://explorepartsunknown.com/masas-japan/bourdains-field-notes-masas-japan/"),
 ("Explore Parts Unknown, Mastering sushi with Masa Takayama (hinoki bar; fish-trade family; the episode shows Masa with family and with Bourdain)", "https://explorepartsunknown.com/masas-japan/sushi-masa-takayama/"),
 ("Fox News, 10 Nov 2016 (Bourdain: 'when you have had Masa it kind of ruins you for life...even just the rice alone')", "https://www.foxnews.com/food-drink/anthony-bourdain-reveals-surprising-favorite-hotspot-for-japanese-cuisine.amp"),
],
"notes": "IMPORTANT: no source shows Bourdain filming at the New York restaurant. His Masa episode was shot in Japan (2016). The script therefore ties this stop to his friendship with Masa and his own words about eating here, and does not claim he filmed here. Kuroiso (Wikipedia) and Nasushiobara (Bourdain's notes) are the same place: Kuroiso merged into Nasushiobara in 2005. Current Michelin status is unclear (sources say three stars from 2009 and two stars more recently), so the script dates the three-star rating to 2009. Prices change; the script avoids a figure.",
},
{
"slug": "bourdain_nyc_06_el_castillo_de_jagua",
"title": "El Castillo de Jagua",
"subtitle": "Rivington Street at Ludlow, Lower East Side",
"address": "113 Rivington Street, New York, NY 10002",
"coord": "40.719825, -73.987834",
"body": """\
In 1981 Debbie Harry sang a line on a Blondie record that went to the top of the American charts: "Fab 5 Freddy told me everybody's fly." Nearly forty years later, the man in that line sat down for lunch in here.

Find the corner where Rivington Street meets Ludlow Street, on the Lower East Side, and look for the name El Castillo de Jagua across the front of a small corner restaurant. It isn't trying to be anything other than what it is.

It's a Dominican kitchen, open from eight in the morning, serving breakfast, lunch and dinner to the neighbourhood. If you're here early, have a look for mangú on the menu: green plantains boiled and mashed, served with fried cheese, salami and eggs. Dominicans call that plate los tres golpes, the three hits, and it's built to see you through to supper. Later in the day it's pernil, slow-roasted pork, rice with pigeon peas, and a glass of morir soñando, orange juice shaken with milk. The name means to die dreaming. There's a second El Castillo on Grand Street, too, and when it was briefly shut over back taxes in 2023, it was open again the very next morning: "We are ready to serve our community."

Fab 5 Freddy, born Fred Brathwaite, painted whole subway trains in the seventies, starred in the hip hop film Wild Style, and in 1988 became the first hip hop presenter on MTV. In 2018 he came here with Anthony Bourdain for the last episode of Bourdain's show. The caption on their photograph says it all: "dirty rice and beans and a chat about the early days of hip-hop and street art in New York."

Bourdain's narration explained why that crowd ended up down here at all: "Rents were cheap, and the neighborhood started to attract a newer, highly energized and creative group of people who wanted to make things."

And here's the thing. A hip hop pioneer and a television chef known all over the world could have had lunch anywhere. They chose a neighbourhood counter where a side of rice still costs a couple of dollars. The rents aren't cheap any more. The rice, more or less, is.

[beat]

From here, walk two blocks north up Ludlow Street to Houston Street, and on the corner you'll find Katz's Delicatessen, which has been slicing pastrami on the Lower East Side since 1888. Same neighbourhood, a different wave of arrivals, and another queue worth joining.
""",
"respell": {"Castillo": "casteeyo", "Jagua": "hwahgwa", "mangú": "mangoo", "tres golpes": "tress golpess",
            "pernil": "pairneel", "morir soñando": "mo reer sonyando", "Brathwaite": "brathwait", "Fab 5": "Fab Five",
            "MTV": "em tee vee", "Katz's": "katses", "Houston": "howston", "Bourdain": "bordain"},
"sources": [
 ("El Castillo de Jagua, own site (113 Rivington St; 'Dominican Favorites on the Lower East Side'; breakfast, lunch and dinner; 8 am opening)", "http://www.castillodejagua.com/"),
 ("El Castillo de Jagua, menu (Mangu with fried Dominican cheese, salami and egg; Tres Golpe; Pernil; Arroz con Guandules (Moro); Morir Soñado milkshake; Arroz Blanco $1.50+)", "https://castillodejagua.com/menu"),
 ("Explore Parts Unknown, Eat like Bourdain: Lower East Side (El Castillo de Jagua, 113 Rivington; lunch date Fab 5 Freddy, hip-hop pioneer)", "https://explorepartsunknown.com/lower-east-side/eat-like-bourdain-lower-east-side"),
 ("Explore Parts Unknown, Bourdain's field notes: Lower East Side (the 'Rents were cheap' narration)", "https://explorepartsunknown.com/lower-east-side/bourdains-field-notes-lower-east-side/"),
 ("Uproxx, the finale review (Instagram caption: dirty rice and beans and a chat about early hip-hop and street art)", "https://uproxx.com/life/the-last-anthony-bourdain-parts-unknown-lower-eastside"),
 ("The Lo-Down, El Castillo de Jagua 2 on Grand Street shuttered for back taxes, reopened next day (May 2023)", "https://www.thelodownny.com/leslog/2023/05/el-castillo-building-on-grand-street-shuttered-by-tax-department.html"),
 ("Wikipedia, Fab Five Freddy (Fred Brathwaite; Fabulous 5 subway painting; Wild Style; first hip-hop VJ on Yo! MTV Raps, 1988; the 'Rapture' lyric)", "https://en.wikipedia.org/wiki/Fab_Five_Freddy"),
 ("OpenStreetMap, El Castillo de Jagua at 113 Rivington Street (the corrected pin)", "https://www.openstreetmap.org/search?query=113%20Rivington%20Street%20New%20York"),
],
"notes": "The fan map's address (117 Ludlow St) was wrong; the pin is now OpenStreetMap's venue point at 113 Rivington. The restaurant's own pages give no founding year or owner, so the script states none. The show's own site names no dish; the dish comes from the Instagram caption quoted by Uproxx, and the script quotes it as the caption. The menu spells the drink 'Morir Soñado'; the script uses the standard Dominican name, morir soñando. 'Rapture' reached number one in the US in 1981 (Wikipedia gives 1980 for the release in one place), so the script dates the chart-topper, not the release. 'Los tres golpes' and the meaning of 'morir soñando' are standard Dominican usage, not from the restaurant's site. Katz's Delicatessen (since 1888) is at Houston and Ludlow, two blocks north. The Uproxx caption keeps its own hyphen in 'hip-hop' as a verbatim quote.",
},
]
