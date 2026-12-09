"""The Seoul scripts, from Bourdain's Parts Unknown 'Korea' (CNN, season 5; filmed October 2014, aired spring 2015).
`python3 build.py tours_seoul` writes the .md / .txt files into drafts/bourdain-seoul/.

The four venues Explore Parts Unknown lists for the episode are Gwangjang Market, Garak Market, Mapo Jeong Daepo
and Ggu Da Dak. Ggu Da Dak (fried chicken, '112-114 Doe guk dong, Gangnam-gu') could not be identified or found
open under any spelling, so it is not written. See drafts/bourdain-seoul/README.md."""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "bourdain-seoul")

EP = ("CNN rush transcript, Anthony Bourdain: Parts Unknown, 'South Korea' (aired 3 May 2015; read in full)",
      "https://transcripts.cnn.com/show/abpu/date/2015-05-03/segment/01")
FACTS = ("Explore Parts Unknown, Episode intel from Korea (Gwang Jang Market, 88 Changgyeonggung-ro: dukbokki, japchae, soondae; Garak Market, Songpa-gu: still-wriggling sea snacks, meh oon tang, soju; Mapo Jeong Daepo, 183-8 Dohwa-dong: Korean barbecue and drinks; Ggu Da Dak: fried chicken and beer; Bourdain's definition of Han)",
         "https://explorepartsunknown.com/korea/korea-episode-facts/")
NOTES = ("Explore Parts Unknown, Bourdain's field notes: Korea (the episode told in exact reverse chronological order, starting at the end; Memento and the Queens of the Stone Age 'Smooth Sailing' video as inspiration)",
         "https://explorepartsunknown.com/korea/field-notes-from-korea/")
CREW = ("Food Republic, Helen Cho, What It's Like To Film Anthony Bourdain's Parts Unknown In Korea (crew diary, October 2014, with the list of locations)",
        "https://www.foodrepublic.com/2015/04/27/what-its-like-to-film-anthony-bourdains-parts-unknown-in-korea-soju-consumed")

BOURDAIN = {"Bourdain": "bordain", "Bourdain's": "bordain's"}
NARI = {"Nari Kye": "nah ree kay", "Nari": "nah ree", "Nari's": "nah ree's"}

