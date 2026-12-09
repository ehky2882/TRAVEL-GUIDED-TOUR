"""The Szeged scripts, from Bourdain's Parts Unknown 'Budapest' (CNN, season 5, first aired 7 June 2015).
The episode's two Szeged stops, both with the cinematographer Vilmos Zsigmond, who was born there.
`python3 build.py tours_szeged` writes the .md / .txt files into drafts/bourdain-szeged/.
See drafts/bourdain-budapest/README.md for the episode's Budapest stops."""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "bourdain-szeged")

EP = ("CNN rush transcript, Anthony Bourdain: Parts Unknown, 'Budapest' (transcript dated 10 June 2015; the Szeged segment, which the transcript spells 'Zagat', read in full)",
      "https://transcripts.cnn.com/show/abpu/date/2015-06-10/segment/01")
EAT = ("Explore Parts Unknown, Eat like Bourdain: Budapest (Öreg Korössy Halászcsárda, 6723 Szeged, Sárga Üdülőtelep 262; Bourdain had halászlé, bread, beer; lunch date Vilmos Zsigmond)",
       "https://explorepartsunknown.com/budapest/eat-like-bourdain-12")
CUFF = ("Explore Parts Unknown, Bourdain, off the cuff: Budapest (CNN's own cleaned-up quotations, including 'Reflecting on Zsigmond's craft')",
        "https://explorepartsunknown.com/budapest/bourdain-off-the-cuff-budapest/")
NOTES = ("Explore Parts Unknown, Bourdain's field notes: Budapest (Zsigmond shot McCabe & Mrs. Miller, The Deer Hunter, Deliverance, Close Encounters of the Third Kind)",
         "https://explorepartsunknown.com/budapest/bourdains-field-notes-budapest/")
FEST = ("Zsigmond Vilmos Film Festival, Vilmos Zsigmond (born Szeged 16 June 1930, lived there until 20; Oscar; honorary citizen of Szeged 2004; his memories of Széchenyi Square and its plane trees)",
        "https://zsigmondvilmosfilmfest.com/en/festival/vilmos-zsigmond")

BOURDAIN = {"Bourdain": "bordain", "Bourdain's": "bordain's"}
ZS = {"Vilmos Zsigmond": "vil mosh zhig mond", "Zsigmond": "zhig mond", "Zsigmond's": "zhig mond's", "Vilmos": "vil mosh"}
SZ = {"Szeged": "seh ged", "Tisza": "tissa"}

