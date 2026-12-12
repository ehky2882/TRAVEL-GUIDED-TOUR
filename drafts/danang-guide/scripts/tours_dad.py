"""Da Nang city guide — 29 single-stop scripts, one per listing in the Architecture-Hunter-style
guide (Stay / Dine / Drink / Shop / Visit / Observe). Clean text is authored here;
`python3 build.py tours_dad` writes the .md / .txt files into drafts/danang-guide/ and derives the
TTS-safe versions. Every fact in a body comes from a source listed under it, read before writing."""
import os

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Shared respellings (TTS only). Lowercase, no hyphens, no caps.
VN = {
    "Da Nang": "dah nang", "Hàn": "hahn", "Hải Châu": "hi chow", "Sơn Trà": "shun trah",
    "Bạch Đằng": "bak dang", "Trần Phú": "tran foo", "Hội An": "hoy ahn", "Quảng Nam": "kwahng nahm",
    "Ngũ Hành Sơn": "ngoo hahn shun", "Võ Nguyên Giáp": "vo nwen zap", "Mỹ Khê": "mee keh",
    "Linh Ứng": "ling ung", "Huế": "hway", "Hải Vân": "hi vun", "mì Quảng": "mee kwahng",
    "Mì Quảng": "mee kwahng", "Chợ Cồn": "chuh kon", "Chợ Hàn": "chuh hahn", "Thuận Phước": "twun fook",
    "Cham": "cham", "Tourane": "too rahn", "Minh Mạng": "min mahng", "Bà Nà": "bah nah",
    "Lê Hồng Phong": "leh hong fong", "Non Nước": "non nuook", "áo dài": "ow zai",
    "thúng chai": "toong chai", "Bắc Mỹ An": "bak mee ahn", "Chợ Bắc Mỹ An": "chuh bak mee ahn",
    "Thủy Sơn": "twee shun", "Gia Long": "zah long", "Điện Hải": "dee en hi",
}

def R(**extra):
    d = dict(VN); d.update(extra); return d

DNF = "Da Nang Fantasticity (official site of the Da Nang City Tourism Promotion Center)"
OSM = "Nominatim/OSM"