TOURS = [
{
"slug": "bourdain_seoul_01_gwangjang_market",
"title": "Gwangjang Market",
"subtitle": "Gwangjang Sijang, the food alleys",
"address": "88 Changgyeonggung-ro, Jongno-gu, Seoul",
"coord": "37.570189, 126.999500",
"body": """\
If you saw Bourdain's Korea episode, this is the last place you saw him. It was also the first place he went.

You should be in the covered food alleys of Gwangjang Market: long rows of stall counters with benches pulled up to them, griddles spitting, cooks who don't look up. Follow the smell of frying and you're in the right place.

The episode was cut backwards, in strict reverse order, starting with Bourdain hungover at the end of the trip and working back to the start. So the last scene of the programme is his first night in Seoul, in October 2014, right here. "First night back, right to the market," he said. "A bunch of unrecognisable but invariably and inevitably delicious food."

He sat at a stall serving three things: tteokbokki, chewy rice cakes in a fiery red sauce; japchae, glass noodles with vegetables and beef; and sundae, Korean blood sausage. One of the crew wrote afterwards that the woman who ran it didn't crack a smile once, and that her cooking was serious, which was all that mattered.

Now, the market. It goes back to 1905, when Seoul's big market at Namdaemun was passing into Japanese hands. A group of Korean merchants pooled their money, bought this land, and opened a market of their own. Most markets then were occasional affairs. This one opened every day, which made it the first permanent market in the country. Its name comes from two old bridges, Gwanggyo and Janggyo, the wide bridge and the long bridge.

[beat]

Here's what I like about it. The episode closes on Bourdain's words, "The past, the present, the future, in Korea, they all bleed together. If you're there for the whole ride, one explains the other." A market started as an act of defiance more than a century ago is still feeding the city, every single day. That's the whole ride, on a bench.

Before you go, find a griddle frying bindaetteok, the thick mung bean pancakes the market is best known for, and a plate of mayak gimbap, the little rice rolls. Then walk out of the south side. The Cheonggyecheon stream is a couple of minutes away, and both of those bridges cross it, further west.
""",
"respell": {**BOURDAIN, "Gwangjang": "gwang jang", "tteokbokki": "duck bokky", "japchae": "jap chay", "sundae": "soon day",
            "Namdaemun": "nam day moon", "Gwanggyo": "gwang gyo", "Janggyo": "jang gyo", "bindaetteok": "bin day tuck",
            "mayak gimbap": "ma yak kim bap", "Cheonggyecheon": "chong gay chon", "Seoul": "sole"},
"sources": [
 EP, FACTS, NOTES, CREW,
 ("Wikipedia, Gwangjang Market (founded by Korean investors as the Gwangjang Corporation on 5 July 1905 after the Japanese took control of Namdaemun Market; the first permanent market open every day; renamed Gwangjang Market in 1960; name from the bridges Gwanggyo, 'wide bridge', and Jangkyo, 'long bridge'; best known for bindaetteok and mayak gimbap; more than 5,000 shops)", "https://en.wikipedia.org/wiki/Gwangjang_Market"),
 ("Seoul Tourism Organization, Gwangjang Market food guide (stalls, mayak gimbap)", "https://www.seoultourism.org/gwangjang-market-food-guide/"),
 ("Nominatim/OSM: 광장시장 marketplace (37.5701890, 126.9994995), used as the pin; 88 Changgyeonggung-ro is the market's address", "https://www.openstreetmap.org/search?query=%EA%B4%91%EC%9E%A5%EC%8B%9C%EC%9E%A5"),
],
"notes": "The 'First night back' line and 'invariably and inevitably delicious' are verbatim from the rush transcript; 'unrecognizable' is spelled the British way. The closing quote is from the episode's final narration (transcript: 'The past, the present, the future, in Korea, they all bleed together. If you're there for the whole ride, one explains the other. Drop in, in the middle, and it makes no sense at all.'); Explore Parts Unknown prints the same line. The reverse order is from Bourdain's field notes. That Gwangjang was the first scene shot (23 October 2014) and the stall's three dishes come from Helen Cho's crew diary and Explore Parts Unknown; the 'didn't crack a smile... serious' paraphrases the crew diary ('She doesn't even crack a smile, but her ddukboki, japchae and soondae game is serious, and that's all that matters'). The 'didn't look up' in the position paragraph is scene-setting, not a claim about any cook. 1905 history: Wikipedia's account places the founding (5 July 1905) after the Eulsa Treaty, which was signed in November 1905; the script avoids the treaty and says only that Namdaemun was 'passing into Japanese hands'. Check the stall hours (most food stalls run from morning into the evening; some close on Sundays). Gwanggyo and Janggyo are bridges over the Cheonggyecheon, west of the market; the stream runs just south of it.",
},
{
"slug": "bourdain_seoul_02_garak_market",
"title": "Garak Market",
"subtitle": "Garak Sijang, the fish halls and Garak Mall",
"address": "Garak Mall, 932 Yangjae-daero, Songpa-gu, Seoul (by Garak Market station)",
"coord": "37.495358, 127.115692",
"body": """\
This market opens at two in the morning, and its busiest hours are between five and seven, while the rest of Seoul is still asleep.

You should be at Garak Mall, the big modern block beside Garak Market station, with the old wholesale market spread out behind it: sheds, lorries, crates, and a great deal of fish. If you can smell the sea this far from it, you're in the right place.

Garak opened in June 1985, Korea's first public wholesale market for farm produce and seafood. Close to half of what the capital region eats passes through here. In October 2014 Bourdain's old friend and producer Nari Kye brought him to the fish market, "where you find," he said, "the kinds of casual joints that I love." The restaurants then were stalls lined with tanks of live fish, with raised wooden platforms where you sit cross-legged at low tables. A year later the market's retail fish sellers moved into this new building.

They ordered maeuntang, the spicy seafood stew, a bubbling pot of crab and fish. "Fishermen's stews all over the world," said Bourdain. And soju, with the etiquette that goes with it. "You never pour your own drink," as he put it. "Younger pours for the older, and you never drink alone."

Over that pot, Nari explained Han, which became Bourdain's favourite Korean word. In his words it's "a mixture of endurance, yearning, sorrow, regret, bitterness, spite, hatred, and a grim determination to bide your time until revenge can at last be exacted." He liked that very much.

[beat]

Here's the thing, though. Nari insisted there's another word that matters just as much: jeong, a deep fondness Koreans have for one another. "We love being together in a space," she said, "huddled around a bubbling pot of something." Bourdain came for the Han. What he actually filmed, if you ask me, was the jeong: two old friends, one pot, and someone always topping up the other's glass.

If you're hungry, go inside to the fish floor on the ground level of the sales building, where some of the shops will serve you what you've picked out. And if you can face the hour, come back before dawn to see the wholesale market working flat out.
""",
"respell": {**BOURDAIN, **NARI, "Garak": "ga rak", "maeuntang": "may oon tang", "Han": "hahn", "jeong": "jung",
            "Seoul": "sole", "Songpa": "song pa", "soju": "so joo"},
"sources": [
 EP, FACTS, CREW,
 ("Seoul Metropolitan Government news, '30살 가락시장' (30 June 2015: Garak opened 19 June 1985, Korea's first public wholesale market for farm and fishery produce; about 8,200 tonnes a day, 45% of the capital region's farm and fishery consumption)", "https://mediahub.seoul.go.kr/archives/887636"),
 ("Seoul Metropolitan Government news, Garak Mall to open next month (11 November 2015: a market that opens at 2 a.m. and is busiest 5-7 a.m.; Garak Mall opening at the end of December 2015; retail fish, meat and food-supply sellers assigned shops and moving in; sales building with farm, fish and meat markets on the basement and ground floors)", "https://mediahub.seoul.go.kr/archives/935342"),
 ("Korean Wikipedia, 가락시장 (opened June 1985; about 50% of the capital region's food; Seoul Future Heritage 2013)", "https://ko.wikipedia.org/wiki/%EA%B0%80%EB%9D%BD%EC%8B%9C%EC%9E%A5"),
 ("Visit Seoul, 가락몰 (Garak Mall: 932 Yangjae-daero; sales building, theme buildings and office building; open 24 hours; Garak Market station)", "https://korean.visitseoul.net/shopping/%EA%B0%80%EB%9D%BD%EB%AA%B0/KOP026965"),
 ("Visit Seoul, 용기수산 (a raw-fish restaurant on the ground floor of Garak Mall's sales building, open 09:00-23:30 daily: evidence that fish shops there serve on site)", "https://korean.visitseoul.net/restaurants/YonggiFisheries/KOP0fbnhd"),
 ("Bizhankook via Daum, 가락시장 현대화 2031년으로 (5 August 2026: modernisation delayed to 2031; the fishery wholesale market still trading in old buildings; new fisheries building planned)", "https://v.daum.net/v/20260805130332666"),
 ("Nominatim/OSM: 가락몰 업무동, 600 Songpa-daero (37.4953580, 127.1156920), used as the pin; see notes", "https://www.openstreetmap.org/search?query=%EA%B0%80%EB%9D%BD%EB%AA%B0"),
],
"notes": "Quotes are from the rush transcript. 'The kinds of casual joints that I love' is verbatim; the transcript's 'Garak (ph) Fish Market' is Garak. 'Fishermen stews all over the world' becomes 'Fishermen's stews'. The etiquette line is Bourdain's narration ('Korean drinking etiquette 101, you never pour your own drink. Younger pours for the older and you never drink alone.'), with '101' dropped. The Han definition is verbatim; Explore Parts Unknown prints the same wording. Nari's 'We love being together in a space, huddled around a bubbling pot of something' is verbatim; jeong is her 'Chung' ('a deep fondness that you have for your other Koreans... equally strong'). The crab and fish in the pot are from Nari's description ('You can find crab, all kinds of fish'). Bourdain calls her 'my relentlessly cheerful friend and colleague, Nari'; she produced No Reservations (Explore Parts Unknown). The stalls with tanks and raised platforms are from the crew diary (filmed 26 October 2014). Where exactly they ate: the crew calls it 'a seafood market that has several restaurants in the center'; the episode does not name the restaurant. That the retail fish sellers moved to Garak Mall at the end of 2015 is from Seoul's own announcement; whether that particular restaurant moved is not known, so the script does not say it did. PIN: the OSM point is Garak Mall's office building. Visit Seoul gives two different points for Garak Mall; the sales building is described as 30 m from exit 1 of Garak Market station. Replace with a Google Maps pin at the sales building entrance if you have one.",
},
{
"slug": "bourdain_seoul_03_mapo_jeong_daepo",
"title": "Mapo Jeong Daepo",
"subtitle": "Galmaegisal and a company dinner, by Gongdeok station",
"address": "1F, 52 Dohwa-gil, Mapo-gu, Seoul (formerly 183-8 Dohwa-dong)",
"coord": "37.541983, 126.951144",
"body": """\
Galmaegisal sounds as if it means seagull meat. It doesn't. It's pork, a thin strip from the pig's diaphragm, and the name is an old word for the diaphragm worn smooth over time. This is one of the places in Seoul that made its name grilling it.

You should be on Dohwa-gil, a short walk from Gongdeok station, outside a busy pork house with a smoky, crowded dining room. This is Mapo Jeong Daepo. If the smell of grilling pork reaches you before you see the sign, you're in the right place.

In October 2014 Bourdain came here for hoesik, the Korean company dinner. He called it "a one night corporate retreat, if you will, which is how I ended up at my appointment with the fates, a barbecue joint popular with the salary man." The plan nearly collapsed. The businessmen booked for the scene pulled out on the day, and the crew found replacements here, already eating and drinking. Those strangers became Bourdain's companions for the night: Mr Ha, Mr Park, Mr Noh.

Have a look at a table if you can. Around the edge of the grill there's a ring of egg, cooking slowly while the meat sizzles in the middle. Bourdain was told to eat the egg before it got cooked too much. Soju came next, as it always does.

[beat]

Hoesik runs on rank: who sits where, who pours for whom, who drinks when the boss raises a glass. Then the soju does its work. "We are no longer Mr Ha, Mr Park, Mr Noh, and Mr Tony," Bourdain said, later that night. "We move as one, a band of bros through the night." And looking back on the barbecue, "Well past soju bottle number nine, the idea that only an hour earlier we sat like gentlemen and had barbecue. A rapidly fading memory."

If you fancy comparing, Mapo is full of old pork houses. A few minutes' walk away, by Gongdeok station, is Choi Daepo, open since the 1950s and now on Seoul's list of Future Heritage. Its sign calls it the "real original". Mapo has quite a few of those.
""",
"respell": {**BOURDAIN, "Galmaegisal": "gal may ghee sal", "galmaegisal": "gal may ghee sal", "Dohwa-gil": "doe hwa ghil",
            "Gongdeok": "gong duck", "Mapo Jeong Daepo": "ma po jung day po", "Mapo": "ma po", "hoesik": "hway shick",
            "Choi Daepo": "chway day po", "Seoul": "sole", "Seoul's": "sole's", "soju": "so joo", "Mr Noh": "mister no", "Hoesik": "hway shick", "Soju": "so joo",
            "Mr Ha": "mister ha", "Mr Park": "mister park", "Mr Tony": "mister tony"},
"sources": [
 EP, FACTS, CREW,
 ("Polle, 마포 정대포 (listed open; 1F, 52 Dohwa-gil, Mapo-gu; pork barbecue, galmaegisal the signature; menu with galmaegisal, samgyeopsal, pork ribs, egg add-on; reviews describe the egg ringing the grill plate, a crowded smoky room, and the galmaegisal alley near Gongdeok station)", "https://polle.com/place/3oVrN9/%EB%A7%88%ED%8F%AC%20%EC%A0%95%EB%8C%80%ED%8F%AC"),
 ("Korean Wikipedia, 갈매기살 (the pig's diaphragm, 가로막 in Korean; 가로막살 changed over time into 갈매기살)", "https://ko.wikipedia.org/wiki/%EA%B0%88%EB%A7%A4%EA%B8%B0%EC%82%B4"),
 ("Esquire Korea, Gongdeok restaurants (Mapo Jinjja Wonjo Choi Daepo, 255-5 Gongdeok-dong: Seoul Future Heritage, open since 1956)", "https://www.esquirekorea.co.kr/article/55615"),
 ("Nominatim/OSM: 정대포, 52 Dohwa-gil (37.5419831, 126.9511443), used as the pin; Gongdeok station bus stops at 37.5435, 126.9508", "https://www.openstreetmap.org/search?query=%EB%8F%84%ED%99%94%EA%B8%B8%2052"),
],
"notes": "The 'one night corporate retreat' line, 'We are no longer Mr. Ha, Mr. Park, Mr. Noh, and Mr. Tony. We move as one, a band of bros through the night' and 'Well past soju bottle number nine...' are verbatim narration from the rush transcript (the full line continues 'the world our oyster'), with 'Mr.' written the British way, 'Mr'. 'Eat the egg before it gets cooked too much' is said by an unidentified man in the transcript, so the script says Bourdain 'was told'. The replacement businessmen, found 'already on location drinking and eating', are from the crew diary (filmed 27 October 2014). Mr Ha and Mr Park are named only in Bourdain's narration; Mr Noh introduces himself at the table. The ring of egg is from current reviews of the restaurant, and matches the episode; the menu does not say what Bourdain ordered (Explore Parts Unknown: 'Korean barbecue and drinks'), so the script does not claim he ate galmaegisal. The hoesik rank paragraph is general description, supported by Bourdain's own 'confusion [Confucian] hierarchy of age before everything' line. Choi Daepo: several restaurants use the name; the Esquire piece gives 1956 for Mapo Jinjja Wonjo Choi Daepo and a Seoul Future Heritage listing; a Law Times column gives 1952 for a different branch. The script says 'the 1950s'. Check the walk: OSM puts 52 Dohwa-gil about 170 m south of Gongdeok station. Status: Polle lists the restaurant open; no official site was found. Recheck hours on Naver or Kakao Map before recording.",
},
]