TOURS = [
{
"slug": "bourdain_szeged_01_oreg_korossy",
"title": "Öreg Kőrössy Fish Restaurant",
"subtitle": "Öreg Kőrössy Halászcsárda, fish soup on the Tisza",
"address": "Sárga üdülőtelep 262, 6723 Szeged",
"coord": "46.255843, 20.182588",
"body": """\
Somewhere on the wall of this restaurant is a plaque showing how high the Tisza rose in the great flood of the early seventies. Have a look for it. This place has spent nearly a century beside that river.

This is the Öreg Kőrössy, the Old Kőrössy, out among the riverside holiday plots a few kilometres from the centre of Szeged. In front of you, the restaurant, with its terraces running down behind it towards the water. If you can see the Tisza beyond, you're in the right place.

József Kőrössy and his son opened a fishermen's tavern here at the start of the 1930s. A few years later a boy of about seven started coming with his father. That boy was Vilmos Zsigmond, who grew up to shoot The Deer Hunter, and won an Oscar for Close Encounters of the Third Kind. In January 2015 he brought Anthony Bourdain back here. "In many ways," Bourdain said, "Vilmos Zsigmond's career as one of the great cinematographers in film history begins here in Szeged."

His father, Zsigmond remembered, was a busy man, but he loved this place and he loved the fish soup. After lunch they'd swim in the river. At night there was music.

The soup is halászlé, fishermen's soup, and Szeged makes it the Tisza way. The fish is cooked down and strained into a thick red broth, thick enough, they say, for a spoon to stand up in it. The pieces of fish go in only at the very end, so they stay tender. Bourdain described it as "pike from the river, simmered low and slow in a rich fish stock with a healthy amount of onions and the near ubiquitous but always good paprika." His first thought, quite sensibly, was bread.

[beat]

Here's what I find rather moving. Zsigmond's happy childhood here ended with the war, and Bourdain asked him what growing up through times like that teaches you. "It's about survival, actually," he said. This place survived too. It got through the war, being taken over by the state, and the flood, and it has been back in private hands since 1993. The soup never left the menu. Zsigmond died at the start of 2016, barely a year after this lunch.

If you're staying to eat, ask for a table on the terrace, nearest the water. And if you've time in town afterwards, the old cinema where Zsigmond saw his first films is still showing them, on Vaszy Viktor Square in the centre of Szeged.
""",
"respell": {**BOURDAIN, **ZS, **SZ, "Öreg Kőrössy": "ur reg kur roshy", "Kőrössy": "kur roshy", "József": "yo zhef",
            "halászlé": "hollass lay", "Vaszy Viktor": "vossy victor"},
"sources": [
 EP, EAT, NOTES, FEST,
 ("Öreg Kőrössy Halászcsárda, official site, Rólunk (József Kőrössy and his son opened the csárda in the early 1930s on the Tisza bank at Sárga; Kőrössy fish soup and fish paprikash on the menu ever since; a plaque on the building's wall marks the water level of the great flood of 1970-71, after which the already nationalised csárda was extended; in the present owners' hands since 1993; covered and open terrace running down to the Tisza; live music winter and summer)", "https://oregkorossy.hu/"),
 ("Tourinform Szeged, Öreg Kőrössy Fish Restaurant (opened 1930; fish soup, Kőrössy fish paprika, grilled fish; terrace running down to the Tisza; hours Sun-Thu 11:00-22:00, Fri 11:30-23:00, Sat 11:00-23:00; tel +36 62 495 481)", "https://szegedtourism.hu/?p=3781"),
 ("Hello Hungary, Öreg Kőrössy Halászcsárda (József Kőrössy and his son opened it in 1930; Jr. Tibor Kiss and his team today; terrace overlooking the Tisza; live music)", "https://hellohungary.hu/en/gastronomy/oreg-korossy-halaszcsarda"),
 ("Hello Hungary, In search of the authentic fisherman's soup (Tisza style is strained; 'the soup is only properly cooked if a spoon can stand upright in it'; bread the perfect accompaniment; in Szeged the fish on the plate is cooked only briefly at the end, so it is more tender; names Öreg Kőrössy)", "https://hellohungary.hu/en/did-you-know/countrywide/hospitality/gastronomy-workshop/hungarian-style/in-search-of-the-authentic-fishermans-soup"),
 ("Belvárosi Mozi, Termeink (Zsigmond, 16 June 1930 to 1 January 2016; Oscar 1978 for Close Encounters of the Third Kind)", "https://www.belvarosimozi.hu/termeink"),
 ("Nominatim/OSM: Öreg Kőrössy Halászcsárda, Sárga üdülőtelep 262 (46.2558428, 20.1825881), used as the pin", "https://www.openstreetmap.org/search?query=%C3%96reg%20K%C5%91r%C3%B6ssy%20Hal%C3%A1szcs%C3%A1rda"),
],
"notes": "Bourdain's 'career... begins here' line: the rush transcript reads 'one of the great cinematography in film history begins here in Zagat, about 200 kilometers south of Budapest'; the script makes 'cinematography' 'cinematographers', corrects 'Zagat' to Szeged, and leaves out the distance (Szeged is about 170 km from Budapest). The pike line adds 'a' before 'healthy amount'. 'About seven', the father who loved the place and the soup, swimming after lunch and music at night are Zsigmond's own words in the episode, paraphrased; the script leaves out his word for the musicians. 'His first thought was bread' paraphrases Bourdain's on-camera 'need some bread for this, for sure'. 'It's about survival, actually' is verbatim. Opening date: the restaurant's own site says the early 1930s, Tourinform and Hello Hungary say 1930. The flood: the site says the plaque marks the 1970-71 flood level; the script says 'the early seventies'. The plaque's exact position on the wall is not stated; the script asks the listener to look for it. 'Taken over by the state' renders the site's 'already nationalised csárda'. Zsigmond died on 1 January 2016; the episode was filmed in January 2015 (We Love Budapest, 9 June 2015). The Belvárosi Mozi is about 2.5 km west of the restaurant.",
},
{
"slug": "bourdain_szeged_02_belvarosi_mozi",
"title": "Belvárosi Mozi",
"subtitle": "The City Centre Cinema, where Vilmos Zsigmond saw his first films",
"address": "Vaszy Viktor tér 3, 6720 Szeged",
"coord": "46.253043, 20.151112",
"body": """\
On the sixth of June 1930, this cinema showed Szeged its first talking picture. Ten days later, in this same city, Vilmos Zsigmond was born.

The building in front of you is the Belvárosi Mozi, the City Centre Cinema, on Vaszy Viktor Square in the middle of Szeged. Its next-door neighbour, a few steps away, is the National Theatre. If you can read Belvárosi Mozi over the entrance, you're in the right place.

It opened in September 1920, an Art Deco palace designed by a local architect, Endre Sebestyén, with seats for twelve hundred and a proper stage, so it could take plays and concerts as well as films. The cinema will tell you it's the only one in Hungary that was built as a cinema and has been showing films, without any long break, ever since.

Zsigmond grew up to be one of the great cinematographers. McCabe and Mrs. Miller, Deliverance, The Deer Hunter, and an Oscar for Close Encounters of the Third Kind. When he brought Anthony Bourdain to Szeged in January 2015, this was one of the places he chose. Bourdain called it "a very special place for a boy growing up during wartime: the movie house where he saw his first films." Asked what he remembered seeing here, Zsigmond named Chaplin's The Great Dictator. "Films could be inspiring," Bourdain said, "but they could be dangerous."

One more thing. The biggest hall inside is the Zsigmond Vilmos hall, named after him, with one of the largest screens in the country, fifteen metres across. The cinema says he was proud that the room where he saw his first film as a small child carried his name.

[beat]

And that's the question Bourdain kept circling on this trip. "Do we emerge fully formed with a god-given eye for pictures," he asked, "or are we the end result of all the things we've seen?" Standing here, I know which way I lean. Somewhere in that dark room, a boy from Szeged was learning how light falls.

Before you go, walk a couple of minutes west to Széchenyi Square, the big green square with the town hall on it. It was one of the things Zsigmond said he never forgot about growing up here: the square, and its plane trees.
""",
"respell": {**BOURDAIN, **ZS, **SZ, "Belvárosi Mozi": "bell vah roshy mozzy", "Vaszy Viktor": "vossy victor",
            "Endre Sebestyén": "en dreh sheb esh tyain", "Széchenyi": "say chen yee", "Art Deco": "art decko",
            "god-given": "god given"},
"sources": [
 EP, CUFF, NOTES, FEST,
 ("Belvárosi Mozi, Mozitörténet (opened 8 September 1920; designed by the Szeged architect Endre Sebestyén, not the Budapest architect Tibor Szivessy; 'one of the most beautiful art deco palaces in the country'; 700 seats in the stalls and 500 in the balcony and boxes; stage with trapdoor and fly tower; Szeged's first sound-film screening on 6 June 1930; 'today the only one in Hungary originally built as a cinema, with films running since 1920 without major interruption'; centenary 8 September 2020)", "https://www.belvarosimozi.hu/mozitortenet"),
 ("Belvárosi Mozi, Termeink (the largest hall is named for Zsigmond; 'he was proud that the hall where he saw his first film as a small child bears his name'; 332 + 180 seats; screen 15 x 6.5 m, 'one of the largest in the country')", "https://www.belvarosimozi.hu/termeink"),
 ("Belvárosi Mozi, home page (programme for 9 December 2026 lists screenings in the Zsigmond Vilmos terem: open)", "https://www.belvarosimozi.hu/"),
 ("Nominatim/OSM: Belvárosi Mozi (46.2530431, 20.1511120); Vaszy Viktor tér 3 (46.2533004, 20.1513049); Szegedi Nemzeti Színház (46.2535975, 20.1517234); Széchenyi tér (46.2538047, 20.1490201)", "https://www.openstreetmap.org/search?query=Belv%C3%A1rosi%20Mozi%20Szeged"),
],
"notes": "The 'very special place' line is from the rush transcript ('Through it all for Vilmos, there was this place, however, a very special place for a boy growing up during wartime, the movie house where he saw his first films'); the script quotes from 'a very special place' and turns the comma into a colon. The Chaplin answer is Zsigmond's ('My probably best experience in my life, I was in Hungary, see \"Chaplin the Dictator\"') given in answer to 'So what memorable films did you see in this theater?'; the script says only that he named it. 'Films could be inspiring, but they could be dangerous' is verbatim. Bourdain says on camera 'This theater, by the way, is now named in his honor'; strictly, it is the largest hall that carries his name, which is what the script says. The closing question is from Explore Parts Unknown's off-the-cuff page, cut after 'all the things we've seen'. Zsigmond was born in Szeged on 16 June 1930 (festival site; the cinema's own page gives the same date). 'Twelve hundred seats' is the 1920 capacity (700 + 500); today's main hall has 332 + 180. The listener's view of the National Theatre: OSM puts it about 60 m north-east of the cinema; check on site. Széchenyi Square is about 170 m west; the town hall stands on it.",
},
]