TOURS = [
# ───────────────────────────── STAY ─────────────────────────────
{
"slug": "danang_01_intercontinental_sun_peninsula",
"title": "InterContinental Danang Sun Peninsula Resort",
"subtitle": "Stay · the lobby, Bãi Bắc, Sơn Trà peninsula",
"address": "Bãi Bắc, Thọ Quang, Sơn Trà, Đà Nẵng",
"coord": "16.121087, 108.306135",
"body": """\
Two banyan trees stand either side of the door here, and they were kept on purpose.

At the entrance to the lobby of the InterContinental Danang Sun Peninsula Resort, high on the Sơn Trà peninsula, find those two great banyans first. Then turn round. Opposite the entrance is a gate with three doors, a tam quan, the kind you'd find at a Vietnamese temple or palace, where the middle door was kept for the most important person present.

The resort opened in 2012, and the designer was Bill Bensley. Two of his habits are worth knowing before you go in. The first is black and white, used all over the resort as a nod to yin and yang. The second is trees. He set out to cut down as few as possible, which is why the buildings seem to have been fitted in between them, rather than the other way round.

Step into the lobby and look up. The great curving shape above you is a turtle shell. Look down, and the Tree of Life is set into the floor. Then the reception desks: they're marble, a nod to the Marble Mountains a little way down the coast. And just before the balcony, a round skylight, an oculus, sits over a reflecting pond.

Here's the thing about this place. A lot of resorts try to look like nowhere in particular. Bensley went the other way. The peaked roofs come from Vietnamese temples and grand houses. Upside-down conical hats become the tables at Citron, the restaurant. The carriage of the funicular is shaped like a round basket boat. It's theatre, certainly, but all of it is borrowed from this country.

[beat]

That funicular is called the Nam Tram, and it runs eighty metres down the hillside through the resort's four levels, which Bensley named Heaven, Sky, Earth and Sea.

Before you go, walk out onto the lobby balcony. Bensley wanted every room to look onto what he called the true heart of the resort: the rainforest, the beach and the sea. And keep an eye out for monkeys, carved in stone, some covering their eyes, some their ears, some their mouths. See no evil, hear no evil, speak no evil. Once you start looking, they're everywhere.
""",
"respell": R(**{"InterContinental": "inter continental", "Bensley": "benzlee", "tam quan": "tahm kwan",
                "Citron": "see tron", "Nam Tram": "nahm tram", "oculus": "ock you luss"}),
"sources": [
 ("InterContinental Danang, The Bill Bensley Digital Design Tour (the resort's own walking tour: banyans, tam quan gate, black-and-white yin-yang palette, turtle-shell ceiling, Tree of Life floor, marble desks, oculus, Citron's non la tables, Nam Tram basket-boat carriage, 80 m, four levels, three wise monkeys)", "https://www.danang.intercontinental.com/bensley-digital-design-tour/"),
 ("Time Out Vietnam, InterContinental Danang Sun Peninsula Resort (Oct 2024: Bensley design; open since 2012; funicular from Heaven down to Sea)", "https://www.timeout.com/vietnam/hotels/intercontinental-danang-sun-peninsula-resort"),
 (f"{OSM}: InterContinental Danang Sun Peninsula Resort (16.12109, 108.30614)", "https://www.openstreetmap.org/search?query=InterContinental%20Danang%20Sun%20Peninsula%20Resort"),
],
"notes": "Funicular length: the resort's own design tour says 80 m; its 10th-anniversary press release (seen only in search results, not read) says 130 m. The script uses 80 m from the page read. The pin is the resort's OSM point, not the lobby itself; the resort covers 39 ha of hillside, so check that the geofence radius catches the lobby. Whether non-guests can walk into the lobby is not stated in any source; the script assumes the listener has a reason to be there (a meal, a drink, a stay).",
},
{
"slug": "danang_02_naman_retreat",
"title": "Naman Retreat",
"subtitle": "Stay · the bamboo beach bar, Trường Sa road",
"address": "Trường Sa, Ngũ Hành Sơn, Đà Nẵng",
"coord": "15.969667, 108.285380",
"body": """\
Everything holding this roof up was growing in the ground not long before it was built.

You want the beach bar at Naman Retreat, on the coast road between Da Nang and Hội An, right beside the infinity pool, with the sea beyond. Stand where you can see up into the roof: a pitched frame of bamboo poles, some straight and some bent, resting on stone walls, with thatch on top. It's open at the sides deliberately, so the breeze can blow straight through.

The architects were Vo Trong Nghia Architects, a Vietnamese practice known for building seriously in bamboo, and the bar was finished in 2015. Have a look at the joints. Each frame is a mix of bent and straight poles, and they're held together with nails and rope.

Then there's the bamboo itself. Untreated, it rots and gets eaten by insects. Here it was treated on site, in three natural ways: by fire, by soaking, and by smoking.

If you get the chance, look at the resort's conference hall too, by the same architects in the same year. There they used two kinds of bamboo. Luồng, strong and straight, for the columns, in lengths of up to eight metres. And tầm vông, which bends, for the curves. The hall spans thirteen and a half metres with nothing in the way, under a roof nine and a half metres high.

And here's what I find rather lovely. Bamboo is about as ordinary a building material as Vietnam has. When Da Nang's cathedral went up in 1923, more than five thousand bamboo poles went into its scaffolding. What Vo Trong Nghia did was to take that everyday material and ask it to do serious structural work, in a luxury resort, where nobody could mistake it for the cheap option.

[beat]

Before you leave, stand under the beach bar roof and look straight up. You can see how each frame was bent and tied by hand, joint by joint. Then compare it with the curving arches of the conference hall. Same material, same architects, and a completely different feel.
""",
"respell": R(**{"Naman": "nah man", "Vo Trong Nghia": "vo trong nyee ah", "Luồng": "luong",
                "tầm vông": "tum vong"}),
"sources": [
 ("designboom, Vo Trong Nghia Architects, Naman Retreat beach bar (25 Sep 2015: bamboo, stone and thatch; semi-open beside the infinity pool; bamboo treated in situ by fire, soaking and fumigation; bent and straight poles joined by nails and ropes)", "https://www.designboom.com/architecture/vo-trong-nghia-architects-naman-retreat-beach-bar-danang-vietnam-09-25-2015/"),
 ("designboom, Vo Trong Nghia Architects, Naman Retreat conference hall (19 Oct 2015: built March 2015; luong bamboo for straight columns up to 8 m, tam vong for curves; 13.5 m span, 4 m corridor, 9.5 m roof)", "https://www.designboom.com/architecture/vo-trong-nghia-architects-conference-hall-naman-spa-and-resort-vietnam-10-19-2015/"),
 ("Vietnamese Wikipedia, Nhà thờ chính tòa Đà Nẵng (more than 5,000 bamboo poles used for the cathedral's scaffolding, 1923–24)", "https://vi.wikipedia.org/wiki/Nh%C3%A0_th%E1%BB%9D_ch%C3%ADnh_t%C3%B2a_%C4%90%C3%A0_N%E1%BA%B5ng"),
 (f"{OSM}: Naman Retreat (15.96967, 108.28538)", "https://www.openstreetmap.org/search?query=Naman%20Retreat"),
],
"notes": "The bar's own name is not given in the designboom text; a caption names the 'Hay Hay' restaurant, so the script just says 'the beach bar'. 'Untreated bamboo rots and gets eaten by insects' is the reason designboom gives for the treatment, paraphrased. Pin is the resort's OSM point; the beach bar sits on the seafront within the resort, so allow a generous geofence. Access to the conference hall for non-guests is not stated, hence 'if you get the chance'.",
},
{
"slug": "danang_03_tia_wellness_resort",
"title": "TIA Wellness Resort",
"subtitle": "Stay · Võ Nguyên Giáp beach road",
"address": "109 Võ Nguyên Giáp, Ngũ Hành Sơn, Đà Nẵng",
"coord": "16.031170, 108.255199",
"body": """\
There are no ordinary rooms here. Only villas, each with its own walled courtyard garden and its own pool.

You're on Võ Nguyên Giáp, the long beach road south of the city centre, outside TIA Wellness Resort. From the road you won't see very much, and that's rather the point. The resort is laid out as private pool villas around quiet courtyard gardens, running down to the sand.

It opened in 2008 as Fusion Maia, and it claims to have brought Vietnam its first spa-inclusive concept. The idea was simple. Treatments aren't an extra you book at the desk. They come with the night: two treatments for every night you stay, eighty minutes in all.

Have a think about what that does to a building. If everyone uses the spa every day, it can't be tucked away in a basement. And if the whole point of being here is to switch off, the plan has to put privacy first: a gate, a courtyard, a garden and a pool, all before you reach a door.

Since then it's been rebranded and upgraded as TIA, but the idea underneath hasn't changed. A beach resort that faces inwards, onto its own gardens, as much as out towards the sea.

[beat]

From here the beach road runs north towards Mỹ Khê and south towards the Marble Mountains. If you fancy a walk, cross over to the beach and head south. About three kilometres on, the five limestone hills start to rise to your right.
""",
"respell": R(**{"TIA": "tee ah", "Fusion Maia": "fusion my ah"}),
"sources": [
 ("TIA Wellness Resort, official site (the 'new evolution' of Fusion Maia Da Nang; Wellness Inclusive: two treatments per night, 80 minutes per person; 109 Võ Nguyên Giáp)", "https://www.tiawellnessresort.com/"),
 ("TIA Wellness Resort, TIA Story (roots in 2008 as Fusion Maia, 'Vietnam's first spa-inclusive concept'; rebranded and upgraded)", "https://tiawellnessresort.com/tia-story/"),
 ("TIA Wellness Resort, Pool Villas (four villa types, each with a private garden courtyard and pool)", "https://tiawellnessresort.com/pool-villas/"),
 (f"{OSM}: Tia Wellness Resort (16.03117, 108.25520)", "https://www.openstreetmap.org/search?query=Tia%20Wellness%20Resort"),
],
"notes": "No architect is named on the resort's site, so none is named here. 'First spa-inclusive concept' is the resort's own claim and is attributed as such ('it claims'). The year of the TIA rebrand is not stated in the sources read. Distance to the Marble Mountains (OSM Ngũ Hành Sơn, 16.0040, 108.2628) is about 3 km south along the coast; walking south along the beach, the hills sit inland, to the right.",
},
{
"slug": "danang_04_hyatt_regency_danang",
"title": "Hyatt Regency Danang Resort and Spa",
"subtitle": "Stay · the beach below the Marble Mountains",
"address": "5 Trường Sa, Ngũ Hành Sơn, Đà Nẵng",
"coord": "16.012589, 108.263774",
"body": """\
Turn your back on the sea for a moment. The view behind you is the reason this resort is here.

On the beach in front of the Hyatt Regency Danang, face inland. The limestone hills rising beyond the resort are the Marble Mountains, about a kilometre to the south. Now turn and look north, up the coast. On a clear day you'll see the long green ridge of the Sơn Trà peninsula closing off the far end of the bay.

The Hyatt opened at the end of October 2011, and it's large: two hundred guest rooms, a hundred and eighty-two residences, and twenty-seven ocean villas, each with its own pool.

When it opened, two details tied it to this particular spot. In the Green House, its all-day restaurant, the stone came from the Marble Mountains behind you. And on the terrace sat a thúng chai, one of the round woven basket boats the fishermen use along this coast.

Here's why that stone is worth noticing. The mountains gave this area its craft for centuries, and the carvers' village at their foot is still there. But quarrying the mountains themselves is now banned, and the carvers bring their stone in from other provinces. So stone from those hills, set into a building, is no longer something anyone can simply go and get.

[beat]

If you've got an hour, walk round to the foot of the mountains. Thủy Sơn, the largest of the five, is the one you can climb, and from the top you can look back down on this beach.
""",
"respell": R(**{"Hyatt": "hy at"}),
"sources": [
 ("Hyatt newsroom, Hyatt Regency Danang Resort and Spa opens in Vietnam (31 Oct 2011: 200 guestrooms, 182 residences, 27 Ocean Villas with private pools; views of Son Tra and the Marble Mountains; Green House with Marble Mountains stone and a basket boat on the terrace)", "https://newsroom.hyatt.com/2011-10-31-HYATT-REGENCY-DANANG-RESORT-AND-SPA-OPENS-IN-VIETNAM"),
 ("Vietnamese Wikipedia, Ngũ Hành Sơn (the city has banned quarrying on the mountains; stone now comes from other provinces; Thủy Sơn the largest)", "https://vi.wikipedia.org/wiki/Ng%C5%A9_H%C3%A0nh_S%C6%A1n"),
 ("English Wikipedia, Marble Mountains (Thủy Sơn the only one of the five open to climb)", "https://en.wikipedia.org/wiki/Marble_Mountains_(Vietnam)"),
 (f"{OSM}: Hyatt Regency Danang Resort and Spa (16.01259, 108.26377)", "https://www.openstreetmap.org/search?query=Hyatt%20Regency%20Danang"),
],
"notes": "The Green House details come from the 2011 opening release, so the script frames them as 'when it opened'; they may have changed. The street number (5 Trường Sa) is the commonly listed address and was not read in a primary source; the pin is from OSM. The date of the quarrying ban is not given in any source read, so the script does not date it. Distance to Ngũ Hành Sơn (16.0040, 108.2628) is about 1 km south.",
},
# ───────────────────────────── DINE ─────────────────────────────
{
"slug": "danang_05_bep_hen",
"title": "Bếp Hên",
"subtitle": "Dine · 47 Lê Hồng Phong, Hải Châu",
"address": "47 Lê Hồng Phong, Phước Ninh, Hải Châu, Đà Nẵng",
"coord": "16.063990, 108.221035",
"body": """\
The person cooking your lunch here is the owner's mother.

Number forty-seven Lê Hồng Phong, a quiet street in the old centre of Hải Châu. Bếp Hên is a family business, and it has been since 2015. Bếp simply means kitchen. Step inside and you'll find a room done out in a vintage style, taking you back to Vietnam in roughly the nineteen-nineties.

The Michelin Guide lists it, and its inspectors point you towards one part of the menu in particular: the section of mum's favourites. Two dishes they name are fried prawns with garlic, and stir-fried morning glory, the hollow-stemmed green you'll find at almost every Vietnamese meal.

The menu itself ranges across the whole country, rather than sticking to the cooking of the centre. That makes it a good first lunch, if you've only just arrived.

And here's what I like about it. A great many restaurants now dress themselves up as an old Vietnamese family home. This one actually is a family kitchen, with a mother at the stove. The vintage room is the setting. The family is the point.

[beat]

It's busy, and there's no booking through Michelin, so ring ahead if you can. And if you'd like a coffee afterwards, the Local Beans roastery is about five minutes' walk away, on Phan Châu Trinh.
""",
"respell": R(**{"Bếp Hên": "bep hen", "Bếp": "bep", "Michelin": "mitch e lin"}),
"sources": [
 ("Michelin Guide, Bếp Hên (family business since 2015; kitchen run by the owner's mother; vintage décor of about the 1990s; menu from across Vietnam; 'mum's favourites', fried garlic prawn, stir-fried morning glory; reservations not via Michelin, call). ⚠️ The page itself returned a CloudFront block to every fetch; these facts were read from the page's content as returned by web search, not from a direct fetch", "https://guide.michelin.com/en/da-nang-region/da-nang_2984390/restaurant/bep-hen"),
 ("Foodle, Bếp Hên (address 47 Lê Hồng Phong, Phước Ninh, Hải Châu)", "https://foodle.pro/restaurants/da-nang/bep-hen-restaurant"),
 ("The Local Beans, Liên hệ (roastery café at 186–190 Phan Châu Trinh, about 330 m from Bếp Hên)", "https://thelocalbeans.com/lien-he/"),
 (f"{OSM}: Bếp Hên, 47 Đường Lê Hồng Phong, Phước Ninh (16.06399, 108.22104), matches the address", "https://www.openstreetmap.org/search?query=B%E1%BA%BFp%20H%C3%AAn%20%C4%90%C3%A0%20N%E1%BA%B5ng"),
],
"notes": "⚠️ Weakest primary sourcing in the set: Michelin's page could not be fetched directly (CloudFront 403 / HTTP 202 with no body), and the restaurant's own site (bephenrestaurant.com) returned 404. Everything about the mother, the décor and the dishes is Michelin's, as returned by search. Re-read the Michelin page in a normal browser before recording. 'Bếp means kitchen' is a plain translation; the script does not translate 'Hên'. Michelin's distinction level (Selected / Bib) was not confirmed, so the script says only that Michelin 'lists' it.",
},
{
"slug": "danang_06_banh_xeo_ba_duong",
"title": "Bánh Xèo Bà Dưỡng",
"subtitle": "Dine · the end of alley 280, Hoàng Diệu",
"address": "K280/23 Hoàng Diệu, Hải Châu, Đà Nẵng",
"coord": "16.065225, 108.219434",
"body": """\
To find one of the best-loved pancakes in Da Nang, you have to walk to the very end of an alley.

On Hoàng Diệu Street, look for the alley at number two hundred and eighty, and follow it until it stops. That's Bà Dưỡng: plain tables, about twenty of them, and nearly always full. It began as a small street stall, and the name has been known here for more than thirty years.

The dish is bánh xèo, a crisp rice pancake. The batter is made from Quảng Nam rice, soaked for about four hours, ground, and coloured yellow with turmeric. It's cooked over charcoal rather than gas, and filled with shrimp, meat and bean sprouts. Pancakes are made to order, so they arrive hot.

You don't eat it with a knife and fork. You take a sheet of rice paper, lay in a piece of pancake and a few leaves from the great plate of herbs and greens on the table, roll it up, and dip. Order nem lụi as well, minced pork grilled on skewers, and roll those the same way.

Then there's the sauce, which is honestly why people come. It's thick and dark, made from liver pâté, peanuts and sesame. One food writer called it, without much exaggeration, a sauce that makes everything taste good.

[beat]

Some regulars will tell you it isn't what it used to be. Others, like that writer, keep coming back regardless. The only way to settle it is to sit down, so if every table's taken, wait. They turn over quickly.
""",
"respell": R(**{"Bánh Xèo": "bahn say oh", "bánh xèo": "bahn say oh", "Bà Dưỡng": "bah yuong",
                "Hoàng Diệu": "hwahng yew", "nem lụi": "nem looey", "pâté": "pat ay"}),
"sources": [
 ("mia.vn, Bánh xèo Bà Dưỡng (280/23 Hoàng Diệu; began as a street stall, known for over 31 years; Quảng Nam rice soaked ~4 hours, turmeric; charcoal; beef, shrimp, bean sprouts; sauce of liver, peanuts and sesame; rice paper, herbs, nem lụi; ~20 tables, usually full)", "https://mia.vn/cam-nang-du-lich/thoa-man-voi-banh-xeo-ba-duong-ngon-nhat-da-nang-1899"),
 ("Grab food blog, Bánh xèo Bà Dưỡng (at the end of alley 280 Hoàng Diệu; almost always full; made to order; shrimp, pork, bean sprouts; pâté-liver, peanut and sesame sauce; 'some say it's not what it used to be')", "https://www.grab.com/vn/en/blog/dn-banh-xeo-ba-duong-voi-nuoc-sot-cham-than-thanh/"),
 (f"{OSM}: Ba Duong Banh Xeo, Đường Hoàng Diệu (16.06523, 108.21943)", "https://www.openstreetmap.org/search?query=Ba%20Duong%20Banh%20Xeo"),
],
"notes": "Fillings: mia.vn says beef, Grab says pork; the script says 'meat'. The sauce line paraphrases Grab's writer ('chấm cái gì cũng ngon'). 'They turn over quickly' follows from Grab and mia both describing a constantly full room of quick meals; it is the script's only inference and can be cut. The OSM point sits on Hoàng Diệu near the alley; the shop is at the alley's end, so allow a geofence of 80–100 m. Michelin's listing for the shop could not be fetched, so Michelin is not mentioned.",
},
{
"slug": "danang_07_mi_quang_ba_mua",
"title": "Mì Quảng Bà Mua",
"subtitle": "Dine · 19–21 Trần Bình Trọng, Hải Châu",
"address": "19–21 Trần Bình Trọng, Hải Châu, Đà Nẵng",
"coord": "16.065961, 108.218679",
"body": """\
Most noodle soups arrive swimming in broth. This one barely has any.

Trần Bình Trọng is a short street in the old centre, and Mì Quảng Bà Mua is at numbers nineteen to twenty-one. It's one of a whole family of Bà Mua shops around Da Nang and the old province of Quảng Nam, which tells you how far the name has travelled.

Mì Quảng is the noodle dish of this region, and it takes its name from Quảng Nam. Where exactly it began is honestly unclear. It simply grew up here, between Hội An and Da Nang. Chewy rice noodles sit under just a ladle of rich broth, more sauce than soup, with herbs, chilli and lime alongside, and a big toasted rice cracker to break over the top.

Have a look at the menu and you'll see the combinations: pork, shrimp, chicken, beef, egg. The Vietnam Airlines food guide picks out one more as Bà Mua's speciality: frog. Its cook, the guide says, has more than forty years at the stove.

Here's the thing about mì Quảng. Visitors come to Vietnam expecting phở, the great northern soup. In the centre, this is what people actually eat for breakfast and lunch, and it's a completely different idea: less a soup than a dressed bowl of noodles.

[beat]

If you're eating your way round the city, keep this bowl in mind when you get to Chợ Cồn, the big market a few streets west. Mì Quảng turns up there too, at a stall rather than a table. Try both, and make up your own mind.
""",
"respell": R(**{"Bà Mua": "bah moo ah", "Trần Bình Trọng": "tran bing trong", "phở": "fuh"}),
"sources": [
 ("Foody, Mì Quảng Bà Mua, Trần Bình Trọng (address 19–21 Trần Bình Trọng, Hải Châu 1; a chain with branches; menu of pork, shrimp, chicken, beef, egg combinations)", "https://www.foody.vn/da-nang/mi-quang-ba-mua-tran-binh-trong"),
 ("Vietnam Airlines travel guide, Mì Quảng Đà Nẵng (origin unclear, developed in the Quảng Nam–Đà Nẵng area; chewy rice noodles, little broth, herbs, rice crackers, chilli, lime; Bà Mua: cook with over 40 years' experience, frog a speciality)", "https://www.vietnamairlines.com/gb/vi/plan-book/travel/travel-guide/mi-quang-da-nang"),
 ("Da Nang Fantasticity, Cồn Market (mì Quảng among the market's savoury dishes)", "https://danangfantasticity.com/en/local-markets/con-market-in-da-nang"),
 (f"{OSM}: Đường Trần Bình Trọng, Hải Châu (street point 16.06596, 108.21868)", "https://www.openstreetmap.org/search?query=Tr%E1%BA%A7n%20B%C3%ACnh%20Tr%E1%BB%8Dng%20H%E1%BA%A3i%20Ch%C3%A2u"),
],
"notes": "⚠️ COORDINATE IS APPROXIMATE, the midpoint of Trần Bình Trọng (a short street, about 250 m), not the shop. OSM has no node for numbers 19–21. The only OSM 'Mì Quảng Bà Mua' node is a different branch on Hồ Nghinh, Sơn Trà (16.066221, 108.243301), which no source read describes. Get the shop's exact point before geofencing. The frog and '40 years' details come from Vietnam Airlines' entry for Bà Mua, which lists the 95A Nguyễn Tri Phương address; that is the chain's cook, not necessarily this branch, hence 'Bà Mua's speciality'. The phở comparison is general framing, not a sourced claim about this shop. Foody's reviews are mixed (service complaints, 2022), so the script makes no quality claims. Chợ Cồn is about 400 m west.",
},
{
"slug": "danang_08_hai_san_be_man",
"title": "Hải Sản Bé Mặn",
"subtitle": "Dine · Võ Nguyên Giáp, Sơn Trà",
"address": "Lot 8 Võ Nguyên Giáp, Mân Thái, Sơn Trà, Đà Nẵng",
"coord": "16.081809, 108.247275",
"body": """\
Here you don't order from the menu so much as from the tanks.

Bé Mặn is on Võ Nguyên Giáp, the beach road on the Sơn Trà side of the river, with the sea just across the street. Hải sản means seafood, and the moment you walk in you'll see the rows of tanks: fish, shellfish and crabs, all still alive.

This is how it works. You walk along the tanks, point at what you'd like, and then say how it should be cooked: grilled, stir-fried, or steamed. Then you sit down and wait for it.

The Michelin Guide lists the place, and it recommends one dish in particular: squid, steamed with ginger. The restaurant's own favourite picture is of grilled oysters dressed with spring-onion oil, which is about as Da Nang as seafood gets.

What I like about a place like this is where it puts the decision. A fine-dining kitchen chooses for you. Here, the menu is whatever's swimming in front of you, and the cooking is your call. It's the oldest way of eating on this coast, with the fishing boats a stroll away.

[beat]

When you've finished, cross the road to the beach and look north. That long green ridge ahead of you is the Sơn Trà peninsula. Follow the coast road round it and you'll reach the great white statue at Linh Ứng pagoda.
""",
"respell": R(**{"Hải Sản Bé Mặn": "hi san beh man", "Bé Mặn": "beh man", "Hải sản": "hi san",
                "Michelin": "mitch e lin"}),
"sources": [
 ("Michelin Guide, Bé Mặn (Lot 8 Võ Nguyên Giáp, Mân Thái, Sơn Trà). ⚠️ The page blocked every direct fetch; the address was read from its content as returned by web search", "https://guide.michelin.com/en/da-nang-region/da-nang_2984390/restaurant/be-man"),
 ("Vietnam Découverte, 7 restaurants abordables recommandés par Michelin à Da Nang (choose seafood on the spot, then grilled, stir-fried or steamed; Michelin recommends steamed squid with ginger; photo credited to Hải Sản Bé Mặn of grilled oysters with spring-onion fat)", "https://vietnamdecouverte.com/7-restaurants-abordables-recommandes-par-michelin-a-da-nang"),
 (f"{OSM}: Bé Man, Đường Võ Nguyên Giáp, Sơn Trà (16.08181, 108.24728)", "https://www.openstreetmap.org/search?query=B%C3%A9%20M%E1%BA%B7n%20%C4%90%C3%A0%20N%E1%BA%B5ng"),
],
"notes": "⚠️ Thin primary sourcing: no official site found; Michelin's page could not be fetched directly. The tank-and-choose method and the squid recommendation come from Vietnam Découverte's summary of Michelin. 'The oldest way of eating on this coast' is framing, not a sourced claim, and 'fishing boats a stroll away' is general; cut either if you want the script strictly sourced. The Linh Ứng statue is about 4.5 km away round the peninsula: a drive, not a walk.",
},
{
"slug": "danang_09_madame_lan",
"title": "Madame Lân",
"subtitle": "Dine · 4 Bạch Đằng, on the Hàn River",
"address": "4 Bạch Đằng, Hải Châu, Đà Nẵng",
"coord": "16.081355, 108.222966",
"body": """\
One family story, and several hundred dishes from right across Vietnam.

Madame Lân is at number four Bạch Đằng, on the bank of the Hàn River, towards the northern end of the riverside road. It opened in 2012. The building is large, set among greenery, and the restaurant describes it as a meeting of old and new architecture.

The name comes from a person, or at least from a story. The restaurant tells it as a family meal centred on a mother, Mẹ Lân, and the idea behind the whole place is what it calls trọn vẹn: wholeness. Everyone at one table, with a little of everything.

That's why the menu is so long. It runs to hundreds of dishes from all the regions of the country, the traditional sitting beside the modern. You could, in one sitting, eat your way from north to south.

Here's the thing. For a visitor, Vietnamese food can feel like a hundred separate addresses, one dish to each shop: noodles on this street, pancakes down that alley, seafood on the beach. A place like this does the opposite, and puts the whole country on one table. That's not how most people here eat from day to day. But it's a very good way of finding out what you'd like to go looking for afterwards.

[beat]

It opens at half past six in the morning, so it works for breakfast. Afterwards, walk south along Bạch Đằng, with the river on your left. In about a quarter of an hour you'll reach the Hàn River Bridge, the one that swings open at night.
""",
"respell": R(**{"Madame Lân": "madam lun", "Mẹ Lân": "meh lun", "trọn vẹn": "tron ven"}),
"sources": [
 ("Madame Lân, official site (opened 2012 on the Hàn; 04 Bạch Đằng; open 6:30–21:30; hundreds of dishes from Vietnam's regions, traditional and modern)", "https://madamelan.vn/"),
 ("Madame Lân, Về chúng tôi (architecture blending old and new in a nature-filled space; the 'Trọn Vẹn' philosophy; the family-meal story of Mẹ Lân)", "https://madamelan.vn/ve-chung-toi"),
 ("English Wikipedia, Han River Bridge (swing bridge, opens at night at weekends)", "https://en.wikipedia.org/wiki/Han_River_Bridge"),
 (f"{OSM}: Madame Lan, Hải Châu (16.08136, 108.22297)", "https://www.openstreetmap.org/search?query=Madame%20Lan%20%C4%90%C3%A0%20N%E1%BA%B5ng"),
],
"notes": "The site's Michelin Selected (2024–26) claim is self-reported and not verified on Michelin, so it is left out. Walking distance to the Hàn River Bridge's western ramp (16.0720, 108.2256) is about 1 km: 12–15 minutes. Bạch Đằng runs along the west bank, so walking south the river is on the left. The OSM point sits on the Trần Phú side of the plot; the address is on Bạch Đằng, the same block.",
},
# ───────────────────────────── DRINK ─────────────────────────────
{
"slug": "danang_10_xliii_specialty_coffee",
"title": "XLIII Specialty Coffee (formerly 43 Factory Coffee Roaster)",
"subtitle": "Drink · Ngô Thì Sĩ, Ngũ Hành Sơn",
"address": "Lô 422 Ngô Thì Sĩ, Bắc Mỹ An, Ngũ Hành Sơn, Đà Nẵng",
"coord": "16.048077, 108.245975",
"body": """\
In Da Nang, the number forty-three is on the front of every local car.

On Ngô Thì Sĩ, a few streets back from the beach, look for a building of brick, steel and glass with a pond in front of it. This opened in 2019 as 43 Factory Coffee Roaster, and it has since been renamed XLIII, which is forty-three in Roman numerals. Forty-three is the code on Da Nang's number plates. The name is a quiet bit of civic pride from its co-founder, Lê Đắc Thành, who was born and raised here.

The building is by a Da Nang practice, 85 Architecture, in double clay brick, steel and glass. Have a look at how you get in. There's a koi pond, and the way through it is a concrete walkway, straight across the water. Inside there are sunken stone booths, a tree that grows up to the floor above, and a roof that's been compared to a bird's wing.

Then the coffee. This is a specialty roaster, and it only uses arabica, imported from individual farms abroad and traced lot by lot. It roasts light, on purpose, to let the character of each bean come through, rather than burning it into the dark, strong flavour much of the city grew up on.

And that's rather the point. Da Nang drinks coffee from before dawn till late at night. This place takes that habit, and pours it the way the rest of the specialty world does.

[beat]

Before you go in, stand at the edge of the pond and look at the building's reflection. And if you'd like a contrast afterwards, Chợ Bắc Mỹ An, the neighbourhood market, is about ten minutes' walk away, at its liveliest in the afternoon.
""",
"respell": R(**{"XLIII": "ex ell eye eye eye", "43 Factory": "forty three factory", "Ngô Thì Sĩ": "ngo tee shee",
                "Lê Đắc Thành": "leh dak tahn", "85 Architecture": "eighty five architecture",
                "koi": "koy", "arabica": "a rab ik a"}),
"sources": [
 ("Sprudge, Inside 43 Factory Coffee Roaster's stunning Da Nang café (15 May 2019: co-founder Lê Đắc Thành, born and raised in Da Nang; '43' from the first digits of Da Nang licence plates; koi pond crossed by a concrete walkway; sunken stone booths; tree to the second floor; bird-wing roof; address Lô 419/422 Ngô Thì Sỹ)", "https://sprudge.com/vietnam-inside-43-factory-coffee-roasters-stunning-da-nang-cafe-140742.html"),
 ("Daily Coffee News, DCN design showcase: 43 Factory (19 Sep 2019: lead architect 85 Architecture; double clay bricks, steel and glass)", "https://dailycoffeenews.com/2019/09/19/dcn-design-showcase-43-factory-in-da-nang-vietnam"),
 ("43 Factory / XLIII Coffee, Philosophy (rebrand to XLIII; 100% arabica imported directly, traced to farm and lot; light roast)", "https://43factory.coffee/philosophy/"),
 ("The Local Beans, Giới thiệu (Da Nang drinks coffee from before dawn to late at night)", "https://thelocalbeans.com/gioi-thieu/"),
 (f"{OSM}: XLIII Specialty Coffee, 422 Đường Ngô Thì Sĩ (16.04808, 108.24598), matches the address", "https://www.openstreetmap.org/search?query=XLIII%20Specialty%20Coffee"),
],
"notes": "Opening year: Sprudge is dated May 2019 and the company was registered 18 Jun 2019. The 'dark, strong flavour much of the city grew up on' is framing that contrasts with the light roast; it is not a sourced statistic. Bắc Mỹ An market (16.0417, 108.2425) is about 800 m away. DCN's page carries unrelated spam in its project text; only the architect credit and materials were taken from it.",
},
{
"slug": "danang_11_the_local_beans",
"title": "The Local Beans",
"subtitle": "Drink · Phan Châu Trinh, Hải Châu",
"address": "186–190 Phan Châu Trinh, Nam Dương, Hải Châu, Đà Nẵng",
"coord": "16.061471, 108.219501",
"body": """\
In Da Nang, people don't just have a coffee in the morning. They have one before dawn, another mid-morning, another after lunch, and quite often one more very late at night.

That isn't my observation. It's how the Local Beans describes its own city. You're on Phan Châu Trinh, in Hải Châu, outside the chain's roastery café. It's a wide one, taking up three street numbers, one eighty-six to one ninety, with tables out front and a good deal of bare concrete inside.

The Local Beans started in 2013 at a single address, number seventy-two Lê Đình Dương, and grew from there. Its stated aim is to look after a good local habit, using beans from growing regions right across Vietnam, and here they roast them as well as pour them. At the tables, you'll usually find people with laptops, because this branch doubles as a co-working space.

If you're ordering, the phin is the one to have: the little metal filter that sits on top of the glass and drips, slowly, while you wait. Pandan coffee is the local twist.

And they put the habit rather nicely. There's an old Vietnamese saying that a piece of betel is how a conversation begins. In Da Nang, they say, it isn't betel. It's a cup of coffee. And when somebody says cà phê đi, let's go for coffee, it's a greeting as much as an invitation.

[beat]

From here, walk north up Phan Châu Trinh to number one fifty-five, the home of tuồng, central Vietnam's classical opera. And if you find yourself saying cà phê đi to someone before you leave the city, you'll know exactly where you picked it up.
""",
"respell": R(**{"Lê Đình Dương": "leh din zuong", "cà phê đi": "kah feh dee", "Phan Châu Trinh": "fahn chow trin", "tuồng": "twong", "phin": "fin", "Nam Dương": "nahm zuong"}),
"sources": [
 ("The Local Beans, Giới thiệu (began 2013 at 72 Lê Đình Dương; 'born locally'; looking after good habits; beans from growing regions across the country; Da Nang drinks coffee at all hours; not betel but coffee begins a conversation; 'Cà Phê Đi' as a greeting)", "https://thelocalbeans.com/gioi-thieu/"),
 ("The Local Beans, Liên hệ (Cơ sở 3: 186 - 188 - 190 Phan Châu Trinh, Nam Dương, Hải Châu)", "https://thelocalbeans.com/lien-he/"),
 ("Laptop Friendly Cafe, The Local Beans | Coffee - Roastery & co-Working Space (186 Phan Châu Trinh; industrial concrete interior; outdoor seating; roasts on site; co-working pass; Vietnamese phin handbrew, pandan coffee, cold brew)", "https://laptopfriendlycafe.com/cafes/da-nang/the-local-beans-coffee-roastery-coworking-space-da-nang"),
 ("Google Maps listing via moandanang (186 Phan Châu Trinh at 16.0614708, 108.2195006)", "https://moandanang-astro.pages.dev/en/restaurant/g_ChIJZ-P8KgAZQjERSzFxeVWi-7Y-the-local-beans-coffee-roastery-co-working-space-da-nang"),
 (f"{OSM}: reverse lookup of that point returns 'The Local Bean, 186, Đường Phan Châu Trinh, Nam Dương', so the two agree", "https://www.openstreetmap.org/?mlat=16.061471&mlon=108.219501#map=19/16.061471/108.219501"),
 ("Wanderlog: The Local Beans Cafe, 56A Lê Hồng Phong, listed 'Permanently closed' (why the tour moved here)", "https://wanderlog.com/place/details/1506851/the-local-beans-cafe"),
],
"notes": "Moved 2026-12-12 from 56 Lê Hồng Phong, which the owner reports no longer exists and Wanderlog marks permanently closed. The brand's own site still lists it, so do not trust that list. The bare concrete and outdoor tables rest on one source (Laptop Friendly Cafe); confirm on the ground. The Tuồng theatre is about 700 m north at 155 Phan Châu Trinh. The betel saying ('miếng trầu là đầu câu chuyện') is the one the brand plays on.",
},
{
"slug": "danang_12_cong_ca_phe_bach_dang",
"title": "Cộng Cà Phê, Bạch Đằng",
"subtitle": "Drink · the riverside branch",
"address": "Bạch Đằng, Hải Châu, Đà Nẵng",
"coord": "16.069025, 108.224971",
"body": """\
Olive-green walls, military surplus, and the feel of a canteen from forty years ago. All of it is deliberate.

On Bạch Đằng, the riverside road, find the Cộng Cà Phê with its army-green front. Face the river, then look left, to the north. A few hundred metres away you'll see the Hàn River Bridge.

Cộng began in 2007 in Hanoi, on Triệu Việt Vương Street, and its founder was Linh Dung, a former singer. The look is borrowed from what Vietnamese call the subsidy period, the nineteen-seventies and eighties, and it's done with a wink: olive-green walls and army memorabilia.

That nostalgia has travelled a very long way. There are now more than a hundred Cộng cafés across three continents, with the first in North America opening in Toronto in 2023, and the first in Europe in Paris in 2025.

The coffee is Vietnamese style, made with condensed milk or with coconut milk. If you've never had coconut coffee, that's the one to try here.

Here's what I find interesting about it. For many people who lived through them, those were not easy years. Their grandchildren have turned them into a style, and then exported it. You can read that as kitsch, or as a country comfortable enough to look back with a smile. It's probably a bit of both.

[beat]

When you've finished, walk north along the river to the western ramp of the Hàn River Bridge. There's a plaque there, listing what was donated to build it.
""",
"respell": R(**{"Cộng Cà Phê": "kong kah feh", "Cộng": "kong", "Triệu Việt Vương": "tree oh vee et vuong",
                "Linh Dung": "ling yoong"}),
"sources": [
 ("English Wikipedia, Cộng Cà Phê (founded 2007 in Hanoi on Triệu Việt Vương by Linh Dung, former singer; retro quasi-military look from the 1970s–80s subsidy period; olive green and military memorabilia; condensed or coconut milk; more than 100 cafés on three continents as of 2025; Toronto 2023, Paris 2025)", "https://en.wikipedia.org/wiki/C%E1%BB%99ng_C%C3%A0_Ph%C3%AA"),
 ("Cộng Cà Phê, store list (a 'Bạch Đằng' store among four in Da Nang)", "https://congcaphe.com/stores"),
 ("English Wikipedia, Han River Bridge (plaque on the western ramp recording donations)", "https://en.wikipedia.org/wiki/Han_River_Bridge"),
 (f"{OSM}: Cộng Cà Phê, Đường Bạch Đằng (16.06903, 108.22497)", "https://www.openstreetmap.org/search?query=C%E1%BB%99ng%20C%C3%A0%20Ph%C3%AA%20B%E1%BA%A1ch%20%C4%90%E1%BA%B1ng"),
],
"notes": "The en-Wikipedia page was read via the web-fetch agent; the vi page (no sources) adds nothing used here. The official store list names a Bạch Đằng store but gives no street number, so no number is given. The bridge's western ramp (16.07199, 108.22555) is about 330 m north. 'Not easy years' is a general characterisation of the period, softened deliberately.",
},
{
"slug": "danang_13_sky36",
"title": "SKY36",
"subtitle": "Drink · the top of the Novotel tower, Bạch Đằng",
"address": "Floors 35–37, Novotel, 36–38 Bạch Đằng, Hải Châu, Đà Nẵng",
"coord": "16.077257, 108.223641",
"body": """\
From up here, Da Nang stops being a list of places and turns into a map.

You're at SKY36, at the top of the Novotel tower on Bạch Đằng, spread over the thirty-fifth, thirty-sixth and thirty-seventh floors. It calls itself the highest skybar in Da Nang. Find a place at the edge facing east, over the river.

Start with the river itself, the Hàn, flowing north into the bay off to your left. Now count the bridges. Nearest, just down to your right, is the Hàn River Bridge, the swing bridge, opened in 2000. Further south, look for the Dragon Bridge. And far to your left, where the river meets the bay, the long suspension bridge at Thuận Phước, nearly two kilometres from end to end.

Across the water lies the Sơn Trà side of the city, and beyond it Mỹ Khê, a beach that runs for about ten kilometres down the coast. Away to the north-east is the dark ridge of the Sơn Trà peninsula, where a white statue of the bodhisattva of mercy stands sixty-seven metres tall.

And here's the thing worth noticing. Those three bridges opened in 2000, 2009 and 2013. The crossings that tie this city together are, almost all of them, younger than most of the people drinking up here.

[beat]

The bar opens at six in the evening. If you're here at a weekend, stay on, keep your eyes on the Dragon Bridge, and you'll see it breathe fire.
""",
"respell": R(**{"SKY36": "sky thirty six", "Novotel": "novo tel", "bodhisattva": "boddy sat va"}),
"sources": [
 ("SKY36, official site (floors 35–37, Novotel, 36–38 Bạch Đằng; 'Skybar cao nhất Đà Nẵng'; open 18:00–02:00)", "https://sky36.vn/"),
 ("English Wikipedia, Han River Bridge (opened 29 March 2000; swing bridge)", "https://en.wikipedia.org/wiki/Han_River_Bridge"),
 ("English Wikipedia, Thuan Phuoc Bridge (1,850 m; opened 19 July 2009)", "https://en.wikipedia.org/wiki/Thuan_Phuoc_Bridge"),
 ("English Wikipedia, Dragon Bridge (Da Nang) (opened 29 March 2013; fire and water shows on weekend nights)", "https://en.wikipedia.org/wiki/Dragon_Bridge_(Da_Nang)"),
 ("VietnamNet, My Khe one of the most attractive beaches on the planet (a 10 km beach from Sơn Trà to the Marble Mountains)", "https://vietnamnet.vn/en/my-khe-one-of-the-most-attractive-beaches-on-planet-564045.html"),
 ("Search-result summaries of Vietnamese press on Linh Ứng Bãi Bụt (statue 67 m)", "https://baomoi.com/chua-linh-ung-bai-but-diem-den-tam-linh-dat-da-thanh-c38968222.epi"),
 (f"{OSM}: SKY36 NIGHTCLUB (16.07726, 108.22364)", "https://www.openstreetmap.org/search?query=SKY36"),
],
"notes": "SKY36's own pages conflict ('highest in Da Nang' in the body, 'highest in Vietnam' in a footer); the script uses the narrower claim and attributes it. Directions checked against coordinates: Hàn River Bridge 16.072 (south, to the right facing east), Dragon Bridge 16.061 (further south), Thuận Phước 16.095–16.100 (north, left), Linh Ứng statue 16.100, 108.278 (north-east). 'Younger than most of the people drinking up here' is framing. The Dragon Bridge show schedule is from Wikipedia and may be out of date; the script says only 'at a weekend'.",
},
# ───────────────────────────── SHOP ─────────────────────────────
{
"slug": "danang_14_cho_han",
"title": "Chợ Hàn (Han Market)",
"subtitle": "Shop · between Trần Phú and Bạch Đằng",
"address": "119 Trần Phú, Hải Châu, Đà Nẵng",
"coord": "16.068352, 108.224283",
"body": """\
In the seventeenth century, a route map of this coast told travellers where to stop and eat. Right here.

This is Chợ Hàn, the Hàn Market, filling the block between Trần Phú, Bạch Đằng, Hùng Vương and Nguyễn Thái Học streets, a short walk from the Hàn River Bridge. Stand on the Bạch Đằng side for a moment, with the river behind you, and face the market.

A seventeenth-century route map of the country describes the road south from the Hải Vân Pass as a list of stops, which runs, roughly: eat at Hải Vân, stay the night, eat at Hàn Market, stay again, eat at the storehouse in Hội An. And a temple stele carved in 1657 records that the local commune came into being at the same time as this market. So the market is older than almost everything around it.

Much later, when Da Nang, then called Tourane, became a French concession at the end of the nineteenth century, the French rebuilt the market solidly, with stalls and kiosks. They even gave it a little railway station of its own, to carry goods to the main line. The building in front of you is from 1990, two floors, with the stalls laid out by trade.

Inside, look for the food that Da Nang is known for: fish sauce, dried fish, and local dried goods. And look for the fabric. This market is famous for áo dài, the long Vietnamese tunic, which tailors here will sew by hand and have ready for you within the hour.

What I love about Chợ Hàn is that the building is fairly ordinary, and the institution isn't. The walls have been rebuilt more than once. The habit of stopping here to eat and trade has lasted for centuries.

[beat]

Before you leave, buy a bottle of fish sauce or a bag of dried squid, and you'll be doing just what that seventeenth-century traveller was told to do. Then head south along Trần Phú. The cathedral is a couple of minutes' walk away.
""",
"respell": R(**{"Hùng Vương": "hoong vuong", "Nguyễn Thái Học": "nwin tie hok", "stele": "steely"}),
"sources": [
 ("Da Nang Fantasticity, Han Market (28 Sep 2024: bounded by Tran Phu, Bach Dang, Hung Vuong and Nguyen Thai Hoc; rebuilt in 1990 with two floors; goods allocated by category; ao dai hand-sewn within an hour; fish sauce, dried foods; 17th-century route map 'eat at Han Quang Market'; Long Thu pagoda stele of 1657; French concession, Tourane Marché station)", "https://danangfantasticity.com/en/han-market-2/"),
 ("Vietnamese Wikipedia, Chợ Hàn (formed from 1940; new building begun 1989)", "https://vi.wikipedia.org/wiki/Ch%E1%BB%A3_H%C3%A0n"),
 (f"{OSM}: Chợ Hàn (16.06835, 108.22428)", "https://www.openstreetmap.org/search?query=Ch%E1%BB%A3%20H%C3%A0n"),
],
"notes": "Dates conflict: Wikipedia says the market 'formed' in 1940 and the new building was begun in 1989; the city's tourism site gives the 17th-century origin and 1990 for the rebuild. The script uses the tourism site's account, saying the current building is from 1990 (begun 1989 per Wikipedia). The route-map quotation is paraphrased because the intermediate stops' names (Chan Dang, Tu Cu) could not be confirmed with diacritics. 'Older than almost everything around it' is framing. Which goods sit on which floor is not stated in any source, so the script does not assign floors. The street address is the commonly listed one and was not read in a primary source. The cathedral (156 Trần Phú, 16.0667) is about 200 m south.",
},
{
"slug": "danang_15_cho_con",
"title": "Chợ Cồn (Con Market)",
"subtitle": "Shop · Hùng Vương at Ông Ích Khiêm",
"address": "290 Hùng Vương, Hải Châu, Đà Nẵng",
"coord": "16.068127, 108.214521",
"body": """\
This market is named after the ground it was built on, which was a sand dune.

Where Hùng Vương meets Ông Ích Khiêm, in Hải Châu, look for the cluster of market buildings. Chợ Cồn is one of the largest markets in Da Nang, and it's not one building but several: a three-storey block, two two-storey ones, and six single-storey halls.

Cồn means a mound, or a dune. The first stalls here stood on a sandy rise among reeds and little creeks, and they were simple bamboo huts. People called it the market on the dune, and by the nineteen-forties the name was fixed.

In 1984 the market was rebuilt in three storeys and officially renamed the Da Nang Commercial Centre. In 2012, at the residents' request, the city council gave it its old name back.

Now, the real reason to come is to eat. There's a tidy indoor food court and an outdoor street-food area. Inside, look for bánh bèo, the little water-fern cakes; bánh căn, mini pancakes; snails; and mì Quảng, the region's noodles. Outside, there's bánh canh, a thick noodle soup, a sweet banana tapioca pudding, and grilled dried squid.

I've always rather liked the story of the name. A city builds a commercial centre and gives it a proper official title. The people carry on calling it after a sand dune. And, nearly thirty years later, the city gives in.

[beat]

On your way out, wander through the dried goods: squid, shrimp, fish and all kinds of fermented sauces. It's where a lot of people buy the flavours of Da Nang to take home.
""",
"respell": R(**{"Cồn": "kon", "Ông Ích Khiêm": "ong ik kee em", "Hùng Vương": "hoong vuong",
                "bánh bèo": "bahn beh oh", "bánh căn": "bahn kun", "bánh canh": "bahn kahn"}),
"sources": [
 ("Da Nang Fantasticity, Cồn Market in Da Nang (one of the largest markets; a three-storey building, two two-storey buildings and six single-storey houses; named for its beginnings on a sand dune; indoor food court and outdoor 'Street Food' area; bánh bèo, bánh xèo, bánh căn, ốc hút, mì Quảng; bánh canh, chè chuối, bánh bột lọc, ram cuốn cải, grilled dried squid; dry goods section)", "https://danangfantasticity.com/en/local-markets/con-market-in-da-nang"),
 ("Vietnamese Wikipedia, Chợ Cồn (name from the 1940s, on a high mound; first built on a sand mound with reeds and creeks, bamboo-hut stalls; rebuilt December 1984 as 3 storeys, renamed Trung tâm Thương nghiệp Đà Nẵng; renamed Chợ Cồn in 2012 at residents' request; between Hùng Vương and Ông Ích Khiêm)", "https://vi.wikipedia.org/wiki/Ch%E1%BB%A3_C%E1%BB%93n"),
 (f"{OSM}: Chợ Cồn (16.06813, 108.21452)", "https://www.openstreetmap.org/search?query=Ch%E1%BB%A3%20C%E1%BB%93n"),
],
"notes": "Location wording differs: the tourism site says the crossroads of Quang Trung and Ông Ích Khiêm; Wikipedia says between Hùng Vương and Ông Ích Khiêm. The script uses Hùng Vương/Ông Ích Khiêm, which matches the OSM point. The 1984 rebuild and 2012 renaming are from Wikipedia (citing Báo Đà Nẵng, 23 Jul 2012). '1984 to 2012' is 28 years, hence 'nearly thirty years'. The street number is the commonly listed one, not read in a primary source.",
},
{
"slug": "danang_16_non_nuoc_stone_village",
"title": "Làng đá mỹ nghệ Non Nước (Non Nuoc Stone Carving Village)",
"subtitle": "Shop · the foot of the Marble Mountains",
"address": "Huyền Trân Công Chúa, Ngũ Hành Sơn, Đà Nẵng",
"coord": "16.000952, 108.266643",
"body": """\
Every workshop on this road traces its craft back to one man who came here from the north.

You're at the foot of the Marble Mountains, in Non Nước, the stone carving village. Look along the road: workshop after workshop, with finished pieces standing out the front, from teacups to life-size statues.

The craft is said to have been brought here by Huỳnh Bá Quát, a stonemason from Thanh Hóa province, far to the north, who settled here. Exactly when depends on whom you ask. The city's tourism office says the seventeenth century. A newspaper report in 2014 said the late eighteenth. Either way, the skill has been handed down for generations, traditionally from father to son, and taught by hand.

Have a look at what's on display, and you'll see three broad kinds of work. Things for everyday life: teapots, bowls, vases and column bases. Things for faith: Buddhas and Arhats, the Virgin Mary and the Infant Jesus, quite often side by side. And a speciality of this coast, reproductions of Cham sculpture: Shiva and Ganesha, dancing maidens, the sacred bull and the sacred bird. Between them, the village turns out more than eighty thousand pieces a year.

Here's the twist. For centuries, the mountains above you supplied the stone. Today, quarrying them is banned. The stone you see now is brought in: white from Nghệ An, black from Ninh Bình, sandstone from Quảng Nam.

[beat]

In 2014 the village was added to Vietnam's national list of intangible cultural heritage, as a traditional craft. So if you'd like to see the heritage rather than the shop, look for a workshop where somebody is actually carving, and ask whether you might watch for a minute.
""",
"respell": R(**{"Huỳnh Bá Quát": "hwin bah kwat", "Thanh Hóa": "tahn hwah", "Arhats": "ar hats",
                "Shiva": "sheeva", "Ganesha": "ga nay sha", "Nghệ An": "ngeh ahn", "Ninh Bình": "nin bing"}),
"sources": [
 ("Da Nang Fantasticity, Non Nước Traditional Stone Carving Village (established around the 17th century by Huỳnh Bá Quát from Thanh Hóa; everyday, religious, Cham and decorative statues; more than 80,000 products a year; father-to-son, hands-on teaching; inscribed 2014 on the National Intangible Cultural Heritage List, traditional handicrafts)", "https://danangfantasticity.com/en/culture-en/non-nuoc-traditional-stone-carving-village"),
 ("Tuoi Tre News, Vietnam's ancient stone carving village receives national heritage certificate (31 Aug 2014: recognised 24 May; 'established in the late 18th century by Huynh Ba Quat'; at the foot of the Marble Mountains)", "https://tuoitrenews.vn/news/lifestyle/20140831/vietnam%E2%80%99s-ancient-stone-carving-village-receives-national-heritage-certificate/6729.html"),
 ("Vietnamese Wikipedia, Ngũ Hành Sơn (quarrying on the mountains banned; white stone from Nghệ An, black cẩm stone from Ninh Bình, sandstone from Quảng Nam)", "https://vi.wikipedia.org/wiki/Ng%C5%A9_H%C3%A0nh_S%C6%A1n"),
 (f"{OSM}: Làng đá mỹ nghệ Non Nước, attraction (16.00095, 108.26664)", "https://www.openstreetmap.org/search?query=L%C3%A0ng%20%C4%91%C3%A1%20m%E1%BB%B9%20ngh%E1%BB%87%20Non%20N%C6%B0%E1%BB%9Bc"),
],
"notes": "The founding date is genuinely disputed (17th vs late 18th century) and the script says so rather than picking one. OSM has two features with this name: an 'attraction' node (used) and an industrial landuse polygon centred at 15.98947, 108.24993. The attraction point is on the road at the foot of the mountains. The street name in the address is the commonly cited one and was not read in a primary source.",
},
{
"slug": "danang_17_cho_bac_my_an",
"title": "Chợ Bắc Mỹ An",
"subtitle": "Shop · 25 Nguyễn Bá Lân, Ngũ Hành Sơn",
"address": "25 Nguyễn Bá Lân, Ngũ Hành Sơn, Đà Nẵng",
"coord": "16.041681, 108.242476",
"body": """\
This market has fed generations of economics students, and that's the best recommendation a food market can get.

You're at Chợ Bắc Mỹ An, number twenty-five Nguyễn Bá Lân, a few streets back from Mỹ Khê beach. Right next door is the Da Nang University of Economics, and for years this market has been, as one guide puts it, the students' second kitchen.

It's not one of the big tourist markets like Hàn or Cồn. It's a neighbourhood market, and it runs on a neighbourhood's clock. From early morning until about eleven it's fresh food, vegetables, and breakfast, things like fish-cake noodles and mì Quảng. Then it goes quiet. Somewhere around two in the afternoon, the snack stalls wake up, and from then until about half past five is the time to come.

So what do you eat? Start with kem bơ: avocado, blended by hand into something halfway between ice cream and a milkshake, rich and not too sweet. Then ốc hút, snails you suck out of the shell. And if you're properly hungry, bún mắm nêm: rice noodles with roast pork and beef sausage, green jackfruit, peanuts and herbs, under a fermented anchovy sauce sharpened with pineapple, garlic and chilli.

Here's what I like about it. Nobody designed this for visitors. It's where people who live here come to eat cheaply, between lectures or after work. You're very welcome, but you're a guest in somebody else's afternoon.

[beat]

From about four o'clock, look out by the motorbike parking for the cart selling bánh bột lọc, little translucent tapioca dumplings, sold by the boxful. Get there before six, mind. After that, the best stalls start to sell out.
""",
"respell": R(**{"Nguyễn Bá Lân": "nwin bah lun", "kem bơ": "kem buh", "ốc hút": "ok hoot",
                "bún mắm nêm": "boon mum nem", "bánh bột lọc": "bahn bot lok", "Cồn": "kon"}),
"sources": [
 ("Vietnam Booking, Chợ Bắc Mỹ An Đà Nẵng (25 Nguyễn Bá Lân; next to the University of Economics (DUE), its students' 'second kitchen'; ~6:00 fresh food and breakfasts such as bún chả cá and mì Quảng; 14:00–17:30 snack peak: kem bơ, ốc hút, bún mắm; after 18:00 stalls sell out; not as busy as Chợ Cồn or Chợ Hàn)", "https://www.vietnambooking.com/du-lich/blog-du-lich/cho-bac-my-an-da-nang.html"),
 ("mia.vn, Oanh tạc chợ Bắc Mỹ An (bún mắm nêm with roast pork, beef sausage, young jackfruit, peanuts, herbs, sauce with pineapple, garlic, chilli; kem bơ hand-blended, rich and not too sweet; bánh bột lọc sold by the box at the parking area from about 4 pm), as returned by web search", "https://mia.vn/cam-nang-du-lich/oanh-tac-cho-bac-my-an-13294"),
 (f"{OSM}: Chợ Bắc Mỹ An (16.04168, 108.24248)", "https://www.openstreetmap.org/search?query=Ch%E1%BB%A3%20B%E1%BA%AFc%20M%E1%BB%B9%20An"),
],
"notes": "The mia.vn page returned only a stub to a direct fetch (64 characters); its details were read via web search's summary of the page. 'Translucent tapioca dumplings' is the standard description of bánh bột lọc, not from a source. 'Fermented anchovy sauce' glosses mắm nêm; the sources call it mắm nêm, flavoured with pineapple, garlic and chilli. Hours conflict between sources (6:00–19:00 vs 8:00–22:00); the script follows Vietnam Booking's time-of-day breakdown.",
},
# ───────────────────────────── VISIT ─────────────────────────────
{
"slug": "danang_18_museum_of_cham_sculpture",
"title": "Bảo tàng Nghệ thuật Điêu khắc Chăm Đà Nẵng (Museum of Cham Sculpture)",
"subtitle": "Visit · 2 Tháng 9, at the western end of the Dragon Bridge",
"address": "02 Đường 2 Tháng 9, Hải Châu, Đà Nẵng",
"coord": "16.060120, 108.223084",
"body": """\
Before there was a museum here, there was simply a garden full of statues, and nowhere to put them.

You're at the Museum of Cham Sculpture, on a low rise above the Hàn River, a few minutes' walk from the western end of the Dragon Bridge. Stand back far enough to take in the old building at the front: pale walls, tall pointed roofs, and long galleries open to the daylight.

For twenty years before it was built, French scholars of the École française d'Extrême-Orient had been bringing Cham sculpture here from ruined temples across the region, and leaving it in the garden. In 1902 the archaeologist Henri Parmentier proposed a proper museum. Work began in 1915, and it opened in 1919 as the Musée de Tourane, with a little over a hundred and sixty pieces.

Have a look at the building itself. The architects, Delaval and Auclair, took European lines and dressed them with motifs from Cham temple towers. Those pointed roofs are the giveaway. It's a colonial building, certainly, but one designed to look as though it belonged to the things it was built to hold.

Inside, Parmentier arranged the collection by where each piece was found, and that's worth knowing as you walk round. Each room is, in effect, a different place: Mỹ Sơn, Trà Kiệu, Đồng Dương. It's the largest collection of Cham sculpture anywhere.

[beat]

Look out for the national treasures. The museum holds twelve, among them an altar from Mỹ Sơn and a figure of Durga. And take a moment in the 2002 annex too. It gives you a sense of just how much there was to house.
""",
"respell": R(**{"École française d'Extrême-Orient": "french school of the far east",
                "Henri Parmentier": "on ree par mon tee ay", "Parmentier": "par mon tee ay",
                "Musée de Tourane": "mew zay de too rahn", "Delaval": "della val", "Auclair": "oh clair",
                "Mỹ Sơn": "mee shun", "Trà Kiệu": "trah kee oh", "Đồng Dương": "dong zuong",
                "Durga": "der ga"}),
"sources": [
 ("Museum of Cham Sculpture, Museum history (collection gathered by EFEO from the late 19th century; 1902 proposal by Henri Parmentier; construction from 1915 on a hillock above the Hàn; architects Delaval and Auclair; European Gothic lines with Cham temple tower motifs, pointed roofs, galleries in daylight; 1919 opened as Musée de Tourane with over 160 artefacts; 2002 annex; 2016 restoration)", "https://chammuseum.vn/en/museum-history/"),
 ("English Wikipedia, Museum of Cham Sculpture (the site was a 'garden of sculptures' for the twenty years before; Parmentier arranged the display by site of origin: Mỹ Sơn, Trà Kiệu, Đồng Dương and others; world's largest collection of Cham sculpture)", "https://en.wikipedia.org/wiki/Museum_of_Cham_Sculpture"),
 ("Museum of Cham Sculpture, official site (12 national treasures including Durga and the My Son E1 altar)", "https://chammuseum.vn/en"),
 (f"{OSM}: Bảo tàng Nghệ thuật Điêu khắc Chăm Đà Nẵng (16.06012, 108.22308)", "https://www.openstreetmap.org/search?query=B%E1%BA%A3o%20t%C3%A0ng%20%C4%90i%C3%AAu%20kh%E1%BA%AFc%20Ch%C4%83m"),
],
"notes": "'Largest collection anywhere' is Wikipedia's (uncited) claim. The 2002 annex: the museum says nearly 2,000 m², Wikipedia 1,000 m²; no figure is used. Architects' spelling: the museum writes Delaval, Wikipedia Deleval; the museum's is used. Distance from the Dragon Bridge's western end is about 300 m.",
},
{
"slug": "danang_19_da_nang_cathedral",
"title": "Nhà thờ Chính tòa Đà Nẵng (Da Nang Cathedral)",
"subtitle": "Visit · 156 Trần Phú",
"address": "156 Trần Phú, Hải Châu, Đà Nẵng",
"coord": "16.066682, 108.223058",
"body": """\
Look right to the top of the spire. That bird up there is not the French cockerel.

You're on Trần Phú, outside number one hundred and fifty-six, in front of Da Nang Cathedral. In front of the main door stand two statues, Saint Peter and Saint Paul. Now let your eye climb the bell tower, past the pointed Gothic windows, all the way to the lightning rod at the very top. On it sits a grey metal bird. That's why everyone in Da Nang calls this Nhà thờ Con Gà: the Rooster Church.

The parish priest, Father Louis Vallet, sketched the design himself. Work began in February 1923, and the church was consecrated in September 1924. Who actually built it is the more interesting story. Contractors came and went, until three brothers named Võ, from the woodworking village of Kim Bồng near Hội An, took it on, for twenty thousand đồng. At times there were three hundred people on site, and more than five thousand bamboo poles holding up the scaffolding.

Now, back to that bird. It's a weathervane, hollow and light, so it can turn with the wind. People here once said you could read the weather from it. And the parish is quite clear about what it means. Not the Gallic cockerel of France, but the cock that crowed when Saint Peter denied Christ three times. It's a symbol of repentance, sitting right above the statue of Peter at the door.

[beat]

So this is a French priest's Gothic church, built by craftsmen from a Vietnamese village, topped with a reminder about getting things wrong. If you have a few minutes, walk round to the back right-hand corner. There's a grotto there modelled on Lourdes, opened in February 1940.
""",
"respell": R(**{"Nhà thờ Con Gà": "nya toh kon gah", "Louis Vallet": "loo ee vah lay", "Vallet": "vah lay",
                "Võ": "vo", "Kim Bồng": "kim bong", "đồng": "dong", "Lourdes": "loord", "Gallic": "gallick"}),
"sources": [
 ("Vietnamese Wikipedia, Nhà thờ chính tòa Đà Nẵng (156 Trần Phú; Father Louis Vallet sketched the design; built Feb 1923–Sep 1924, consecrated 14 Sep 1924; Gothic, pointed windows; rooster of light hollow alloy on the lightning rod, a weathervane; not the Gallic rooster but the cock of St Peter's denial, a symbol of repentance; statues of Peter and Paul in front; Lourdes grotto at the rear right, inaugurated 11 Feb 1940; the three Võ brothers of Kim Bồng took the contract for 20,000 đồng; up to 300 workers and more than 5,000 bamboo poles for scaffolding)", "https://vi.wikipedia.org/wiki/Nh%C3%A0_th%E1%BB%9D_ch%C3%ADnh_t%C3%B2a_%C4%90%C3%A0_N%E1%BA%B5ng"),
 (f"{OSM}: Nhà thờ Chính tòa Đà Nẵng (16.06668, 108.22306)", "https://www.openstreetmap.org/search?query=Nh%C3%A0%20th%E1%BB%9D%20Ch%C3%ADnh%20t%C3%B2a%20%C4%90%C3%A0%20N%E1%BA%B5ng"),
],
"notes": "The cathedral's famous pink colour is NOT mentioned in any source read, so the script does not mention it. The Võ brothers' account comes from 'church records and the Võ family genealogy of Kim Bồng', as cited by Wikipedia. Wikipedia's 'about 70 m' figure for the vaulted roof is ambiguous and is not used. 'Kim Bồng, a woodworking village' is general knowledge of the village, not from this source; Wikipedia says 'Kim Bồng craftsmen'.",
},
{
"slug": "danang_20_dien_hai_citadel",
"title": "Thành Điện Hải (Dien Hai Citadel)",
"subtitle": "Visit · Thạch Thang, by the Da Nang Museum",
"address": "Thành Điện Hải, Trần Phú, Hải Châu, Đà Nẵng",
"coord": "16.076325, 108.221760",
"body": """\
The first version of this fortress was made of earth, and the sea simply ate it.

You're at Thành Điện Hải, the Điện Hải Citadel, in the Thạch Thang quarter, just back from the river. Look for the brick walls and the moat in front of them, and notice how the walls bend: each side curves slightly inwards, so that the four corners push outwards.

That shape tells you a great deal. In 1813 the emperor Gia Long built an earth battery on the shore here, to guard the mouth of the Hàn. The sea kept eroding it. So in 1823 his son, Minh Mạng, moved it two hundred metres inland, to higher ground, and five thousand people were set to work. In 1847 it was rebuilt again, after French warships sank Vietnamese vessels in the harbour. This time it followed the system of Vauban, the great French military engineer: a square, with those four projecting corners, double walls more than five metres high, and a moat over three metres deep. Inside stood thirty cannon emplacements.

Here's the irony. The Vietnamese built this, in the French style, to keep the French out. And on the first of September 1858, a French and Spanish fleet came and bombarded it. The French took the citadel, and lost it, and took it again the next April. But after eighteen months and twenty-two days, they still hadn't taken Da Nang, and they withdrew.

They came back for good later in the century. From 1888 to 1954 this was a French military hospital. They cleared out everything inside, and kept only the walls and the moat.

[beat]

In 2017 the citadel became a special national monument, and a further stage of its restoration has only just been completed. Take a walk round the line of the walls. The Da Nang Museum is just next door, on Trần Phú, if you'd like to see the rest of the story.
""",
"respell": R(**{"Thành Điện Hải": "tahn dee en hi", "Thạch Thang": "tak tahng", "Vauban": "voh bahn",
                "Minh Mạng": "min mahng"}),
"sources": [
 ("Da Nang Museum, Thành Điện Hải: thông tin giới thiệu (1813 Gia Long's earth battery near the shore, eroded; 1823 Minh Mạng rebuilt it about 200 m south at Thạch Thang with 5,000 workers; 1834 renamed a citadel; 1847 rebuilt Vauban-style after two French warships sank Vietnamese vessels: square with four projecting corners, walls curving inwards, perimeter 556 m, walls over 5 m, moats over 3 m, 30 cannon emplacements; bombarded from 1 Sep 1858 by the French-Spanish force, taken and abandoned, retaken 20 Apr 1859; French withdrew after 18 months 22 days; 1888–1954 French military hospital, interior destroyed, walls and moats kept; special national relic 2017)", "https://baotangdanang.vn/thanh-dien-hai/thong-tin-gioi-thieu"),
 ("Da Nang Museum, homepage (museum site 1 at 31 Trần Phú; citadel restoration phase 2 inaugurated 6 December 2026)", "https://baotangdanang.vn"),
 (f"{OSM}: Thành Điện Hải, ruins (16.07633, 108.22176); Bảo tàng Đà Nẵng (16.07501, 108.22393)", "https://www.openstreetmap.org/search?query=Th%C3%A0nh%20%C4%90i%E1%BB%87n%20H%E1%BA%A3i"),
],
"notes": "This replaces the guide's 'Da Nang Museum' entry: the museum's own site makes clear that the museum (31 Trần Phú) and the citadel are separate sites, and the citadel is the stronger stop. The pin is moved from the museum's OSM point to the citadel's (about 230 m apart). Minh Mạng is Gia Long's son (general knowledge, not from the source). 'Walls more than five metres high' combines the source's double walls and 'over 5 m'. 'Only just been completed' refers to the 6 Dec 2026 inauguration; re-word if this is recorded much later.",
},
{
"slug": "danang_21_marble_mountains",
"title": "Ngũ Hành Sơn (Marble Mountains)",
"subtitle": "Visit · the foot of Thủy Sơn",
"address": "Huyền Trân Công Chúa, Ngũ Hành Sơn, Đà Nẵng",
"coord": "16.004020, 108.262774",
"body": """\
Five hills, five elements, and only one of them you're allowed to climb.

You're at the foot of Thủy Sơn, the Mountain of Water, the largest of the Marble Mountains, at the start of the climb. Look around and you'll see the others rising out of the flat coastal land: limestone and marble outcrops, each named by the emperor Minh Mạng after an element. Kim, metal. Mộc, wood. Hỏa, fire, which has two peaks of its own. Thổ, earth. And this one, Thủy, water.

Each has its own colour of stone. On Thủy Sơn it's pink; on Mộc Sơn, white; on Hỏa Sơn, red; on Kim Sơn, a grey like ink washed thin; and on Thổ Sơn, brown.

Thủy Sơn has three summits, and the climb takes you through a whole landscape of shrines. On the upper summit is Tam Thai pagoda, first built in 1630. Near it, the Huyền Không cave, a great hollow in the rock with an altar inside, lit from an opening high above. On the lowest summit is another pagoda, Linh Ứng, and a viewpoint over the sea.

And here's the thing about this place. We call them the Marble Mountains as if they were a quarry, and for centuries they were one. The carvers' village at their foot lived off this stone. Today quarrying the mountains is banned, and they're protected as a national monument. What's left is the oldest version of Da Nang there is: caves, pagodas and a view.

[beat]

When you reach the top, look east to the beach and north up the coast towards the Sơn Trà peninsula. Then, coming down, find the Huyền Không cave, and stand still for a minute. Give your eyes time to adjust to the dark.
""",
"respell": R(**{"Thủy Sơn": "twee shun", "Thủy": "twee", "Kim": "kim", "Mộc": "mok", "Hỏa": "hwah",
                "Thổ": "toh", "Mộc Sơn": "mok shun", "Hỏa Sơn": "hwah shun", "Kim Sơn": "kim shun",
                "Thổ Sơn": "toh shun", "Tam Thai": "tahm tie", "Huyền Không": "hwen kong"}),
"sources": [
 ("Vietnamese Wikipedia, Ngũ Hành Sơn (Mộc, Thủy, Thổ, Kim, Hỏa Sơn, Hỏa with two peaks; Thủy Sơn the largest and highest, with three summits; Tam Thai pagoda and Huyền Không cave on Thượng Thai; Linh Ứng pagoda and Vọng Hải Đài on Hạ Thai; Tam Thai built 1630; stone colours by mountain; Minh Mạng confirmed the peaks' names in 1837; quarrying banned; national relic 1990)", "https://vi.wikipedia.org/wiki/Ng%C5%A9_H%C3%A0nh_S%C6%A1n"),
 ("English Wikipedia, Marble Mountains (five hills named after the elements; Thủy Sơn the only one open to climb; Huyền Không grotto; Tam Thai pagoda; National Special Relic, 2019)", "https://en.wikipedia.org/wiki/Marble_Mountains_(Vietnam)"),
 (f"{OSM}: Ngũ Hành Sơn (16.00402, 108.26277); Chùa Tam Thai (16.00389, 108.26279)", "https://www.openstreetmap.org/search?query=Ng%C5%A9%20H%C3%A0nh%20S%C6%A1n"),
],
"notes": "'Lit from an opening high above' describes Huyền Không's well-known skylight; the sources read name the cave but do not describe the light, so treat this as unsourced and confirm. The script avoids the summary-only 'stone breasts' legend and the second-hand Viet Cong hospital story. Heritage status: vi-Wikipedia says national relic 1990; en-Wikipedia says national special relic 2019; the script says simply 'a national monument'. 'Oldest version of Da Nang there is' is framing. Thủy Sơn's height (~106 m or ~160 m, depending on source) is deliberately not given.",
},
{
"slug": "danang_22_golden_bridge_ba_na",
"title": "Cầu Vàng (Golden Bridge), Bà Nà Hills",
"subtitle": "Visit · Sun World Bà Nà Hills, Hòa Vang",
"address": "Bà Nà Hills, Hòa Vang, Đà Nẵng",
"coord": "15.995091, 107.996412",
"body": """\
A pair of stone hands, reaching out of the mountainside, holding up a golden ribbon. Except they aren't stone at all.

You're on Cầu Vàng, the Golden Bridge, high in the Bà Nà Hills west of Da Nang. Walk out towards the middle, then turn and look back at the two giant hands that seem to carry the walkway. They're weathered, cracked, mossy, and they look as if they've been in that mountain for a thousand years.

They've been there since 2018. The bridge opened in June that year, and the hands are fibreglass over wire mesh, made to look like ancient stone. The bridge is a hundred and fifty metres long and five metres wide, and it links the cable car station to the gardens.

The designers were TA Landscape Architecture, a Vietnamese practice, with its founder, Vũ Việt Anh, as principal designer. The whole thing was built in about nine months, from July 2017 to April 2018.

Here's what I think is clever about it. On its own, a curving walkway across a slope is nothing much. The hands do all the work. They make you read it as a story, as if the mountain itself were holding the path out for you. That single idea is why photographs of it went round the world within weeks.

[beat]

Yes, it's a theme park, and yes, it gets very crowded. So if you can, take one of the first cable cars of the day and come straight here, before the crowds do. Then stand at the far end and look back along the curve. That's the view the designers drew.
""",
"respell": R(**{"TA Landscape Architecture": "tee ay landscape architecture", "Cầu Vàng": "kow vahng", "Vũ Việt Anh": "voo vee et ahn", "fibreglass": "fibre glass"}),
"sources": [
 ("English Wikipedia, Golden Bridge (Vietnam) (pedestrian bridge, 150 m long, 5 m wide, Bà Nà Hills; opened June 2018; TA Landscape Architecture, founder Vũ Việt Anh principal designer; construction July 2017–April 2018; client Sun Group; hands of fibreglass and wire mesh; connects the cable-car station with the gardens)", "https://en.wikipedia.org/wiki/Golden_Bridge_(Vietnam)"),
 (f"{OSM}: Cầu Vàng, path (15.99509, 107.99641)", "https://www.openstreetmap.org/search?query=C%E1%BA%A7u%20V%C3%A0ng"),
],
"notes": "Only one source was read (Wikipedia, via the web-fetch agent); Dezeen's article returned 404. 'Photographs went round the world within weeks' is framing, not a sourced claim; cut if needed. 'Weathered, cracked, mossy' describes the hands' deliberate finish as seen in widely published photographs, not a sourced description. The bridge's height above sea level is not in the source and is not given. Wikipedia's infobox lists 'steel painted gold' for the deck: that is the structure, not the hands.",
},
# ───────────────────────────── OBSERVE ─────────────────────────────
{
"slug": "danang_23_dragon_bridge",
"title": "Cầu Rồng (Dragon Bridge)",
"subtitle": "Observe · across the Hàn River",
"address": "Cầu Rồng, Hải Châu – Sơn Trà, Đà Nẵng",
"coord": "16.061168, 108.227896",
"body": """\
Six hundred and sixty-six metres of steel dragon, and at weekends it breathes fire.

You're on the Dragon Bridge, on the pavement, over the Hàn River. Look along it and you'll see the body: a great golden-yellow steel spine rising and falling in waves above the traffic. The head is at the eastern end, on the Sơn Trà side, facing out towards the sea. The tail is at the western end, behind you as you face the head.

It opened on the twenty-ninth of March 2013, after nearly four years of work, designed by the American engineers Ammann and Whitney with the Louis Berger Group. It's thirty-seven and a half metres wide, with a main span of two hundred metres.

Now, here's a curious thing. The Hàn River Bridge, a little way upstream, also opened on the twenty-ninth of March, thirteen years earlier. Da Nang likes to open its big bridges on the same date.

And that's rather the story of this city. Other places build a bridge and then, if they're lucky, it becomes a symbol. Da Nang set out to build a symbol that was also a bridge. A dragon was a natural choice in Vietnam, where it stands for power and good fortune. But the real decision was to make a working road crossing into the city's logo.

[beat]

If it's a Saturday or a Sunday evening, stay for the show. At about nine, the head breathes fire, and then water. Watch from the river bank near the head, rather than on the bridge itself. You'll see the whole dragon at once, and you'll stay dry.
""",
"respell": R(**{"Cầu Rồng": "kow rong", "Ammann": "ammann"}),
"sources": [
 ("English Wikipedia, Dragon Bridge (Da Nang) (666 m long, 37.5 m wide, longest span 200 m; construction began 19 July 2009; opened 29 March 2013; Ammann & Whitney with Louis Berger Group; fire and water shows each Saturday and Sunday night at 9 pm)", "https://en.wikipedia.org/wiki/Dragon_Bridge_(Da_Nang)"),
 ("English Wikipedia, Han River Bridge (opened 29 March 2000)", "https://en.wikipedia.org/wiki/Han_River_Bridge"),
 (f"{OSM}: Cầu Rồng, bridge (16.06117, 108.22790)", "https://www.openstreetmap.org/search?query=C%E1%BA%A7u%20R%E1%BB%93ng"),
],
"notes": "⚠️ The head's position (east end, facing the sea) and the dragon's colour are from general knowledge and photographs, NOT from a source read; confirm before recording. The dragon's symbolism ('power and good fortune') is general cultural framing. The shared 29 March opening date is sourced for both bridges; the reason (it is Da Nang's Liberation Day, 1975) is well known but was not read in a source, so the script does not give it. The show time is Wikipedia's and may be dated. Pin is the bridge's midpoint.",
},
{
"slug": "danang_24_han_river_bridge",
"title": "Cầu Sông Hàn (Han River Bridge)",
"subtitle": "Observe · the western ramp, Bạch Đằng",
"address": "Cầu Sông Hàn, Bạch Đằng, Hải Châu, Đà Nẵng",
"coord": "16.071985, 108.225553",
"body": """\
This bridge was paid for, in part, by the people who cross it, and it says so right here.

You're at the western end of the Hàn River Bridge, at the ramp on Bạch Đằng, the riverside road. Look for the plaque on the western ramp. It records donations of more than twenty-seven billion đồng, from Vietnamese companies and from people in Da Nang, towards the cost of building it.

It opened on the twenty-ninth of March 2000, a cable-stayed bridge with a trick. The middle section, more than a hundred and twenty metres long, sits on a single central pier, and at night it can swing round to lie along the river, opening a channel for ships. It was the first swing bridge in Vietnam, and it's still the only one. On weekend nights, traffic is stopped late in the evening and the span takes around a quarter of an hour to turn.

Now look north, downstream, towards the bay. On a clear day you can make out a much longer bridge where the river meets the sea. That's Thuận Phước, a suspension bridge opened in 2009. It's one thousand eight hundred and fifty metres long, with towers eighty metres high, and the longest suspension bridge in Vietnam.

And that's what I find quite moving about this spot. Of the three big bridges you can see from the riverbank, this was the first, and the city chipped in to build it. In the next thirteen years Da Nang added a suspension bridge to the north and a dragon to the south, but this is the one that started it.

[beat]

If you're up late at a weekend, come back to watch it turn. And if you're here by day, walk out along the pavement to the middle of the span, and look down at the joint where the bridge comes apart.
""",
"respell": R(**{"Cầu Sông Hàn": "kow shong hahn", "đồng": "dong"}),
"sources": [
 ("English Wikipedia, Han River Bridge (opened 29 March 2000; cable-stayed; swing span 122.7 m on a central pier; the only swing bridge in Vietnam; plaque on the western ramp records 27,409,353,544 VND donated by Vietnamese companies and Da Nang donors; on weekends traffic is stopped and the span rotates in about 15 minutes)", "https://en.wikipedia.org/wiki/Han_River_Bridge"),
 ("English Wikipedia, Thuan Phuoc Bridge (suspension bridge at the Hàn's mouth; 1,850 m; main span 405 m; towers 80 m; opened 19 July 2009; longest suspension bridge in Vietnam)", "https://en.wikipedia.org/wiki/Thuan_Phuoc_Bridge"),
 ("English Wikipedia, Dragon Bridge (Da Nang) (opened 2013)", "https://en.wikipedia.org/wiki/Dragon_Bridge_(Da_Nang)"),
 (f"{OSM}: Cầu Sông Hàn, west-end way (16.07199, 108.22555)", "https://www.openstreetmap.org/search?query=C%E1%BA%A7u%20S%C3%B4ng%20H%C3%A0n"),
],
"notes": "The rotation schedule is internally inconsistent on Wikipedia ('at 11 pm' and 'after midnight'), so the script says 'late in the evening' and 'around a quarter of an hour'. 'First and still the only swing bridge' rests on Wikipedia's 'only swing bridge in Vietnam'. 'The first of the three big bridges' compares only the Hàn River, Thuận Phước and Dragon bridges (2000, 2009, 2013); older crossings existed. Pin moved from the bridge's midpoint to its western end, where the plaque is.",
},
{
"slug": "danang_25_linh_ung_pagoda_bai_but",
"title": "Chùa Linh Ứng (Linh Ung Pagoda), Bãi Bụt",
"subtitle": "Observe · the Sơn Trà peninsula",
"address": "Hoàng Sa, Thọ Quang, Sơn Trà, Đà Nẵng",
"coord": "16.100156, 108.278411",
"body": """\
The statue in front of you is about as tall as a thirty-storey building, and it's hollow.

You're at Linh Ứng pagoda at Bãi Bụt, on the Sơn Trà peninsula, at the foot of the great white statue. Stand back far enough to see it whole: the figure of Quán Thế Âm, the bodhisattva of compassion, standing on a lotus.

The figures are simple, and impressive. The statue is sixty-seven metres tall, and the lotus it stands on is thirty-five metres across. Work on the pagoda began in 2004, and the statue was nearly finished by the summer of 2008.

Here's the part most people miss. It isn't solid. Inside, it's divided into seventeen floors, and on each floor is a group of twenty-one Buddha figures. So this is not only a monument, it's a building, stacked with shrines, the whole height of the figure.

Now turn round, away from the statue. From here you can look back across the bay to the whole of Da Nang: the river mouth, the city, the long sweep of the beach running south towards the Marble Mountains. And that's rather the point of the place. Quán Thế Âm is the one who hears the cries of the world. Putting her here, high on the headland, lets her keep the whole city in view.

[beat]

Take the road down slowly. Not far below the pagoda is the Đồng Đình Museum, a private garden of memory hidden in the forest, which hardly anyone stops at.
""",
"respell": R(**{"Bãi Bụt": "bye boot", "Quán Thế Âm": "kwan teh um", "bodhisattva": "boddy sat va",
                "Đồng Đình": "dong din"}),
"sources": [
 ("Báo Mới, Chùa Linh Ứng-Bãi Bụt, điểm đến tâm linh đất Đà thành (statue 67 m, lotus base 35 m across), as returned by web search", "https://baomoi.com/chua-linh-ung-bai-but-diem-den-tam-linh-dat-da-thanh-c38968222.epi"),
 ("Báo Thanh tra, Về cõi Phật giữa chốn trần gian (groundbreaking 2004; statue nearly complete on 16 August 2008 (lunar); 17 floors inside, each with 21 Buddha figures), as returned by web search", "https://thanhtra.com.vn/du-lich-E19590D86/ve-coi-phat-giua-chon-tran-gian-AF40AFAD.html"),
 ("Người Quan Sát, statue as tall as a 30-storey building, as returned by web search", "https://nguoiquansat.vn/chua-viet-so-huu-tuong-phat-cao-ngang-toa-nha-30-tang-nam-tren-la-phoi-xanh-cua-da-nang-se-la-diem-nhan-tam-linh-cua-kdl-quoc-gia-moi-211157.html"),
 ("Da Nang Fantasticity, Bảo tàng Đồng Đình (near Linh Ứng pagoda, Thọ Quang)", "https://danangfantasticity.com/en/tag/bao-tang-dong-dinh"),
 (f"{OSM}: Chùa Linh Ứng, Bãi Bụt (16.10016, 108.27841)", "https://www.openstreetmap.org/search?query=Ch%C3%B9a%20Linh%20%E1%BB%A8ng%20S%C6%A1n%20Tr%C3%A0"),
],
"notes": "⚠️ Weak sourcing: Wikipedia (en and vi) blocked or 404'd, and every fact here comes from Vietnamese press as returned by web search, not from a direct fetch. The '17 floors, 21 Buddhas each' detail is from a single source; confirm before recording. 'Quán Thế Âm hears the cries of the world' glosses the name (Avalokiteśvara, 'the one who perceives the sounds of the world') and is general Buddhist knowledge, not from a source. Whether the statue faces the sea is not stated in any source, so the script does not say which way she faces. The Dinh Dong museum is about 300 m from the pagoda.",
},
{
"slug": "danang_26_dong_dinh_museum",
"title": "Bảo tàng Đồng Đình (Dinh Dong Museum)",
"subtitle": "Observe · the Garden of Memory, Sơn Trà",
"address": "Hoàng Sa, Thọ Quang, Sơn Trà, Đà Nẵng",
"coord": "16.101212, 108.275509",
"body": """\
Forty years of collecting, by a man whose job was making documentaries about the rest of the country.

You're at Bảo tàng Đồng Đình, the Đồng Đình Museum, in the forest on the Sơn Trà peninsula, near Linh Ứng pagoda, above the Bụt stream. Its full name adds Khu vườn ký ức: the Garden of Memory. It covers nearly ten thousand square metres, a cluster of houses set into the slope among the trees.

It belongs to Đoàn Huy Giao, a poet and maker of television documentaries. He came across this plot in 1999, an old hillside farm, and he says the forest woke up his own childhood in the countryside. It became the first private museum licensed to be built in central Vietnam, inside the protected forest of Sơn Trà.

The first house you'll come to is the Memory of the Fishing Village. Look for the patched-up pieces of boats inside: the remains of two wooden boats, three woven ones, and five round thúng chai basket boats, from the Nam Thọ fishing village on this peninsula, all wrecked in a storm and saved from the scrap heap.

Further in, two old wooden nhà rường houses hold the antiques: ceramics between a hundred and two and a half thousand years old, from the Sa Huỳnh and Cham cultures, from Đại Việt and from China. One of the houses belonged to Lê Tuất, honoured as the father of pottery in Quảng Nam.

Here's what I find rather lovely about it. Sơn Trà has been fought over by developers, and the owner says that's what made him think about what he was doing here. Rather than clear the hillside, he built the museum into it.

[beat]

It's not built for crowds, and he says it isn't run for profit. So take your time. Before you leave, find the small room called Góc quê nhà, the corner of home, where he keeps the things from his own childhood: an old cargo bicycle, his parents' photographs.
""",
"respell": R(**{"Bảo tàng Đồng Đình": "bow tahng dong din", "Đồng Đình": "dong din", "Bụt": "boot",
                "Khu vườn ký ức": "koo vuon kee uk", "Đoàn Huy Giao": "dwahn hwee zow",
                "Nam Thọ": "nahm toh", "nhà rường": "nya ruong", "Sa Huỳnh": "sah hwin",
                "Đại Việt": "dai vee et", "Lê Tuất": "leh twut", "Góc quê nhà": "gok kweh nya"}),
"sources": [
 ("Báo Văn Hóa, 'Khu vườn ký ức' (Đồng Đình Museum, 'Garden of Memory'; nearly 10,000 m² on the upper Bụt stream, Hoàng Sa road; the first private museum licensed in central Vietnam; owner the poet and Meritorious Artist Đoàn Huy Giao, 40 years of collecting while making TV documentaries; began 1999 on an old upland farm; fishing-village memory house with pieces of 2 wooden boats, 3 woven boats and 5 thúng chai from Nam Thọ village wrecked in a storm; fine-art house; antiques in nhà rường; 'Góc quê nhà' with his cargo bicycle and parents' photographs; not run for profit; Sơn Trà development controversy)", "https://baovanhoa.vn/doi-song-van-hoa/khu-vuon-ky-uc-86546.html"),
 ("Da Nang Fantasticity, Bảo tàng Đồng Đình (one of three private museums licensed in the Sơn Trà protected forest; ceramics 100–2,500 years old: Đại Việt, Sa Huỳnh, Champa, Chinese; two old nhà rường, including that of Lê Tuất, 'father of Quảng Nam pottery'; near Linh Ứng pagoda, Thọ Quang)", "https://danangfantasticity.com/en/tag/bao-tang-dong-dinh"),
 (f"{OSM}: Dinh Dong Museum and Café (16.10121, 108.27551)", "https://www.openstreetmap.org/search?query=Dinh%20Dong%20Museum"),
],
"notes": "⚠️ This corrects the guide entry, which called it 'a private museum of rural Vietnamese life with a bamboo café'. No source read mentions a café or bamboo, and the guide wording was not sourced; the café appears only in the OSM name. 'Fought over by developers' paraphrases Đoàn Huy Giao's reference to the Sơn Trà construction controversy. The museum's own sites (dongdinhmuseum.com, baotangdongdinh.vn) did not resolve.",
},
{
"slug": "danang_27_hai_van_gate",
"title": "Hải Vân Quan (Hai Van Gate)",
"subtitle": "Observe · the top of the Hải Vân Pass",
"address": "Đèo Hải Vân, Hải Vân, Đà Nẵng / Chân Mây – Lăng Cô, Huế",
"coord": "16.187747, 108.131290",
"body": """\
Two gates, back to back, and each one says something different depending on which way you're travelling.

You're at the top of the Hải Vân Pass, the old road over the mountains between Da Nang and Huế, at the summit gate, Hải Vân Quan. Stand between the two arched brick gateways. One faces south, towards Da Nang. The other faces north, towards Huế, the old imperial capital.

The emperor Minh Mạng ordered the gates built in 1826. Now look up at the inscriptions. The gate facing Da Nang simply names the place: Hải Vân Quan, the Hải Vân Gate. But the gate facing Huế carries six characters that mean, roughly, the mightiest pass under heaven. That title is said to go back to the emperor Lê Thánh Tông, who stopped his army here in 1470.

The arches are built in the same style as the gates of the citadel at Huế, with a flat roof on top for watching all four directions. Inside the walls there were barracks and an armoury. And for most of the nineteenth century, this line was a border: north of the pass was the capital's province, and south of it was Quảng Nam.

Here's what tells you how times changed. In 1876, a French traveller counted fifty soldiers guarding the gate. By 1885, there were about five. By the early twentieth century, there was nobody at all. The French built their own blockhouses up here in 1926, and you can still see the remains of them.

[beat]

The gate was restored between 2021 and 2024. Before you go back down, walk up onto the walls if they're open, and look south. On a clear day, you'll see the whole bay of Da Nang laid out below you, the reason anyone fought over this hilltop in the first place.
""",
"respell": R(**{"Hải Vân Quan": "hi vun kwan", "Lê Thánh Tông": "leh tahn tong"}),
"sources": [
 ("Vietnamese Wikipedia, Hải Vân quan (a pass since the Trần dynasty; built as a fortification in 1826 by Minh Mạng; front gate (facing Đà Nẵng) inscribed 'Hải vân quan', rear gate (facing Huế) 'Thiên hạ đệ nhất hùng quan'; title said to have been given by Lê Thánh Tông in 1470; brick arches like the Huế citadel gates with a terrace on top; barracks and armoury; north of the pass Thừa Thiên, south Quảng Nam; 50 guards in 1876, about 5 in 1885, abandoned by the early 20th century; French blockhouses of 1926; national relic 2017; restored 2021–2024)", "https://vi.wikipedia.org/wiki/H%E1%BA%A3i_V%C3%A2n_quan"),
 ("English Wikipedia, Hải Vân Pass (about 21 km on National Route 1 between Đà Nẵng and Huế; summit 496 m)", "https://en.wikipedia.org/wiki/H%E1%BA%A3i_V%C3%A2n_Pass"),
 (f"{OSM}: Hải Vân Quan (16.18775, 108.13129)", "https://www.openstreetmap.org/search?query=H%E1%BA%A3i%20V%C3%A2n%20Quan"),
],
"notes": "The inscription 'Thiên hạ đệ nhất hùng quan' is translated as 'the mightiest pass under heaven' (literally 'the first great pass under heaven'); the script says 'roughly'. The French traveller was the geographer Jules-Léon Dutreuil de Rhins (named in the source, not in the script). Gate orientation: the source says 'the front gate looks towards Đà Nẵng', and the script renders that as 'facing south'. Whether visitors may walk on the walls after the 2024 restoration is not stated, hence 'if they're open'. 'The reason anyone fought over this hilltop' is framing; the source notes major battles here in both wars.",
},
{
"slug": "danang_28_my_khe_beach",
"title": "Bãi biển Mỹ Khê (My Khe Beach)",
"subtitle": "Observe · the beach at Phạm Văn Đồng",
"address": "Võ Nguyên Giáp, Sơn Trà, Đà Nẵng",
"coord": "16.075625, 246878",
"body": "",
"respell": {},
"sources": [],
"notes": "",
},
{
"slug": "danang_29_nguyen_hien_dinh_tuong_theatre",
"title": "Nhà hát Tuồng Nguyễn Hiển Dĩnh (Nguyen Hien Dinh Tuồng Theatre)",
"subtitle": "Observe · 155 Phan Châu Trinh, Hải Châu",
"address": "155 Phan Châu Trinh, Hải Châu, Đà Nẵng",
"coord": "16.067485, 108.220248",
"body": """\
In this theatre, the make-up tells you who the villain is before he's opened his mouth.

You're outside number one hundred and fifty-five Phan Châu Trinh, in the city centre. This is the Nguyễn Hiển Dĩnh Tuồng Theatre, the home of professional tuồng in Da Nang.

Tuồng, which is also called hát bội, is Vietnam's classical theatre: stylised, sung, and usually about loyalty, righteousness and love of country. It came to this region with the settlers moving south as early as the seventeenth century, and played in village courtyards and private houses long before it had stages of its own.

The theatre takes its name from Nguyễn Hiển Dĩnh, who lived from 1853 to 1926. He gathered performers, set up theatres, made the costumes and props, and wrote many of the classic tuồng plays that are still performed across the country today. So he's rather the Shakespeare and the impresario of Da Nang tuồng, rolled into one.

Now, about that make-up. Tuồng is not realistic theatre. Every character is a type: the young hero, the loyal minister, the general, the traitor, the demon. The colours and lines painted on a face tell you at once which one you're watching, loyal or treacherous, good or evil. And the music is loud. Battle drums, ceremonial drums, a two-stringed fiddle, cymbals and gongs.

[beat]

If you can, come for a performance. Short programmes for visitors mix tuồng extracts with folk dance and Cham music. And even if there's nothing on, ask to see the exhibition inside, of tuồng masks, costumes, headdresses and armour. They're the best way to learn to read a painted face.
""",
"respell": R(**{"Nguyễn Hiển Dĩnh": "nwin hee en zin", "Tuồng": "twong", "tuồng": "twong",
                "hát bội": "hat boy", "Phan Châu Trinh": "fan chow trin", "impresario": "impre sario"}),
"sources": [
 ("Da Nang Fantasticity, Tuồng in Da Nang (tuồng, also hát bội; in Da Nang from the 17th century with settlers moving south; performed in communal courtyards and homes; Nguyễn Hiển Dĩnh (1853–1926) gathered artists, set up theatres, made costumes and props, wrote classic scripts still staged; themes of loyalty, righteousness, patriotism; archetypal roles; makeup shows loyal or deceitful, good or evil; battle drums, ceremonial drums, đàn nhị, kèn bóp, cymbals, clappers, gongs; the theatre at 155 Phan Chau Trinh is 'the cradle of professional Tuồng in Da Nang', with an exhibition of masks, costumes, headpieces and armour)", "https://danangfantasticity.com/en/art/tuong-in-da-nang"),
 ("Da Nang Fantasticity, Nguyen Hien Dinh's Tuong Theatre: the breath from a new life (13 Nov 2015: 155 Phan Chu Trinh; programmes mixing folk dance, Cham music and tuồng extracts)", "https://danangfantasticity.com/en/discovery/nguyen-hien-dinh-s-tuong-theatre-the-breath-from-a-new-life"),
 (f"{OSM}: Đường Phan Châu Trinh, street point only (16.06749, 108.22025)", "https://www.openstreetmap.org/search?query=Phan%20Ch%C3%A2u%20Trinh%20%C4%90%C3%A0%20N%E1%BA%B5ng"),
],
"notes": "⚠️ COORDINATE IS APPROXIMATE: the midpoint of Phan Châu Trinh street, NOT the theatre. Neither OSM nor any source read gives a point for number 155, and Phan Châu Trinh runs about 1.5 km. Do NOT geofence on this pin; take the theatre's point from Google Maps first. The performance schedule (Wed/Sat 19:30 in 2015) is not given in the script, because it is eleven years old. 'The Shakespeare and the impresario' is the script's comparison, not the source's. 'Short programmes for visitors' rests on the 2015 article; check that they still run.",
},
]

