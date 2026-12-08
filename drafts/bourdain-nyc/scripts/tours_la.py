"""The Los Angeles scripts, from Bourdain's two Parts Unknown Los Angeles episodes:
'Koreatown' (CNN, 21 April 2013, season 1) and 'Los Angeles' (CNN, 30 April 2017, season 9).
Clean text is authored here; `python3 build.py tours_la` writes the .md / .txt files into
drafts/bourdain-la/ and derives the TTS-safe versions."""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "bourdain-la")

EP2013 = ("CNN transcript, Anthony Bourdain: Parts Unknown, 'Exploring Koreatown in Los Angeles', aired 21 April 2013 (rush transcript; all quoted lines read here)",
          "https://transcripts.cnn.com/show/abpu/date/2013-04-21/segment/01")
EP2017 = ("Internet Archive TV News, the CNN broadcast of Parts Unknown 'Los Angeles', 30 April 2017, closed captions (all quoted lines read here; CNN posted no transcript for this episode)",
          "https://archive.org/details/CNNW_20170501_010000_Anthony_Bourdain_Parts_Unknown")
FACTS2017 = ("Explore Parts Unknown, Fact sheet: Mexican Los Angeles (venues, addresses, what Bourdain ate, sidekicks)",
             "https://explorepartsunknown.com/los-angeles/fact-sheet-mexican-los-angeles/")
NOTES2017 = ("Explore Parts Unknown, Bourdain's field notes: Los Angeles (Sep 2017)",
             "https://explorepartsunknown.com/los-angeles/bourdains-field-notes-los-angeles/")
LAMAG = ("LA Magazine, Bourdain's Los Angeles: what's still standing (Jul 2026: status of every stop in both episodes)",
         "https://lamag.com/food/an-angelenos-guide-to-anthony-bourdains-los-angeles/")

BOURDAIN = {"Bourdain": "bordain", "Bourdain's": "bordain's"}