# Mỹ Khê is authored separately below so its body can be checked on its own.
MY_KHE = {
"slug": "danang_28_my_khe_beach",
"title": "Bãi biển Mỹ Khê (My Khe Beach)",
"subtitle": "Observe · the city beach, Sơn Trà",
"address": "Võ Nguyên Giáp, Sơn Trà, Đà Nẵng",
"coord": "16.075625, 108.246878",
"body": """\
Ten kilometres of sand, and it starts at the end of a city street.

You're on Mỹ Khê beach, on the Sơn Trà side of Da Nang, across the beach road from the hotels. Stand at the water's edge and look both ways. To your left, to the north, the long green ridge of the Sơn Trà peninsula. To your right, the sand runs south, more or less unbroken, all the way to the Marble Mountains, about ten kilometres away.

Forbes magazine once named Mỹ Khê among the six most attractive beaches on the planet. It listed the reasons: it's easy to get to, long and flat, with good weather, and sun and waves well suited to sport. That's not a romantic list. It's practical, and that's rather the point.

Before 1975, part of this beach was run by the American military, which built facilities here for soldiers stationed in Vietnam to rest and relax. The beach has been a place to get away from something for a long time.

And here's the thing I'd like you to notice. Most of the world's famous beaches are somewhere you travel to. This one is simply where the city ends. The people swimming here may well have come straight from work, or be on their way to it. It's a city's back garden that happens to be the sea.

[beat]

If you can, come back at dawn. The light comes up over the water, straight in front of you, and that's the best time to see who this beach really belongs to.
""",
"respell": R(**{"Forbes": "forbs"}),
"sources": [
 ("VietnamNet, My Khe one of the most attractive beaches on the planet (My Khe a 10 km beach from the Sơn Trà peninsula to the Marble Mountains; Forbes' six most attractive beaches; criteria: convenient transport, long flat beach, favourable weather, sun and waves suited to sport)", "https://vietnamnet.vn/en/my-khe-one-of-the-most-attractive-beaches-on-planet-564045.html"),
 ("Vietnamese Wikipedia, Bãi biển Mỹ Khê (a central city beach; before 1975 part was managed by the US military, with leisure facilities for American soldiers)", "https://vi.wikipedia.org/wiki/B%C3%A3i_bi%E1%BB%83n_M%E1%BB%B9_Kh%C3%AA"),
 (f"{OSM}: Bãi biển Mỹ Khê, beach (16.07563, 108.24688)", "https://www.openstreetmap.org/search?query=B%C3%A3i%20bi%E1%BB%83n%20M%E1%BB%B9%20Kh%C3%AA"),
],
"notes": "The 'China Beach' name for the American R&R beach was NOT confirmed by any source read, so it is not used. The year of the Forbes listing (2005) appears in only one page, so the script says 'once'. 'The people swimming here may have come straight from work' and 'the best time to see who this beach belongs to' are framing, not sourced observations of morning routines. The vi-Wikipedia stub says '900 m' for the beach length, which conflicts with the 10 km of the whole strand; the script uses the 10 km strand. The beach faces east, so dawn is over the water.",
}
TOURS = [MY_KHE if t["slug"] == MY_KHE["slug"] else t for t in TOURS]