TOURS = [
{
"slug": "bourdain_la_01_koreatown_plaza",
"title": "Koreatown Plaza",
"subtitle": "Western Avenue at James M. Wood Boulevard, Koreatown",
"address": "928 South Western Avenue, Los Angeles, CA 90006",
"coord": "34.055130, -118.308815",
"body": """\
For three days in the spring of 1992, the roof of the building in front of you was a command post.

Western Avenue, at the corner of James M. Wood Boulevard. The big shopping centre here is Koreatown Plaza. Stand back far enough on the pavement to see the roofline, because that's where this story happens.

In 2013 Anthony Bourdain came up here with the chef Roy Choi, the man behind the Kogi taco trucks. Choi was twenty-two in 1992, and he'd stood on this roof. "This was the command post," he told Bourdain. "From here, you know you could look and you could see if fires were going on."

Here's the background. On the twenty-ninth of April, 1992, four Los Angeles police officers were acquitted of beating Rodney King, and the city erupted. Korean families had been arriving since the late sixties, and many had opened shops, groceries and dry cleaners in neighbourhoods the big chains had left alone. Those shops were in the path. Choi remembered calling the emergency line and getting no answer. "I was here all three days. I didn't see any cops."

Bourdain's verdict was blunt: "Koreatown was left to its own devices." So the shopkeepers organised from up there, with radios and patrols. Choi was careful about what that meant: "All that was happening was just don't break down my store."

More than fifty people died across the city, and over two thousand Korean-owned businesses were looted, damaged or destroyed.

[beat]

And yet, as Bourdain put it: "Today, Koreatown is bigger and better and forever changed by what happened in 1992." He also drew the map for us. Third Street to the north, Olympic Boulevard to the south, Vermont Avenue to the east, and Western, this street, to the west. You're standing on its edge.

If you fancy a walk, head north up Western for about ten minutes to Wilshire Boulevard. On the corner is the Wiltern, a blue-green terracotta Art Deco theatre from 1931, named for the two streets it stands on. It was nearly demolished once, too, and people saved it.
""",
"respell": {**BOURDAIN, "Kogi": "koh ghee", "Choi": "choy", "Wiltern": "wil turn", "Wood": "wood",
            "terracotta": "terra cotta", "Deco": "decko"},
"sources": [
 EP2013,
 ("NBC News, 25 years after the LA riots, Koreatown finds strength (2017: April 29 to May 4, 1992; more than 50 died; over 2,200 Korean-owned businesses looted, destroyed or damaged)", "https://www.nbcnews.com/news/asian-america/25-years-after-la-riots-koreatown-finds-strength-saigu-legacy-n749081"),
 ("Los Angeles Conservancy, The Wiltern and Pellissier Building (1931, blue-green terra cotta, Wilshire and Western, saved from demolition)", "https://www.laconservancy.org/locations/wiltern-and-pellissier-building"),
 LAMAG,
 ("Nominatim/OSM: Koreatown Plaza, 928, James M Wood Boulevard (34.05513, -118.30863), matches the pin", "https://www.openstreetmap.org/search?query=Koreatown%20Plaza"),
],
"notes": "Every quotation is from the CNN rush transcript. That transcript says 'Korean town'; the script writes 'Koreatown'. Bourdain's own figures in the episode, 58 dead and 'only a quarter of Korean-owned businesses survived', are NOT used; the script uses NBC's sourced figures instead (more than 50 dead, over 2,200 businesses). Choi's line about the police perimeter being on Rodeo Drive is left out: it is his claim, not something we can check. The 1965 Immigration Act appears in the episode; the script says 'since the late sixties' to keep it simple. Choi called '911'; the script says 'the emergency line' so no number needs reading. The roof is not public, so the script keeps the listener on the pavement. The Wiltern's name is from Wilshire + Western (LA Conservancy names both streets; the theatre opened as Warner Bros' Western Theatre). Walking time is about 700 m north.",
},
{
"slug": "bourdain_la_02_jollibee_beverly",
"title": "Jollibee",
"subtitle": "Beverly Boulevard, Koreatown",
"address": "3821 Beverly Boulevard, Los Angeles, CA 90004",
"coord": "34.076540, -118.292950",
"body": """\
In there, Anthony Bourdain once took a photograph of a Filipino fast-food dessert and called it "oddly beautiful."

Beverly Boulevard, on the north edge of Koreatown. Look for the red and yellow sign with the grinning bee. That bee has been the logo since 1978, the year the first Jollibee opened in Quezon City, in the Philippines. It had started three years earlier as an ice cream parlour run by Tony Tan Caktiong and his family. The first American branch came in 1998, up in Daly City, near San Francisco.

Bourdain came here in 2013 with the chef Roy Choi, who chose it to make a point. Filipino food, Choi said, was where Korean food had been a few years earlier: proud, delicious, and underrated outside its own community. "They're going through what we went through."

They ordered three things. An Aloha burger, which has pineapple in it. "Hence the aloha," said Bourdain. "That's a very tasty burger. Nice char." A Spam sandwich called the Little Big Bite. And a halo-halo, which is the dessert he couldn't stop talking about.

Halo-halo means, more or less, mix-mix. Bourdain dug down through it on camera: red beans, white beans and chickpeas, cubes of red and green jelly, young coconut, shaved ice, "and is that flan?" And then, simply: "I love it."

Here's what I like about this scene. Bourdain had eaten almost everywhere by then, and still, most of this was new to him. Choi called it "fast food, but it's made like just a single family-owned restaurant." And Bourdain, after a few mouthfuls, said the most honest thing a food writer can say.

[beat]

"Wow, there's so much I don't know."

If you've room for one more stop from the same episode, walk about ten minutes due south to Third Street. The Monte Carlo is a small dive bar there, the one with the sign Bourdain loved. It opens in the evening, and bring cash.
""",
"respell": {**BOURDAIN, "Jollibee": "jolly bee", "Quezon": "kay zon", "Caktiong": "cak tee ong", "Tan": "tan",
            "Choi": "choy", "halo-halo": "hah lo hah lo", "Halo-halo": "Hah lo hah lo", "Spam": "spam",
            "Daly": "day lee", "Monte Carlo": "monty carlo"},
"sources": [
 EP2013,
 ("Wikipedia, Jollibee (bee logo since 1978; 1975 Magnolia ice cream parlour in Cubao, Quezon City, by Tony Tan Caktiong's family; first Jollibee 1978; first US branch Daly City 1998)", "https://en.wikipedia.org/wiki/Jollibee"),
 LAMAG,
 ("Nominatim/OSM: Jollibee, Beverly Boulevard (34.07655, -118.29293), matches the pin", "https://www.openstreetmap.org/search?query=Jollibee%20Beverly%20Boulevard"),
 ("Nominatim/OSM: Monte Carlo, 3514 West 3rd Street (34.06893, -118.29223), about 850 m due south", "https://www.openstreetmap.org/search?query=Monte%20Carlo%203514%20West%203rd%20Street"),
],
"notes": "Bourdain's full line was 'It makes no goddamned sense at all. I love it.' The script quotes only 'I love it' rather than alter his words; restore the whole line if you want it. The halo-halo layers are from the transcript; 'shaved eye' there is a transcription slip for shaved ice, and 'jell-o' is written as jelly. 'Halo-halo means mix-mix' is general Tagalog usage, not from the episode. Choi's 'They're going through what we went through' and the 'family-owned' line are his words from the transcript. LA Magazine says Bourdain came here with David Choe; the CNN transcript shows it was Roy Choi, and the script follows the transcript. Jollibee's company history is from Wikipedia, which cites the company: the official site returned 404. The Monte Carlo's evening hours and cash-only rule come from Time Out and LAist listings, not the episode. Re-check them before recording.",
},
{
"slug": "bourdain_la_03_myung_in_dumplings",
"title": "Myung In Dumplings",
"subtitle": "West Olympic Boulevard, Koreatown",
"address": "3109 West Olympic Boulevard, Suite D, Los Angeles, CA 90006",
"coord": "34.052878, -118.303501",
"body": """\
The artist David Choe found this place through his mother, who used to leave bags of these dumplings outside his door. "Because," he explained, "she's not let in my house."

Olympic Boulevard, the main drag of Koreatown, in one of the mini-malls that line it. Bourdain's description when he arrived, in 2013, was "another mini mall among many." Find the shopfront that says Myung In Dumplings and look through the window. With any luck someone will be folding.

Choe had to work to get the name out of her. "My mom likes to withhold information. I finally got it out of her." Bourdain filled in the rest. Myung In opened here on Olympic in 2007, making dumplings that sit somewhere between Korean and Chinese, each plate made by hand to order. Its owner is Korean, by way of north-east China.

Now, the thing to order. The king dumpling. Bourdain described it with real admiration: "Thick dough, stuffed to the gills with pork, kimchi, vegetables, precisely made, weighed and crimped. Steam until soft, eat." Then he picked one up. "Wow, nearly the size of your head." Choe said he ate them like pizza, cold, the next day.

There were the smaller mandu too, with thinner skins and red chilli paste, and a sweet one Choe called the dessert dumpling. Bourdain's review was short: "Boy, these are delicious."

And here's the curious bit. Choe swore that every time he came, the place was empty. "I don't understand how they're open. They're the best dumpling you've ever had." That was the Koreatown Bourdain kept finding. The best of it wasn't on any list. It was in a strip mall, and you heard about it from somebody's mother.

[beat]

It seems the word got out. Myung In is still here, and it's opened more branches across Southern California since.

When you've eaten, walk west along Olympic to Western Avenue, and a block north to James M. Wood Boulevard. Koreatown Plaza is on the corner, and it has a story of its own from 1992.
""",
"respell": {**BOURDAIN, "Myung In": "mee yung in", "Choe": "chay", "mandu": "mahn doo", "kimchi": "kim chee",
            "chilli": "chilly", "Wood": "wood", "mini-mall": "mini mall", "mini-malls": "mini malls"},
"sources": [
 EP2013,
 LAMAG,
 ("Nominatim/OSM: 3109 West Olympic Boulevard (34.05282, -118.30343), matches the pin; the same mini-mall also holds Ham Hung", "https://www.openstreetmap.org/search?query=3109%20West%20Olympic%20Boulevard"),
 ("Nominatim/OSM: Koreatown Plaza, 928, James M Wood Boulevard, about 650 m away", "https://www.openstreetmap.org/search?query=Koreatown%20Plaza"),
],
"notes": "All quotes are from the CNN rush transcript. It gives the founder's name as 'Yu Jin (ph)', meaning spelled phonetically, so the script does not use the name. It says she came 'by way of Shenyang province in China'. Shenyang is a city in Liaoning province, so the script says 'north-east China'. 'Mandu (ph)' is the generic Korean word for dumpling. That the shop is still open and has expanded is from LA Magazine (Jul 2026). LA Magazine is the only recent source, and the CSV called the evidence weak, so re-check it is open before recording. The dumplings bag detail paraphrases Choe ('order all these dumplings and leave them on my door').",
},
{
"slug": "bourdain_la_04_monte_carlo_bar",
"title": "Monte Carlo Bar",
"subtitle": "West Third Street, Koreatown",
"address": "3514 West 3rd Street, Los Angeles, CA 90020",
"coord": "34.068868, -118.292240",
"body": """\
"If that sign does not sing to you, then we cannot be friends." Anthony Bourdain said that about the sign above you.

West Third Street, the northern edge of Koreatown. This is the Monte Carlo, a dive bar of the old school: one small room, cash only, the sort of place that has simply kept going for decades. Before you do anything else, look up at the sign. That's the one.

Bourdain came here in 2013, straight from a plate of dumplings, with the artist David Choe. He liked it before he'd sat down. "I like this place already. Good signage. That's important." Choe agreed: "The sign's awesome."

The odd thing is that Choe barely drinks. He said so on camera: "I don't really drink. Just falling to peer pressure here, just to be one of the cool guys." But his friends were waiting inside, and Bourdain described them, rather fondly, as "a very thirsty and diverse bunch."

That episode was about what Choe and Roy Choi called being a bad Korean. The children of immigrant parents, expected to become doctors or lawyers, who became artists and cooks instead. In this bar, Choe's friends showed Bourdain the punishments they'd been given as children, holding a stress position for up to an hour, and they could still drop into it without thinking. Bourdain said he'd noticed that all his Korean friends, however successful, "seemed strangely haunted by something", and that night he began to see what.

[beat]

Then they raised their glasses. "Cheers," said Bourdain. "Koreans gone bad." And Choe, the man who doesn't drink, gave him the verdict: "You're Korean now officially."

Before you go, walk the few steps to Vermont Avenue and a block south to Fourth Street. That's the Koreatown Sizzler, where Choe took Bourdain to the salad bar earlier in the same episode. For a lot of Koreans, Choe said, "it's the best food in Koreatown." He was only half joking.
""",
"respell": {**BOURDAIN, "Monte Carlo": "monty carlo", "Choe": "chay", "Choe's": "chay's", "Choi": "choy",
            "Sizzler": "sizzler"},
"sources": [
 EP2013,
 LAMAG,
 ("Time Out Los Angeles, Monte Carlo Bar (3514 W 3rd St, cash-only Koreatown dive kept going for decades)", "https://www.timeout.com/los-angeles/bars/monte-carlo-bar"),
 ("LAist, the best dive bars in Los Angeles (Monte Carlo: one small room on 3rd St near Vermont; bring cash)", "https://laist.com/news/food/best-dive-bars-in-los-angeles"),
 ("Nominatim/OSM: Monte Carlo, 3514 West 3rd Street (34.06893, -118.29223), matches the pin", "https://www.openstreetmap.org/search?query=Monte%20Carlo%203514%20West%203rd%20Street"),
],
"notes": "The CNN transcript does not name the bar. LA Magazine (Jul 2026) ties Bourdain's 'If that sign does not sing to you' line to the Monte Carlo at 3514 W 3rd St and says the sign is still there. That is the identification used. The stress position: a friend in the transcript says '45 minutes to an hour', rendered as 'up to an hour'. Choe's 'bad Korean' framing and the doctor/lawyer expectation are Roy Choi's words in the transcript. The Sizzler is at 400 S Vermont Ave per LA Magazine, about 200 m from the bar. The Sizzler quote is Choe's, from the transcript. The script deliberately does not describe the sign's design, because no source does.",
},
{
"slug": "bourdain_la_05_cielito_lindo",
"title": "Cielito Lindo",
"subtitle": "The north end of Olvera Street, El Pueblo",
"address": "E-23 Olvera Street, Los Angeles, CA 90012",
"coord": "34.058003, -118.237385",
"body": """\
This little stand has been making taquitos at the top of Olvera Street since 1934, and when Anthony Bourdain came in 2017, his description of them was hard to improve on: "Rolled up, fried, smothered in avocado sauce."

Olvera Street, at its northern end, by Cesar Chavez Avenue. Look for the small stand called Cielito Lindo, and very likely a queue. The thin green sauce over everything is the avocado sauce, and it's been the house signature for generations.

The story starts in the 1920s, when Aurora Guerrero came here from Zacatecas, in Mexico, with three small children. She sold taquitos from a wooden cart and, in time, got this stand. Her great-grandchildren run it now, with the same recipe.

Bourdain sat down here with two guests. Al Madrigal, the comedian, and Gustavo Arellano, then the editor of the OC Weekly. The question for the afternoon was a big one: how Mexican do you have to be? Madrigal admitted his Spanish is close to non-existent, and that he gets teased for it. Arellano explained the word pocho, for a Mexican-American who's supposed to have lost touch with his roots. Arellano wrote afterwards that Bourdain "quickly devoured" the taquitos.

It was here, too, that the conversation turned to who could possibly unite Mexican America. The answer they landed on was the actor Danny Trejo. Bourdain was delighted: "I would totally vote for him. He looks good with his shirt off. Donald Trump can't say that."

What's worth knowing, standing here, is how close this stand came to the end. In May 2026, rising costs and empty streets forced Cielito Lindo to close. About a thousand people gave more than fifty-three thousand dollars, and after six weeks it reopened.

[beat]

When you've got your plate, walk down Olvera Street towards the Plaza and look for the Avila Adobe on your left as you go. Built in 1818, it's the oldest house still standing in Los Angeles, and it's been on this street longer than the taquitos.
""",
"respell": {**BOURDAIN, "Cielito Lindo": "see eh lee toe leen doe", "Olvera": "ol vair ah", "taquitos": "ta keetos",
            "Cesar Chavez": "say zar chah vez", "Aurora": "a roar ah", "Guerrero": "geh rare oh", "Zacatecas": "zacka tay cus",
            "Madrigal": "mad ree gal", "Arellano": "ah reh yah no", "pocho": "poe cho", "Trejo": "tray ho",
            "Avila": "ah vee la", "OC": "oh see", "Mexican-American": "Mexican American"},
"sources": [
 EP2017,
 FACTS2017,
 ("OC Weekly, Gustavo Arellano on appearing in the episode (1 May 2017: Cielito Lindo with Al Madrigal; Bourdain 'quickly devoured' the taquitos; pocho; Madrigal's Spanish)", "https://www.ocweekly.com/?p=102669"),
 ("LA Magazine, Cielito Lindo reopens (2026: closed in May, GoFundMe of over $53,000 from about 1,000 people, reopened after six weeks; Aurora Guerrero's great-grandchildren run it)", "https://lamag.com/news/historic-los-angeles-taquito-stand-cielito-lindo-reopens-after-outpouring-of-community-support/"),
 ("Cielito Lindo, official site ('The Original Taquitos, Since 1934'; avocado sauce; four generations; Aurora Guerrero's wooden carrito)", "https://cielitolindo.org/"),
 ("Chowhound, Bourdain's favourite LA restaurants (Aurora Guerrero left Zacatecas in the 1920s with three small children)", "https://chowhound.com/1742416/anthony-bourdain-favorite-restaurants-in-los-angeles"),
 ("Wikipedia, Avila Adobe (built 1818, oldest standing residence in Los Angeles, on Olvera Street)", "https://en.wikipedia.org/wiki/Avila_Adobe"),
 ("Uproxx, Bourdain's LA food tour (Cielito Lindo 'right at the top of the street')", "https://uproxx.com/life/parts-unknown-la-food-review"),
],
"notes": "No CNN transcript exists for the 2017 episode, so quotes come from the broadcast closed captions on the Internet Archive. Those are live captions with typos. 'Rolled up, fried, smothered in avocado sauce' and 'I would totally vote for him... Donald Trump can't say that' read cleanly in the captions. The vote line also appears on the official Explore Parts Unknown fact sheet, which adds 'Bill Clinton can't say that'. The captions place it at this table, which is why it is here and not only in the Trejo's tour. Remezcla places it 'before heading to Trejo's Cantina'. 'Quickly devoured' is Arellano's own phrase. 'Pocho' is glossed from the fact sheet's Lingo section, softened from its 'literally rotten'. Founding: the official site says 'since 1934'; LA Magazine says Aurora Guerrero's cart began 'in the early 1930s'. Address: the fact sheet says 23 Olvera St; OSM puts Cielito Lindo, 23 Olvera Street, at the pin. The Avila Adobe is south of the stand, down Olvera Street; left or right depends on which side the listener walks, so re-check 'on your left' on site.",
},
{
"slug": "bourdain_la_06_trejos_cantina",
"title": "Trejo's Cantina",
"subtitle": "Cahuenga Boulevard, Hollywood",
"address": "1556 North Cahuenga Boulevard, Los Angeles, CA 90028",
"coord": "34.099487, -118.328981",
"body": """\
When Anthony Bourdain sat down here in 2017, the place hadn't even opened yet. "Grand opening is still a few days away," he explained, "but I thought since I'm in town I'd advise Danny on the new menu."

Cahuenga Boulevard, in Hollywood, just north of Sunset. This is Trejo's Cantina, and the Danny is Danny Trejo, the actor with the moustache and the tattoos, who has played a great many hard men. Find the sign, and if the doors are open, have a look at the room.

Bourdain admitted he came in doubtful. Can a movie star run a good restaurant? Then the food arrived. Jidori chicken in a chipotle cream. Charred branzino with summer squash and poblano peppers. Crispy pork tacos with black garlic mole and uni. "This is delicious," he said. Trejo explained why so much of it was light: he wanted food that was good for people and still tasted good. Bourdain's verdict: "Clean, healthier, lighter, locally sourced versions of classics are not exactly what I'd expected." He promised, too, to make no rude cracks about vegan tacos. "To be fair, he's like the nicest guy in the world."

The life story is worth hearing. Trejo was born in Echo Park, here in Los Angeles, and spent much of his early life in and out of prison. In 1968, inside, he made a vow and stopped. He came out a drug counsellor, and it was on a call to help someone on a film set that he met the writer Eddie Bunker, an old friend from prison. That's how he got his first job in films: teaching an actor to box. He's made hundreds since.

And here's what he told Bourdain, which is the whole thing, really.

[beat]

"Everything good that has happened to me has happened as a direct result of helping someone else."

Earlier in the same episode, over taquitos on Olvera Street, Bourdain had said of Trejo: "I would totally vote for him." If you'd like to see where Hollywood keeps its own heroes, walk two blocks north on Cahuenga to Hollywood Boulevard and the stars on the pavement of the Walk of Fame.
""",
"respell": {**BOURDAIN, "taquitos": "ta keetos", "Olvera": "ol vair ah", "Trejo's": "tray ho's", "Trejo": "tray ho", "Cahuenga": "ka hwen ga", "Cantina": "can teena",
            "Jidori": "jee dor ee", "chipotle": "chi poat lay", "branzino": "bran zee no", "poblano": "poe blah no",
            "mole": "moe lay", "uni": "oo nee", "Bunker": "bunker", "Echo Park": "echo park"},
"sources": [
 EP2017,
 FACTS2017,
 ("Remezcla, Parts Unknown takes a deep look at LA's Mexican food (the vote quote, 'before heading to Trejo's Cantina')", "https://remezcla.com/film/anthony-bourdain-parts-unknown-latino-los-angeles/"),
 ("The Hollywood Partnership, Trejo's Cantina listing (1556 Cahuenga Blvd)", "https://hollywoodpartnership.com/go/trejos-cantina"),
 LAMAG,
 ("Chowhound, Bourdain's favourite LA restaurants (Trejo's Tacos founded 2016)", "https://chowhound.com/1742416/anthony-bourdain-favorite-restaurants-in-los-angeles"),
 ("US Census geocoder: 1556 N Cahuenga Blvd (34.09900, -118.32945), about 60 m from the pin", "https://geocoding.geo.census.gov/geocoder/"),
],
"notes": "Quotes are from the broadcast captions, where they read cleanly: 'grand opening...', 'This is delicious', 'Clean, healthier...', 'he's like the nicest guy in the world' and 'Everything good that has happened...'. The dish list is from the official fact sheet. The captions read 'pork tacos with black garlic and uni', and the fact sheet says 'black mole and uni'; the script uses 'black garlic mole and uni', matching the CSV note. The 'no rude cracks about vegan tacos' line is paraphrased: the fact sheet's version is profane. Trejo's '320 or something' films is in the captions, but the script says 'hundreds' to avoid repeating an off-the-cuff number. In the episode Trejo said he trained Eric Roberts for Runaway Train. The script says 'teaching an actor to box' so it doesn't need the title. The 1968 vow is from the captions. LA Magazine (Jul 2026) says the Hollywood branch is still open. Hollywood Boulevard is about 300 m north, two short blocks via Selma Avenue.",
},
{
"slug": "bourdain_la_07_cana_rum_bar",
"title": "Caña Rum Bar",
"subtitle": "Olympic Boulevard at Flower Street, South Park, Downtown",
"address": "714 West Olympic Boulevard, Los Angeles, CA 90015",
"coord": "34.044129, -118.263260",
"body": """\
The hardest conversation in Anthony Bourdain's second Los Angeles episode happened in a rum bar, behind a door on Olympic Boulevard.

Olympic Boulevard at Flower Street, in the south of downtown. Find number seven fourteen. Caña is a members' bar, tucked into the ground floor of a parking structure, and you'll need a small annual membership to get in. The story works perfectly well from the pavement.

The name means sugarcane, and the shelves hold hundreds of rums. Before it was Caña, this was the Doheny, a very private club whose annual dues ran to more than two thousand dollars. In 2010 it became a rum bar instead. The old name comes from Edward Doheny, the oil baron, and the bar's own story is that the space began as his office, with a greenhouse for his wife where the cigar patio is now.

Bourdain came here in 2017 to meet a former police officer called Alex Salazar, and he didn't soften the introduction. "Former police officer Alex Salazar was a bad cop. By his own admission, very bad."

Salazar told him how it happened. "If I was going to arrest the bad guys, I never thought I would become a bad guy myself." Bourdain asked him straight: "Did you become a bad guy?" "I did, yes." Beating people, he said. Losing control. Using force when there was no need.

Then Bourdain asked the question the whole episode turns on. If you're a Mexican-American in East Los Angeles and you call the police, do you expect the same response as someone calling from Beverly Hills? Salazar's answer was honest in both directions. There are good officers, he said, and there are others who lose their empathy. But he wanted them helped as well as held to account, "because they are out there and they are the ones that are going to show up at your home."

[beat]

Before you go, cross to the other side of Olympic and find number ten fifty, South Flower Street. That was Broken Spanish, where Bourdain ate the same week with the chef Ray Garcia. It closed in 2020, and Garcia brought it back in Culver City in 2025.
""",
"respell": {**BOURDAIN, "Caña": "kahn yah", "Doheny": "doe hee nee", "Salazar": "sala zar", "Ray Garcia": "ray gar see ah",
            "Mexican-American": "Mexican American"},
"sources": [
 EP2017,
 FACTS2017,
 ("LAist, Downtown gets a rum bar (15 Mar 2010: Cedd Moses's private Doheny becomes Caña Rum Bar at the Doheny; end of the $2,200 dues)", "https://laist.com/news/downtown-gets-a-rum-bar"),
 ("Time Out Los Angeles, Caña Rum Bar ($2,200 Doheny membership replaced by a $20 one; rum-focused)", "https://www.timeout.com/los-angeles/bars/cana-rum-bar"),
 ("Loop Magazine, Inside Caña Rum Bar (in a parking structure on Olympic; built as an office for Edward L. Doheny, greenhouse for his wife now the cigar patio; opened 2010; members-only, small annual fee)", "https://loopmag.co/?p=44356"),
 ("Rum Geography, Caña Rum Bar (714 W Olympic Blvd; 'over 400 rums'; Tuesday Rum Society)", "https://rumgeography.com/bars/cana-rum-bar/"),
 ("downtownla.com, Cana Rum Bar listing (714 W Olympic Blvd; annual membership fee)", "https://downtownla.com/go/cana-rum-bar-at-the-doheny"),
 LAMAG,
 ("US Census geocoder: 714 W Olympic Blvd (34.04445, -118.26302), about 40 m from the pin", "https://geocoding.geo.census.gov/geocoder/"),
],
"notes": "STATUS IS THE WEAKEST OF THE SET. Caña's own site (canarumbar.com) returned a Cloudflare 522 error on 8 Dec 2026. The listings found are undated or old, so confirm it is still trading before recording. The episode does not name the bar on screen in the captions. The official fact sheet lists Caña Rum Bar under Eats with 'Bourdain had: Drinks', and Alex Salazar as a sidekick, so the scene is placed here on that basis. The fact sheet gives the address as 714 W Olympic Blvd; the CSV's 1011 S Flower St geocodes to the same building, 40 m away. Quotes are from the captions. 'Those who chase monsters' is NOT used. Salazar's reference to the Rampart station and Training Day is garbled in the captions and is NOT used. Membership and rum counts vary by source, from $20 to $30 and from 140 to over 400 rums, so the script says 'small' and 'hundreds'. The Doheny-office story is attributed to the bar ('the bar's own story'), because Loop is the only source. Broken Spanish, at 1050 S Flower St, is on the fact sheet. LA Magazine (Jul 2026) reports it closed in 2020 and came back as Broken Spanish Comedor in Culver City in late 2025.",
},
{
"slug": "bourdain_la_08_mariscos_chente",
"title": "Mariscos Chente",
"subtitle": "South Inglewood Avenue, Inglewood",
"address": "10020 South Inglewood Avenue, Inglewood, CA 90304",
"coord": "33.944736, -118.361203",
"body": """\
Three of the toughest men in mixed martial arts, and a plate of drunken shrimp. That's the scene Anthony Bourdain filmed in this restaurant in 2017.

South Inglewood Avenue, a couple of miles east of the airport. You'll probably hear the planes coming in. Find number ten thousand and twenty, a modest seafood place in a row of shops, with Mariscos Chente over the door. Mariscos just means seafood.

Bourdain's guests were Gilbert Melendez and the brothers Nick and Nate Diaz, who grew up in Stockton, up in the Central Valley, and still trained there. He introduced them with real relish. Nate Diaz, he reminded viewers, had stepped in at short notice in 2016 and submitted Conor McGregor in the second round, "one of the greatest fights in UFC history."

The food here is from Mexico's Pacific coast, the states of Sinaloa and Nayarit, and Bourdain put the menu simply. Mariscos Chente "serves shrimp, lots and lots of shrimp." The house speciality is camarones borrachos, which means drunken shrimp. Sautéed in butter and garlic over high heat, with cilantro and crushed pepper, then finished with tequila.

What the fighters wanted to talk about, as it turned out, was food. Diets, mostly. Years of eating vegetarian, cutting weight, and what they ate when they got off a plane. And then, inevitably, the fights. One of them told Bourdain about the first proper fight of his life, as a schoolboy, over a foul ball at a baseball game. "I've never been punched in the face so many times in my life."

Here's the thing I find rather lovely about this scene. Bourdain could have filmed these three anywhere glamorous. He brought them to a strip mall in Inglewood, because that's where the shrimp was.

[beat]

If you're driving on, head about five minutes north to Manchester Boulevard, where Randy's Donuts has been frying since 1952 under the giant doughnut on its roof. It's turned up in films and television for decades, and you'll recognise it the moment you see it.
""",
"respell": {**BOURDAIN, "Mariscos": "mar ees cose", "Chente": "chen tay", "Melendez": "meh len dez", "Diaz": "dee az",
            "Stockton": "stockton", "McGregor": "mac greg or", "UFC": "you eff see", "Sinaloa": "see na lo ah",
            "Nayarit": "nah yah reet", "camarones borrachos": "kama roe ness bor rah chose", "cilantro": "si lan tro",
            "Inglewood": "ingle wood"},
"sources": [
 EP2017,
 FACTS2017,
 ("Chowhound, Bourdain's favourite LA restaurants (Mariscos Chente: camarones borrachos, Nayarit and Sinaloa-style seafood)", "https://chowhound.com/1742416/anthony-bourdain-favorite-restaurants-in-los-angeles"),
 ("Uproxx, Bourdain's LA food tour (Diaz brothers and Gilbert Melendez at Mariscos Chente in Inglewood)", "https://uproxx.com/life/parts-unknown-la-food-review"),
 ("Tripadvisor, Mariscos Chente El Original, 10020 S Inglewood Ave (current listing, strip-mall setting)", "https://www.tripadvisor.com/Restaurant_Review-g32525-d27921223-Reviews-Mariscos_Chente_El_Original-Inglewood_California.html"),
 ("Randy's Donuts, About and Locations (since 1952; giant rooftop doughnut; 805 W Manchester Blvd, Inglewood)", "https://www.randysdonuts.com/about"),
 ("US Census geocoder: 10020 S Inglewood Ave (33.94525, -118.36126), about 60 m from the pin", "https://geocoding.geo.census.gov/geocoder/"),
],
"notes": "Quotes are from the broadcast captions. The captions write the restaurant as 'maurice', a caption slip, and the line reads '... serves shrimp, lots and lots of shrimp'. The script quotes only that phrase. The McGregor line is Bourdain's narration ('in one of the greatest fights in UFC history, Nate Diaz ... submitted McGregor in two rounds'). The baseball story is told by one of the fighters, and the captions do not say which, so the script doesn't name him. The vegetarian talk is likewise not pinned to one man. Status: the listing is 'Mariscos Chente El Original' at 10020 S Inglewood Ave, with an LA County inspection in Jan 2025 per the CSV. Ownership history across the Chente / Coni'Seafood family is tangled, so the script tells none of it. Re-check it is open before recording. 'You'll probably hear the planes' is an inference from the address lying under the eastern approach to LAX. Drop it if it isn't true on site. Randy's is about 2 km north.",
},
{
"slug": "bourdain_la_09_sizzler_vermont",
"title": "Sizzler, Vermont Avenue",
"subtitle": "Vermont Avenue at Fourth Street, Koreatown",
"address": "400 South Vermont Avenue, Los Angeles, CA 90020",
"coord": "34.067316, -118.291587",
"body": """\
Anthony Bourdain had eaten in more countries than most people could name, and he had never once been inside a Sizzler. In 2013, he walked through the door of this one.

Vermont Avenue, at the corner of Fourth Street, on the eastern edge of Koreatown. The steakhouse sign says Sizzler, and that's the one. It may not look like a stop on anyone's food pilgrimage. Stay with me.

Bourdain admitted it on camera: "I know it by name, but never have I managed to actually cross its doors." His guide was the artist David Choe, who was, in his own words, "super-embarrassed, because we're in Koreatown, and I'm taking you to Sizzler, which for a lot of Koreans, it's the best food in Koreatown."

The reason was his childhood. Choe's family almost never ate out. "If we did, it was McDonald's. If it was a birthday or special celebration and wanted to kick it up a notch, then it was Sizzler." For a lot of second-generation Korean-Americans, that made this a special-occasion restaurant, and Bourdain took that seriously.

Choe went straight to the salad bar, and built his signature dish. A taco shell, three meatballs, guacamole and nacho cheese. Italian-Mexican, he called it, and "there's nowhere else in the world where you can have this." Then came the cheese toast, and Bourdain's slow dawning: "Now, wait a minute. Are you saying that the cheese bread is complimentary?" It was. Choe's family used to order stacks of it.

The chain itself was born a few miles west of here. Del and Helen Johnson opened the first Sizzler in Culver City in 1958, with the idea that a decent steak shouldn't cost a fortune.

What I love about this scene is how Bourdain met it. No sneering. He called Sizzler "a judgment-free zone, where there are no mistakes," and meant it kindly.

[beat]

"I get why it could be a wonderland," he said. And then: "When I go back, I might have to have a meatball taco."

Before you go, walk a block north on Vermont to Third Street and turn left. A few doors along is the Monte Carlo, the little dive bar where Choe and Bourdain ended the same night. Have a look at the sign.
""",
"respell": {**BOURDAIN, "Choe": "chay", "Choe's": "chay's", "Monte Carlo": "monty carlo",
            "Korean-Americans": "Korean Americans", "Italian-Mexican": "Italian Mexican", "Culver": "cull ver"},
"sources": [
 EP2013,
 ("Explore Parts Unknown, Episode intel from Koreatown, LA (Sizzler, 400 S Vermont Avenue; salad bar meatball taco, a David Choe concoction; cheese toast)", "https://explorepartsunknown.com/koreatown-la/episode-facts/"),
 LAMAG,
 ("Sizzler, About (since 1958; Del and Helen Johnson of Culver City opened the first Sizzler Family Steak House)", "https://sizzler.com/about"),
 ("Yelp, Sizzler, 400 S Vermont Ave (listing updated Nov 2026)", "https://www.yelp.com/biz/sizzler-los-angeles-11"),
 ("US Census geocoder: 400 S Vermont Ave (34.06732, -118.29159), used as the pin", "https://geocoding.geo.census.gov/geocoder/"),
 ("Nominatim/OSM: Monte Carlo, 3514 West 3rd Street (34.06893, -118.29223), about 190 m north-west", "https://www.openstreetmap.org/search?query=Monte%20Carlo%203514%20West%203rd%20Street"),
],
"notes": "All quotes are from the CNN rush transcript. The transcript's 'in congruous combinations' and 'snarkologist' sentence is NOT quoted, only 'a judgment-free zone, where there are no mistakes'. The transcript spells it 'judgment'. Choe's 'if you've got to put down at least three plates' line has an expletive deleted and is not used. That the Monte Carlo was the same night is the episode's running order: the bar scene follows the dumplings, and the Sizzler comes earlier. The script says 'ended the same night'; soften to 'later in the same episode' if you'd rather not assert it was one evening. Pin: the Census geocoder interpolates along the street, so it sits on Vermont at about the Fourth Street corner; check the shopfront on site. Status: listings are current (Yelp Nov 2026, LA Magazine Jul 2026). One undated Tripadvisor note says takeout and delivery only, so the salad bar is not promised; the script doesn't say it is running. The Monte Carlo is on the north side of 3rd, west of Vermont, so 'turn left' assumes walking north on Vermont; re-check on site.",
},
{
"slug": "bourdain_la_10_tacos_indiana",
"title": "Tacos Indiana",
"subtitle": "Fourth Street at Clarence Street, Boyle Heights",
"address": "East 4th Street at South Clarence Street, Los Angeles, CA 90033",
"coord": "34.042538, -118.223785",
"body": """\
"Supremely satisfying taco trucks like this one have served the Latinos in Boyle Heights for years." Anthony Bourdain said that about the cart that stood on this corner, in 2017.

Fourth Street, where it meets Clarence Street, on the Boyle Heights side of the river. Downtown is just to the west, across the river and its bridges. In the episode, a taco cart called Tacos Indiana was set up right here. Listings disagree about whether it still comes to this corner, so if there's no cart tonight, stay anyway. The story is about the street.

Bourdain was here to meet the Boyle Heights Bridge Runners, Elisa Sol Garcia and Roli Cruz among them. The club began as a safety-in-numbers idea: neighbours running together through Boyle Heights and across its bridges, simply being there, taking the streets back from the gangs.

They ate three things, and Bourdain described each one. Carne asada, "slow grilled marinated beef", in a burrito with rice and beans or simply in a taco. Lengua, "beef tongue braised with garlic and onions." And al pastor, "stacked chilli-rubbed pork shoulder with your choice of toppings."

Then he turned to what was really on his mind. About a hundred thousand people live in Boyle Heights, and nearly all of them are Mexican or Central American. "But the neighbourhood is changing," he said. "First come the coffee shops, a couple of smart hip restaurants. Hipsters arrive, rents go up. How do you stop that?"

Garcia's answer was not dramatic, which made it land harder. Little by little, she said, the block is disappearing, "whether it's deportation, whether it's gentrification."

[beat]

And one of the runners left Bourdain with this: "L.A. is always changing, right? So we are in the battle of L.A., and who is going to win is yet to be determined, but the fight is still going to go on."

If you'd like tacos from the same family, the original Tacos Indiana stand is about ten minutes' drive east, at ten fifty-seven South Indiana Street, where Boyle Heights meets East Los Angeles. It opens in the late afternoon and runs well into the night.
""",
"respell": {**BOURDAIN, "Boyle": "boil", "Elisa Sol Garcia": "eh lee sa sole gar see ah",
            "Garcia's": "gar see ah's", "Roli": "roh lee", "carne asada": "car nay a sah da", "Carne asada": "Car nay a sah da",
            "Lengua": "leng gwah", "al pastor": "al pas tor", "chilli-rubbed": "chilly rubbed", "L.A.": "el ay",
            "safety-in-numbers": "safety in numbers"},
"sources": [
 EP2017,
 FACTS2017,
 ("Yelp, Tacos Indiana #2 Taco Stand, 4th St & Clarence St (marked CLOSED, page updated Dec 2025)", "https://www.yelp.com/biz/tacos-indiana-2-taco-stand-los-angeles"),
 ("Franki, Tacos Indiana #2 Taco Stand (4th Street, Boyle Heights; hours last updated Aug 2026; coordinate 34.042538, -118.223785)", "https://frankiapp.com/business/tacos-indiana-2-taco-stand-162061"),
 ("Yelp, Tacos Indiana, 1057 S Indiana St (updated Oct 2026)", "https://www.yelp.com/biz/tacos-indiana-los-angeles"),
 ("Foursquare, Tacos Los de la Indiana (1057 S Indiana St; open 5 pm to midnight daily)", "https://foursquare.com/v/tacos-los-de-la-indiana/57528858cd102f915d950eac"),
 LAMAG,
 ("OSM street geometry (Nominatim): South Clarence St and East 4th St, which meet at about 34.0426, -118.2236, matching Franki's point", "https://www.openstreetmap.org/search?query=South%20Clarence%20Street%20Los%20Angeles"),
 ("US Census geocoder: 1057 S Indiana St (34.02058, -118.19234), about 3.7 km east-south-east", "https://geocoding.geo.census.gov/geocoder/"),
],
"notes": "STATUS IS UNCERTAIN, and the script is written around that. The official fact sheet puts the filmed cart, 'Tacos Indiana 2 Taco Stand', at 4th St and Clarence St. Yelp marks that stand closed (Dec 2025); Franki shows hours updated Aug 2026. LA Magazine (Jul 2026) says the cart 'has since become a proper stand at 1057 S Indiana St'; Yelp suggests the Indiana Street stand was always the original. The script therefore sets the tour at the filmed corner, says plainly that the cart may not be there, and sends people to Indiana Street. 'Same family' rests on the shared name and on reviewers calling the 4th St cart the second location; soften to 'the original Tacos Indiana' if you'd rather not assert it. All quotes are from the broadcast captions, lightly cleaned. The captions read 'brazed' for braised, 'ridges of boyle heights' for bridges, and 'neighborhood'. Bourdain's spoken 'neighborhood' is rendered with British spelling inside the quote, as the TTS reads it the same. The 'battle of L.A.' line is from one of the runners, and the captions don't say which, so it is not attributed. 'Little by little... gentrification' is attributed to Garcia: it is her answer to Bourdain's gentrification question in the caption sequence, but the captions carry no speaker labels, so treat that attribution as probable, not certain. The 100,000 residents and 95 percent figures are Bourdain's narration earlier in the episode, and the fact sheet gives the same 95 percent. Pin: Franki's coordinate, which matches the OSM crossing of the two streets to within about 20 m.",
},
]