# ───────────────────── 30 · added on request, after the original 29 ─────────────────────
MY_SON = {
"slug": "danang_30_my_son_sanctuary",
"title": "Di sản Văn hoá thế giới Mỹ Sơn (My Son Sanctuary)",
"subtitle": "Visit · the central temple groups B, C and D, Thu Bồn",
"address": "Thôn Mỹ Sơn, xã Thu Bồn, Đà Nẵng (about 70 km south-west of the city centre)",
"coord": "15.763050, 108.124022",
"body": """\
In 1969, the finest tower in this valley was destroyed in the war. The experts call it A1. It stood twenty-four metres tall, and it had been there for about a thousand years.

You're in the middle of Mỹ Sơn, among groups B, C and D, the largest cluster of towers still standing. Red brick all round you, and green hills closing in on every side. Find the low base in group B, with the doorway at its front. That's B1, the main sanctuary.

From the fourth century to the thirteenth, this valley was the religious heart of the Champa kingdom. The first temple was wooden, raised by King Bhadravarman to a god who carried his own name joined to Shiva's: Bhadreśvara. King and god, worshipped as one. It burned, and the building never really stopped after that. The inscribed stone doorjamb at B1's entrance is in Old Cham, and dates from about 1234, from one of the last kings known to have built here.

Now get close to a wall. Much of the decoration was cut straight into the brick itself. Each tower stands for Mount Meru, the home of the Hindu gods, and most of their doors face east, to the rising sun.

The names come from a French scholar, Henri Parmentier, who counted sixty-eight buildings here early in the twentieth century and sorted them into groups lettered A to N. Which is why a thousand-year-old temple has a name like a parking space.

And here's the thing. What you're looking at isn't only Cham. It's also a hundred years of argument about how to save it. The French repaired several of these towers around the Second World War. From the 1980s a Polish architect, Kazimierz Kwiatkowski, Kazik to everyone here, led the work; a former local official said there'd be no heritage here without him. Since 2017 a team from India has rebuilt groups A, H and K with lime, brick powder and tree resin, and a Vietnamese archaeologist called parts of it careless. Every patch of newer brick is somebody's answer to a hard question: how much do you rebuild of a thing nobody will see whole again?

[beat]

Walk a couple of minutes south-east to group A. Where A1 stood, there's a raised base and the line of its walls, and that's all. Inside A10, right beside it, the Indian team found a Shiva linga. And on the way, look out for the deep round hollows near some of the towers. They're bomb craters, and they're part of the story too.
""",
"respell": R(**{"Mỹ Sơn": "mee shun", "Thu Bồn": "too bon", "Champa": "chumpa", "Bhadravarman": "bahdra varman",
                "Bhadreśvara": "bahdray shvahra", "Meru": "meh roo", "Parmentier": "par mon tee ay",
                "Kazimierz Kwiatkowski": "kah zhee myesh kfyat koff skee", "Kazik": "kah zheek", "linga": "ling gah",
                "A1": "ay one", "B1": "bee one", "B5": "bee five", "C2": "see two", "D1": "dee one",
                "D2": "dee two", "A10": "ay ten", "Henri": "on ree", "A to N": "ay to en", "A, H and K": "ay, aitch and kay", "group A": "group ay", "groups B, C and D": "groups bee, see and dee", "group B": "group bee"}),
"sources": [
 ("UNESCO World Heritage Centre, My Son Sanctuary (4th–13th c.; religious and political capital of Champa for most of its existence; closed basin ringed by mountains; source of the Thu Bồn, which flows past the old Cham heartland to the sea near Hội An; fired brick with stone pillars and sandstone bas-reliefs; towers symbolise Mount Meru; 71 standing monuments in eight groups; Parmentier; conservation under French and Polish expert guidance; war damage)", "https://whc.unesco.org/en/list/949/"),
 ("Mỹ Sơn Management Board, official site (Thôn Mỹ Sơn, xã Thu Bồn, Đà Nẵng; over 70 tower temples; Kazik's description of the site; the Mỹ Sơn museum by the Khe Thẻ stream)", "https://mysonsanctuary.com.vn/"),
 ("Vietnamese Wikipedia, Thánh địa Mỹ Sơn (68 km from Da Nang centre; Bhadravarman's wooden Bhadreśvara temple, burned; rebuilt by Sambhuvarman; last recorded builder 1234; Parmentier counted 68 structures, groups A to N; decoration cut directly into the brick; doors face east; French restoration of A1 1937–38 and of B5, B4, C2, C3, D1, D2 in 1939–43; A1, 24 m, destroyed in 1969; a bomb crater beside the stone temple)", "https://vi.wikipedia.org/wiki/Th%C3%A1nh_%C4%91%E1%BB%8Ba_M%E1%BB%B9_S%C6%A1n"),
 ("Inscriptions of Campā (NYU ISAW), C. 86 (sandstone doorjamb of B1, Old Cham, dated Śaka 1156 ≈ 1234/5 CE, naming Jaya Parameśvaravarman; C. 86.2 is now at the B1 temple's entrance, C. 86.1 in the D yard)", "https://isaw.nyu.edu/publications/inscriptions/campa/inscriptions/C0086.html"),
 ("Embassy of India, Hanoi, press release on completion of the A, H and K temples (ASI team on site 2017–2022; Shiva linga discovered inside A10)", "https://www.indembassyhanoi.gov.in/section/press-releases/press-release-on-completion-of-conservation-and-restoration-of-a-h-and-k-temples-at-my-son-sanctuary/"),
 ("VnExpress International, Vietnamese, Indian experts at odds over restoration of UNESCO relic (Dr Nguyễn Tiến Đông calls the work 'careless' and 'unprofessional'; ASI uses lime, brick powder and oil from Dipterocarpus alatus — the script says 'tree resin')", "https://e.vnexpress.net/news/news/vietnamese-indian-experts-at-odds-over-restoration-of-unesco-relic-3745493.html"),
 ("Báo Quảng Nam (via Báo Đà Nẵng), Kazik and the stories of heritage restoration (Kazimierz Kwiatkowski, 1944–1997; at Mỹ Sơn from the 1980s; former Duy Xuyên chairman: 'There would not be any heritages here without Kazik')", "https://en.baodanang.vn/print/3099534.html"),
 ("VietnamNet, Vietnam and India join forces to restore My Son Sanctuary's E-F towers (2025–2029 project; parts of the E-F group's western section expected to open in 2026)", "https://vietnamnet.vn/en/vietnam-and-india-join-forces-to-restore-my-son-sanctuary-s-e-f-towers-2524811.html"),
 ("OpenStreetMap, node 'Group B' (15.763050, 108.124022), with named nodes for every group A–K, the individual towers and mapped bomb craters", "https://www.openstreetmap.org/#map=19/15.76305/108.12402"),
],
"notes": "Pin = OSM's 'Group B' node, in the B/C/D cluster; group A is about 130 m south-east and E/F about 180 m north-east, so a 60–80 m geofence keeps it on the central cluster. The B1 stone-base detail is deliberately vague ('the low base'): that B1 is the site's one sandstone temple comes only from vi-Wikipedia (which does not name it) and a news feature seen in search, not read. 'About a thousand years' for A1 is inferred: A1 gives its name to the tenth-century Mỹ Sơn A1 style (vi-Wikipedia), and it was destroyed in 1969. Parmentier's 68 (vi-Wikipedia) and UNESCO's 71 standing monuments are different counts from different dates; the script uses only Parmentier's. 'Most doors face east' follows vi-Wikipedia; A1 itself had doors east and west. The Vietnamese criticism dates from the excavation stage (c. 2018); the ASI's reply is in the same article and the work was completed in 2022. The Indian team's E–F project (2025–2029) is deliberately not described as open, because that is perishable. The 1,470 kg of gold and silver attributed to Indravarman IV appears only in an unsourced vi-Wikipedia line and is not used. The site was in Quảng Nam province; since the 2025 merger its address is Thu Bồn commune, Đà Nẵng, as the management board's own site states.",
}
TOURS.append(MY_SON)
