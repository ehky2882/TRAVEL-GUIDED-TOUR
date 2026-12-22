"""Serra da Estrela, Portugal: nineteen single-stop scripts from the local-architect guide
(Stay · Dine · Drink · Shop · Visit · Observe). Clean text is authored here; `python3 build.py`
writes the .md / .txt files into drafts/serra-da-estrela/ and derives the TTS-safe versions."""
import os

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Respellings shared by several tours. Lowercase, no hyphens, no caps (TTS-safe rules).
COMMON = {
    "Serra da Estrela": "serra da shtrayla", "Estrela": "shtrayla",
    "Covilhã": "coo veel yan", "Manteigas": "man tay gush", "Seia": "say ah", "Gouveia": "go vay ah",
    "burel": "boo rel", "Burel": "boo rel", "Zêzere": "zeh zeh reh", "Bordaleira": "bor da lay ra",
    "Penhas da Saúde": "pen yash da sa oo deh", "Penhas Douradas": "pen yash doe rah dash",
    "pousada": "poh zah da", "pousadas": "poh zah dash", "Pousada": "poh zah da",
}

TOURS = [
# ───────────────────────────────── STAY ─────────────────────────────────
{
"slug": "serra_01_pousada_serra_da_estrela",
"title": "Pousada Serra da Estrela",
"tts_title": "Poh zah da serra da shtrayla",
"subtitle": "The railway workers' sanatorium, Penhas da Saúde",
"address": "Estrada Regional 339, Penhas da Saúde, 6200-073 Covilhã",
"coord": "40.291568, -7.533975",
"body": """\
People used to come up this mountain to breathe. Not for the view, though there's plenty of that. For the air.

Stand on the approach road below the hotel, far enough back to take in the whole front. A long, orange-coloured building, stretched across the hillside among the granite boulders, with row after row of windows all facing the same way. This is the Pousada Serra da Estrela, at Penhas da Saúde, a little over twelve hundred metres up.

It began as a sanatorium for tuberculosis, built for Portugal's railway workers to drawings by the architect Cottinelli Telmo. Work started in 1928. In those days the treatment was altitude, sunshine and rest, so the building is, in effect, a machine for lying in the sun. That front runs for more than a hundred and sixty metres, and the plan behind it is shaped like a comb, so that every single room looks out over the mountains. Have a look along the third floor: the old curative balconies are still there, where patients were brought out to lie in the open air.

In 2014 it reopened as a hotel, converted by Eduardo Souto de Moura, one of Portugal's two winners of the Pritzker Prize. He went back to old photographs to understand what the building had been, and on the whole he restored rather than reinvented. Inside it's white, grey and blue. The bathrooms, quite deliberately, still have something of the hospital ward about them. The two big halls on the main floor became the bar and the restaurant, with period furniture, and the kitchen sticks to the mountain: roast kid, juniper rice, and pastel de molho, Covilhã's pastry served in its sauce.

And here's the thing. Nothing about the architecture needed changing, because the building was always about the sun, the air and the view. Only the reason changed. Nobody prescribes it any more.

[beat]

Before you go, look at where the building meets the hill. The boulders come right up to it; it was set among the rocks rather than cleared out of them. Then carry on up the road towards the Torre, and notice how few buildings up here face the sun quite this deliberately.
""",
"respell": {**COMMON, "Cottinelli Telmo": "kotty nelly tell moo", "Souto de Moura": "soto deh moora",
            "Pritzker": "pritz ker", "pastel de molho": "pash tel deh mol yoo", "Torre": "torreh"},
"sources": [
 ("Pestana Stories, Pousada Serra da Estrela (built 1928–1936 to treat tuberculosis; 'monumental, orange-hued façade set among the rocks', over 160 m; restoration from 2011, opened 2014; white, grey, blue; bathrooms 'reminiscent of a hospital ward'; curative balconies kept; roast kid, juniper rice, pastel de molho)", "https://stories.pestana.com/en/pousada-serra-da-estrela"),
 ("Arquitectura Viva, Reconversion of the Sanatório dos Ferroviários (Souto de Moura; original by Cottinelli Telmo; comb-shaped layout, every room has mountain views; halls became bar and restaurant with period furniture)", "https://arquitecturaviva.com/works/reconversion-del-sanatorio-dos-ferroviarios-4"),
 ("Pousadas de Portugal, official page (Souto Moura restored the main structure of the old sanatorium; open)", "https://www.pousadas.pt/en/hotel/pousada-serra-estrela"),
 ("Nominatim/OSM: Pousada Serra da Estrela, Estrada Regional 339 (40.291568, -7.533975)", "https://www.openstreetmap.org/search?query=Pousada%20Serra%20da%20Estrela"),
],
"notes": "Construction date conflicts: Pestana gives 1928–1936, Arquitectura Viva says 'built in 1944'. The script says only that work STARTED in 1928, which fits both. Altitude also conflicts (Pestana 'just over 1,200 m', Arquitectura Viva 1,300 m); the script uses Pestana's. 'Railway workers' is from Arquitectura Viva's name for it, Sanatório dos Ferroviários. Souto de Moura's Pritzker (2011) and Siza's (1992) are the two Portuguese laureates: general knowledge, not from the pages read. 'Pastel de molho' is described plainly as a pastry served in sauce; it is a Covilhã dish. The closing line about the rocks rests on Pestana's 'set among the rocks'.",
},
{
"slug": "serra_02_casa_de_sao_lourenco",
"title": "Casa de São Lourenço",
"tts_title": "Casa deh sow loo ren so",
"subtitle": "The old Pousada de São Lourenço, above Manteigas",
"address": "EN 232, Manteigas (Santa Maria), 6260 Manteigas",
"coord": "40.418574, -7.539910",
"body": """\
In the 1940s, Portugal began building a chain of state inns for travellers, the pousadas. This was one of the very first.

Stand by the entrance and turn round, so the hotel is behind you and the valley falls away below. That's the Zêzere valley, the deepest cut in the whole mountain, and you're perched right on its lip, high above the town of Manteigas. The original inn was drawn in 1940 by the Porto architect Rogério de Azevedo, and you can see why he put it here. There's nothing between you and the far side.

Inside, the first interiors were by Maria Keil, better known for the tile panels she designed for the Lisbon underground. Here she did the furniture, the details, even the little graphic symbols. In 2018 the building reopened as Casa de São Lourenço, under the Burel Mountain Hotels group, reworked by the architects Site Specific, with new interiors by the studio P06 and pieces from the Burel wool mill down in the valley.

Have a look at the restaurant if you can. It's called Fatiga, and it cooks the old recipes of the Beira region. The ceiling is covered in golden stars made of burel, the felted local wool. Which is rather a good joke, once you remember that Estrela, the name of this mountain, means star.

What's worth knowing, standing here, is that the idea hasn't changed in eighty-odd years. Put the traveller right on the edge, keep the building modest, and let the valley do the talking.

[beat]

If you've got a few minutes, look down into the valley and find the town, then just beyond it the long sheds of the Burel Factory. That's where the wool on the restaurant ceiling was woven, on looms from the nineteenth century, and they're still running. You can book a visit.
""",
"respell": {**COMMON, "São Lourenço": "sow loo ren so", "Rogério de Azevedo": "roh zheh ree oh deh azeh vay doo",
            "Maria Keil": "ma ree ah kyle", "P06": "pee zero six", "Fatiga": "fa tee ga", "Beira": "bay ra", "Porto": "por too"},
"sources": [
 ("Casa de São Lourenço, official site, O Hotel (former Pousada de São Lourenço, one of the first pousadas; 1940, Rogério Azevedo; Maria Keil's 1940s furniture, details and graphic symbology; reopened 2018 by Site Specific Arquitetura; interiors by P06 with Burel Factory pieces)", "https://casadesaolourenco.pt/o-hotel"),
 ("Casa de São Lourenço, Restaurante (Fatiga, 'Mountain Flavored Table'; ancestral recipes of the Beira; ceiling of golden stars in burel)", "https://casadesaolourenco.pt/restaurante"),
 ("Casa de São Lourenço, Burel Mountain Hotels ('Um hotel panorâmico, debruçado sobre o Vale Glaciar do Zêzere')", "https://casadesaolourenco.pt/burel-mountain-hotels"),
 ("Estrela UNESCO Global Geopark via DGEG, Zêzere Glacial Valley geosite (U-shaped valley along 10 km to Manteigas)", "https://roteirodasminas.dgeg.gov.pt/en/lista-de-pontos/zezere-glacial-valley-geosite-en-1/"),
 ("Burel Factory, visit page (19th-century looms still in use; visits by booking)", "https://burelfactory.com/en/pages/visit-burel-factory"),
 ("Nominatim/OSM: Casa de São Lourenço, EN 232 (40.418574, -7.539910)", "https://www.openstreetmap.org/search?query=Casa%20de%20S%C3%A3o%20Louren%C3%A7o"),
],
"notes": "The official site says 'concedido em 1940 por Rogério Azevedo'; 'concedido' is almost certainly a typo for 'concebido' (conceived), and the script reads it as designed in 1940. The same page also says '70 anos depois' while giving 2018 for the reopening; the script uses 2018 only. 'The deepest cut in the whole mountain' is an editorial gloss on the glacial valley; soften on site if it jars. Maria Keil's Lisbon Metro tile panels are general knowledge, not from the pages read. Pousadas as a chain of state inns starting in the 1940s: general knowledge; the hotel site supports 'one of the first'.",
},
{
"slug": "serra_03_casa_das_penhas_douradas",
"title": "Casa das Penhas Douradas",
"tts_title": "Casa dash pen yash doe rah dash",
"subtitle": "The 1881 expedition and the sanatorium resort, above Manteigas",
"address": "EN 232-1, Penhas Douradas, 6260 Manteigas",
"coord": "40.408202, -7.567359",
"body": """\
In August 1881, a party of about a hundred men came up this mountain, carrying thermometers.

Penhas Douradas, around fifteen hundred metres up, on the high ground above Manteigas. In front of you is Casa das Penhas Douradas: low buildings sitting into the rock, and one of them, if you look closely, wrapped in cork.

That expedition was organised by the Geographical Society of Lisbon, and among the men on it was a physician called Sousa Martins. One of the aims was to set up a weather station, among the first in Europe. What Sousa Martins took back to Lisbon was an argument: that the climate up here could treat tuberculosis. And so a little resort grew up on these slopes, its houses turned south and east, towards the sun, as sanatoria.

The hotel was born from the ruin of one of them, and it's also the heir of an older guesthouse up here, the Hotel Pensão Estrela. It opened in 2006, the first of the Burel group's mountain hotels. Have a look at that cork first. It's on the outside of the building to insulate it, and it's about as Portuguese a material as you can find. Inside, the walls and ceilings of the rooms are lined in birch, with colour coming from burel, the felted wool woven down in Manteigas. The restaurant, Nubbin, cooks with regional ingredients.

Here's what I like about this place. The whole resort was a scientific argument made in stone: the air up here is good for you. The hotel makes exactly the same argument, only in cork, birch and wool.

[beat]

If you're heading on towards Guarda, look out for the great sanatorium there that carries Sousa Martins's name. It's empty now, but it's the clearest picture you'll get of what that August expedition set in motion.
""",
"respell": {**COMMON, "Sousa Martins": "soza mar teensh", "Sousa Martins's": "soza mar teensh's",
            "Pensão": "pen sown", "Guarda": "gwar da", "Nubbin": "nubbin"},
"sources": [
 ("Casa das Penhas Douradas, official site (born from the ruin of an old sanatorium; heir of the Hotel Pensão Estrela; 1,500 m; cork cladding on one building; birch interiors; touches of burel)", "https://casadaspenhasdouradas.pt/"),
 ("Casa das Penhas Douradas, Scientific expedition of 1881 (Geographical Society of Lisbon; left Lisbon 1 August 1881; about 100 men overall; Sousa Martins; aim of a meteorological station 'one of the first in Europe'; the resort's sanatoria oriented south and east)", "https://casadaspenhasdouradas.pt/en/scientific-expedition-of-1881"),
 ("Casa das Penhas Douradas, Quartos (birch-lined walls and ceilings)", "https://casadaspenhasdouradas.pt/quartos"),
 ("Casa das Penhas Douradas, Restaurante (NUBBIN, author cuisine with regional ingredients)", "https://casadaspenhasdouradas.pt/restaurante"),
 ("Burel Mountain Hotels ('Tudo começou em 2006 com o nosso primeiro hotel')", "https://casadesaolourenco.pt/burel-mountain-hotels"),
 ("Universidade de Coimbra thesis on the Penhas da Saúde and Guarda sanatoria (the Sousa Martins sanatorium in Guarda is abandoned)", "https://ap1.sib.uc.pt/bitstream/10316.2/38201/1/sanatorio_das_penhas_da_saude.pdf"),
 ("Nominatim/OSM: Casa das Penhas Douradas, EN 232-1 (40.408202, -7.567359)", "https://www.openstreetmap.org/search?query=Casa%20das%20Penhas%20Douradas"),
],
"notes": "The expedition page is the hotel's own account. It gives 42 members at departure and about 100 overall; the script uses 'about a hundred'. It contradicts itself on duration (15 vs 19 days), so the script gives none. The page says the climate case for TB came 'as a result of the 1881 expedition'; it does not date the sanatoria. 'Opened in 2006' rests on the group's 'it all began in 2006 with our first hotel', which on the São Lourenço site refers to this hotel; the architect of the conversion is not named anywhere, so the script names none. The Guarda sanatorium's abandoned state comes from a university thesis found by search; 'carries Sousa Martins's name' is its common name (Sanatório Sousa Martins). Cork as a Portuguese material is an editorial line.",
},
# ───────────────────────────────── DINE ─────────────────────────────────
{
"slug": "serra_04_queijaria_manteigas",
"title": "Queijaria Manteigas",
"tts_title": "Kay zha ree ah man tay gush",
"subtitle": "Wine, petiscos and cheese, Rua 1.º de Maio",
"address": "Rua 1.º de Maio, 49, 6260-101 Manteigas",
"coord": "40.401388, -7.537118",
"body": """\
The name means the cheese shop. It's rather more than that.

Rua Primeiro de Maio, in the middle of Manteigas, number forty-nine. You're looking at a wine bar and a place for petiscos, the Portuguese small plates, where you can also buy the cheeses of the Serra da Estrela to take away.

Start with the cheese, because the whole region does. Proper Serra da Estrela cheese is made only from the milk of one breed of sheep, the Bordaleira. It's curdled not with animal rennet but with the flower of a wild thistle, and it's left to cure for at least thirty days. In the good ones the middle goes soft enough to spoon. It's no coincidence that the town you're standing in is called Manteigas, which means, more or less, butters.

On the menu here, the cheese turns up in everything: in rissóis, little fried pastries filled with it, and on wooden boards next to cured meats and ham, with a glass of something from the wine list. Regulars will tell you to ask for table twelve when you book. It has the view straight across the valley.

What's worth knowing is that up here, cheese isn't a course at the end of a meal. It's a summary of the landscape. Sheep on the high pasture in summer, a thistle off the hillside, and cold winters to cure it in.

[beat]

If you've time after lunch, walk south out of the centre to the Burel Factory, about fifteen minutes on foot. Same sheep, different product: that's where the wool goes.
""",
"respell": {**COMMON, "Queijaria": "kay zha ree ah", "petiscos": "peh teesh koosh", "rissóis": "ree soysh",
            "Primeiro de Maio": "pree may roo deh my oh"},
"sources": [
 ("Câmara Municipal de Manteigas, business directory: Queijaria Manteigas ('bar de vinhos e petiscos onde também poderá comprar diversos queijos da Serra da Estrela'; Rua 1.º de Maio 49)", "https://cm-manteigas.pt/bolsa-de-empresas/queijaria-manteigas/"),
 ("Tripadvisor, Queijaria Manteigas (menu: rissóis with Serra cheese; boards of cheese, cured meats and ham; reviewers' tip to ask for table 12 for the view; read via search summary)", "https://www.tripadvisor.co.uk/Restaurant_Review-g666185-d18977777-Reviews-Queijaria_Manteigas-Manteigas_Guarda_District_Central_Portugal.html"),
 ("Câmara Municipal de Celorico da Beira, O Queijo Serra da Estrela (milk exclusively from the Bordaleira; coagulated with cardo; at least thirty days; DOP)", "https://www.cm-celoricodabeira.pt/conhecer-celorico-da-beira/o-queijo-serra-da-estrela/"),
 ("Burel Factory, visit page (Amieiros Verdes, Manteigas)", "https://burelfactory.com/en/pages/visit-burel-factory"),
 ("Nominatim/OSM: Queijaria Manteigas, 49 Rua 1.º de Maio (40.401388, -7.537118)", "https://www.openstreetmap.org/search?query=Queijaria%20Manteigas"),
],
"notes": "WEAK SOURCING, flagged. The venue's Facebook page and a blog feature (continuandoaprocura.com) would not load. The municipal directory confirms what it is; the menu items and the table-12 tip come only from Tripadvisor listings read through a search summary. Owner, opening year and room are unconfirmed, so the script says nothing about them. 'Spoonable' texture and 'Manteigas means butters' are general knowledge (manteiga = butter). Burel Factory is about 900 m south of this pin; 'fifteen minutes' allows for the hill.",
},
{
"slug": "serra_05_paco_100_pressa",
"title": "Paço 100 Pressa",
"tts_title": "Passo sem pressa",
"subtitle": "A townhouse restaurant in old Covilhã",
"address": "Travessa de São Tiago, 3, 6200-031 Covilhã",
"coord": "40.279658, -7.503263",
"body": """\
The name is a pun, and it's the best advice you'll get in Covilhã.

Travessa de São Tiago, a narrow lane in the old centre of the town. Look for the tall old townhouse at number three. Paço 100 Pressa. Say the number in Portuguese, cem, and it sounds exactly like sem, which means without. So it's the house without hurry.

The building is a manor house more than a century old, and it's been given a new life as a small bed and breakfast with restaurants inside. One of them, Tradição, cooks the regional food, and sums up its own menu as flavour, refinement and irreverence. The other, Itália, does exactly what you'd guess: fresh pasta, pizzas made by hand, and the classics.

Old Covilhã is full of houses like this one, built when wool made the town rich, stacked up a hillside so steep that half the streets are stairs. Most of them stayed what they were. This one decided to feed people.

And that's really the point of coming here. Covilhã is a town you climb, and a long lunch in an old house is the right answer to a town you climb. Take the name at its word.

[beat]

When you've finished, walk north through the old town for about ten minutes to the Carpinteira footbridge, a long, bending walkway slung high over a ravine. It's the most surprising piece of modern architecture in this part of Portugal, and it's free.
""",
"respell": {**COMMON, "Paço 100 Pressa": "passo sem pressa", "Paço": "passo", "Travessa de São Tiago": "tra vessa deh sow tee ah go",
            "cem": "sem", "sem": "sem", "Tradição": "tra dee sown", "Itália": "ee tah lee ah", "Carpinteira": "car peen tay ra"},
"sources": [
 ("Paço 100 Pressa, official site ('um Paço centenário transformado 100 Pressa'; Restaurante Itália: 'Massas frescas, pizzas artesanais e receitas clássicas'; Restaurante Tradição: 'Sabor, requinte e irreverência'; Boutique B&B)", "https://www.paco100pressa.pt/"),
 ("Visit Covilhã, Paço 100 Pressa Boutique Bed & Breakfast ('This centuries-old manor has been transformed into 100 Pressa')", "https://visitcovilha.com/en/tempo-para-descansar/paco-100-pressa-boutique-bed-breakfast-2/"),
 ("Visit Covilhã, Paço 100 Pressa Tradition (hours: lunch 12:30–14:30, dinner 19:15–00:00, closed Sunday evening)", "https://visitcovilha.com/en/tempo-para-saborear/paco-100-pressa-tradition/"),
 ("Carrilho da Graça, Covilhã footbridge (about 220 m, sinuous and segmented)", "https://www.carrilhodagraca.pt/covilha"),
 ("Nominatim/OSM: Paço 100 Pressa, 3 Travessa de São Tiago (40.279658, -7.503263)", "https://www.openstreetmap.org/search?query=Pa%C3%A7o%20100%20Pressa"),
],
"notes": "The 1911 date for the building appears only on Wanderlog, not on the venue's site, so the script says 'more than a century old' (the site's 'centenário'). 'Centuries-old' on Visit Covilhã contradicts 'centenário'; not used. The 'cem / sem' pun is a reading of the name, not stated by the venue. The site lists two restaurants; Visit Covilhã says three; the script names the two the site names. Walking time to the bridge is about 650 m.",
},
{
"slug": "serra_06_museu_do_pao",
"title": "Restaurante Museu do Pão",
"tts_title": "Restaurant moo zay oo doo pown",
"subtitle": "The bread museum and its restaurant, Seia",
"address": "Rua de Sant'Ana, Quinta Fonte do Marrão, 6270-538 Seia",
"coord": "40.417956, -7.694409",
"body": """\
There's a museum here entirely about bread. And, very sensibly, it has a restaurant.

On the edge of Seia, at the foot of the mountain: a cluster of stone and timber buildings at the Quinta Fonte do Marrão. That's the Museu do Pão, the Bread Museum, and the restaurant is part of it.

It's a private museum. The project began in 1996, and it opened in September 2002, built by rebuilding and extending an old building in local stone and wood. It's bigger than you'd expect: more than three and a half thousand square metres under cover.

Have a look, if you go in, at the first room, on the cycle of bread. There's an old bakery recreated in full, and three working mills. Then comes a room on the art of bread, and one I find quite moving, on bread in politics, society and religion, which runs from 1640 to 1974.

Those two dates are worth a moment. Sixteen forty is the year Portugal won back its independence; nineteen seventy-four is the year of the revolution that brought back democracy. In between, more or less every argument this country had was, sooner or later, about bread: who had it, what it cost, and who went without.

[beat]

So eat in the restaurant, where the dishes are built around bread, and then go through to the old-style grocery shop and buy a loaf of the regional bread for the road. You're about to drive up a mountain. It's the right thing to have in the car.
""",
"respell": {**COMMON, "Museu do Pão": "moo zay oo doo pown", "Quinta Fonte do Marrão": "keen ta fon teh doo ma rown"},
"sources": [
 ("Revista Amar, Museu do Pão (14 May 2017: private museum; project from 1996; opened 26 September 2002; rebuilt and extended an existing building in local wood and stone; over 3,500 m² covered; rooms: Ciclo do Pão with recreated old bakery and three working mills, Arte do Pão, Político, Social e Religioso 1640–1974, children's space; restaurant with bread dishes, library-bar, old grocery; about 200,000 visitors a year)", "https://revistamar.com/mundo/portugal/museu-do-pao/"),
 ("Center of Portugal, Museu do Pão (private museum; Library-Bar, Historic Market, restaurant; Rua de Santana, Quinta Fonte do Marrão)", "https://www.centerofportugal.com/entity/museu-do-pao"),
 ("Coimbra Coolectiva, Este Museu é que nem Pão quente (2020 feature; restaurant with a view over the Serra; read in summary)", "https://coimbracoolectiva.pt/historias/cultura/este-museu-e-que-nem-pao-quente-e-os-miudos-vao-adorar/"),
 ("Nominatim/OSM: Restaurante Museu do Pão, Rua de Sant'Ana (40.417956, -7.694409); Museu Nacional do Pão at 40.417780, -7.694474", "https://www.openstreetmap.org/search?query=Museu%20do%20P%C3%A3o%20Seia"),
],
"notes": "The museum's own site (museudopao.pt) returned an empty page, so the facts come from a 2017 magazine feature and the regional tourism board. The 1640/1974 reading (Restoration of Independence; the Carnation Revolution) is the script's interpretation of the room's date range, and the line about bread as the subject of every argument is editorial. Founders are not named anywhere read. Current opening hours were not confirmed for 2026.",
},
# ───────────────────────────────── DRINK ─────────────────────────────────
{
"slug": "serra_07_cafe_primor",
"title": "Café Primor",
"tts_title": "Café pree mor",
"subtitle": "Rua João Alves da Silva, Covilhã",
"address": "Rua João Alves da Silva, 10, 6200-118 Covilhã",
"coord": "40.276436, -7.499700",
"body": """\
Every town has a café where its teenagers grew up. In Covilhã, it's this one.

Rua João Alves da Silva, near the courthouse. Look for the Primor sign and the terrace out front, which, on a fine day, will be full.

The Primor has been here for more than fifty years. For generations it was where the pupils of the Frei Heitor Pinto secondary school came after class, and its terrace has been a meeting point for the town's students ever since. A few years ago it changed hands and had a thorough wash and brush-up, but the regulars kept coming, which tells you most of what you need to know.

Order a coffee and a croissant, which is what it's known for. If you're here at the weekend, it does a brunch.

The interesting bit is this. Covilhã is a university town now, and a café like this is where the old town and the new students actually meet. Nobody designed that. It just happened, one coffee at a time, over half a century.

[beat]

Before you leave, look up the hill to the old town stacked above you. That's where you're going next, and you don't have to walk it: Covilhã has a set of public lifts and funiculars built for exactly that climb. Look for the Santo André lift.
""",
"respell": {**COMMON, "Primor": "pree mor", "João Alves da Silva": "zhwow al vesh da silva",
            "Frei Heitor Pinto": "fray ay tor peen too", "Santo André": "santoo an dray"},
"sources": [
 ("Fórum Covilhã, Comércios da Beira: Um Primor de «cara lavada» (more than 50 years; reopened under new management with a renewed face; near the courthouse at Rua João Alves da Silva 10; read via search summary, the page itself returned 403)", "https://www.forumcovilha.pt/noticias/noticia/?idn=12028"),
 ("Tripadvisor reviews, 'café mítico na covilhã' (traditionally frequented by pupils of the Escola Frei Heitor Pinto; terrace a meeting point for generations; read via search summary)", "https://www.tripadvisor.com.br/ShowUserReviews-g189145-d8018270-r510421248-Cafe_Primor-Covilha_Castelo_Branco_District_Central_Portugal.html"),
 ("Restaurant Guru, Café Primor (croissants; brunch; terrace; hours Mon–Sat; Instagram @primorcovilha)", "https://restaurantguru.com/Primor-Covilha"),
 ("Center of Portugal, Architectural icons (Covilhã's lifts and funicular)", "https://centerofportugal.com/article/architectural-icons"),
 ("Nominatim/OSM: Primor, Rua João Alves da Silva (40.276436, -7.499700)", "https://www.openstreetmap.org/search?query=Primor%20Covilh%C3%A3"),
],
"notes": "WEAK SOURCING, flagged. The local news story (Fórum Covilhã) returned 403 and was read only through a search summary; the student history comes from review text, also via summary; menu and brunch from an aggregator. There is also a Facebook page for 'Primor Estação', which may be a second branch: OSM puts this café in the Bairro da Estação, on the right street, so check on site that the pin is the original café by the courthouse. Hours (Mon–Sat, closed Sunday) are aggregator-only. The 'old town and students meet' pivot is editorial.",
},
# ───────────────────────────────── SHOP ─────────────────────────────────
{
"slug": "serra_08_burel_factory",
"title": "Burel Factory",
"tts_title": "Boo rel Factory",
"subtitle": "The old Lanifícios Império mill, Manteigas",
"address": "Amieiros Verdes, 6260-028 Manteigas",
"coord": "40.393375, -7.541044",
"body": """\
If the doors are open, listen. Some of the machinery in there has been making that noise since the nineteenth century.

Amieiros Verdes, on the southern edge of Manteigas. The long mill building in front of you is the Burel Factory, and the shop is inside, by the way in.

This was Lanifícios Império, founded in 1947 and, in its day, the most important wool mill in the Serra da Estrela. It ended up insolvent, and in 2011 it was rescued by a new company, Burel Factory, which restored it. Their decision, in their own words, was simple: "We kept the nineteenth-century machines." The looms and the carding machines are the originals, and they're still in use.

What they make is burel: a dense, felted wool cloth, traditional to this mountain. It goes through the old sequence, warping, carding, spinning, weaving, and then fulling, which means working the woven cloth wet until it shrinks and thickens into something close to felt. It started with the wool of the Bordaleira, the local sheep, which is the same breed whose milk makes the cheese.

And here's the thing. A modernised mill would have been worth nothing by 2011. This one was worth saving precisely because nobody had got round to modernising it.

[beat]

Book a tour: they run Monday to Saturday, at eleven and at four, and they cost five euros. Then, if you're staying the night up the hill at Casa de São Lourenço, look up at the restaurant ceiling. The golden stars are burel, from these looms.
""",
"respell": {**COMMON, "Amieiros Verdes": "amee ay roosh vair desh", "Lanifícios Império": "lanny fee see oosh eem peh ree oh",
            "São Lourenço": "sow loo ren so"},
"sources": [
 ("Burel Factory, Visit (Lanifícios Império, 'the most important wool factory in the Serra da Estrela region', 1947; rescued from insolvency in 2011; looms, carding machines; visits Mon–Sat 11:00 and 16:00 by booking, €5; shop Mon–Sat 9:00–18:00)", "https://burelfactory.com/en/pages/visit-burel-factory"),
 ("Burel Factory, History ('We kept the 19th-century machines'; 'ancestral machines whose sounds have been heard since the 19th century')", "https://burelfactory.com/en/pages/history"),
 ("Burel Factory, Facts (burel: 'a dense, fulled wool cloth traditional to Serra da Estrela'; warping, carding, spinning, weaving, fulling; Bordaleira 'the historic wool at the foundation of burel'; CEO Isabel Costa)", "https://www.burelfactory.com/en/pages/burel-factory-facts"),
 ("Câmara Municipal de Celorico da Beira, O Queijo Serra da Estrela (milk exclusively from the Bordaleira)", "https://www.cm-celoricodabeira.pt/conhecer-celorico-da-beira/o-queijo-serra-da-estrela/"),
 ("Casa de São Lourenço, Restaurante (ceiling of golden stars in burel)", "https://casadesaolourenco.pt/restaurante"),
 ("Nominatim/OSM: Burel Factory, Rua dos Amieiros Verdes (40.393375, -7.541044)", "https://www.openstreetmap.org/search?query=Burel%20Factory%20Manteigas"),
],
"notes": "Lonely Planet says the mill opened in 1960; the company's own pages say 1947 (as Lanifícios Império). The script uses 1947. One source dates the takeover to 2010; the company says 2011. The company's facts page lists Churra and Merino as well as Bordaleira, so the script says burel 'started with' the Bordaleira, not that it is made only from it. The quote is translated to 'nineteenth-century' in words so it reads aloud cleanly. The 'not modernised' pivot is editorial. Tour times and price are the company's own; re-check before publishing.",
},
{
"slug": "serra_09_solar_do_queijo",
"title": "Solar do Queijo",
"tts_title": "Solar doo kay zhoo",
"subtitle": "Largo de Santa Maria, Celorico da Beira",
"address": "Largo de Santa Maria, 5, 6360-315 Celorico da Beira",
"coord": "40.638133, -7.391472",
"body": """\
Serra da Estrela cheese has three ingredients worth knowing: the milk of one breed of sheep, the flower of a thistle, and time.

Largo de Santa Maria, in the old part of Celorico da Beira, a short walk below the castle. The grand stone house in front of you is the Solar do Queijo, the cheese manor. It's a museum to the cheese, and a shop for it.

Inside are the tools of the old way of making it, laid out in order, from the milking to the tasting table. Take the ingredients one at a time. The milk comes only from the Bordaleira, the sheep of these hills. It's curdled with cardo, the flower of a wild thistle gathered from the local countryside, rather than with rennet from an animal. And the cheese is left to cure for at least thirty days. Follow all of that, in this region, and it can carry the protected name.

The thistle is the bit I love. It gives the cheese a faintly bitter, vegetal edge, and it means a sheep's cheese that has never needed anything from inside an animal. It's an old solution, and a rather elegant one.

Celorico calls itself the capital of this cheese, and every year it backs the claim with a cheese fair. If you're here in the season, you'll see the farmers come down with their wheels of cheese.

[beat]

Before you go in, look up the hill. The castle is a couple of minutes' walk away, and from the top you can see the north face of the Serra da Estrela, the pastures where the milk comes from. Then come back down and buy a cheese.
""",
"respell": {**COMMON, "Solar do Queijo": "solar doo kay zhoo", "Largo de Santa Maria": "largo deh santa ma ree ah",
            "Celorico da Beira": "seh loh ree koo da bay ra", "Celorico": "seh loh ree koo", "cardo": "kar doo"},
"sources": [
 ("All About Portugal, Solar do Queijo da Serra da Estrela (historic area of Celorico, 'bem perto do castelo'; 'magnífico edifício datado do século XVII'; Museu do Agricultor e do Queijo; Largo de Santa Maria 5; Tue–Sun 09:00–13:00, 14:00–17:00)", "https://www.allaboutportugal.pt/pt/celorico-da-beira/saberes-e-sabores/solar-do-queijo-da-serra-da-estrela"),
 ("VisitPortugal, Museu do Solar do Queijo (tools used for traditional production, from milking to the tasting table; sells cheese, cured meats, sweets; read via search summary, the page itself is behind a bot check)", "https://www.visitportugal.com/en/node/138454"),
 ("Câmara Municipal de Celorico da Beira, O Queijo Serra da Estrela (milk exclusively from the Bordaleira; coagulation with cardo from the regional flora; at least thirty days; DOP)", "https://www.cm-celoricodabeira.pt/conhecer-celorico-da-beira/o-queijo-serra-da-estrela/"),
 ("Câmara Municipal de Celorico da Beira, home page (registration open for the Feira do Queijo 2027, posted 15 December 2026)", "https://www.cm-celoricodabeira.pt/"),
 ("Nominatim/OSM: Solar do Queijo, 5 Praça de Santa Maria (40.638133, -7.391472)", "https://www.openstreetmap.org/search?query=Solar%20do%20Queijo%20Celorico"),
],
"notes": "The building's date conflicts (17th century per All About Portugal; second half of the 18th per VisitPortugal), so the script calls it a grand stone house and gives no date. 'Capital of this cheese' is softened to 'calls itself'. The bitter, vegetal taste of thistle-set cheese and the point that the coagulant is plant-based are general knowledge; the municipal page confirms the thistle. That the castle view takes in the Serra's north face is plausible but unchecked; confirm on site. The protected status requires more than the three conditions named; 'Follow all of that... it can carry the protected name' is deliberately loose.",
},
# ───────────────────────────────── VISIT ─────────────────────────────────
{
"slug": "serra_10_ponte_pedonal_carpinteira",
"title": "Ponte Pedonal da Ribeira da Carpinteira",
"tts_title": "Ponte pedonal da ree bay ra da car peen tay ra",
"subtitle": "Carrilho da Graça's footbridge, Covilhã",
"address": "Ponte Pedonal da Ribeira da Carpinteira, 6200 Covilhã",
"coord": "40.285549, -7.502855",
"body": """\
Covilhã has a problem, and the problem is the ground.

Stand at one end of the footbridge, where it leaves solid ground. Ahead of you, a long, narrow walkway striking out over the ravine of the Carpinteira stream, and bending as it goes. On the far side is the old town; behind you, the newer neighbourhood of Penedos Altos.

The bridge was designed by the Lisbon architect João Luís Carrilho da Graça and finished in 2009. It's about two hundred and twenty metres long, and in 2012 it won the Ibero-American Biennial of Architecture and Urbanism award. Have a look at the line of it first. It isn't straight, and it isn't a curve either. It comes in three pieces. The middle section crosses the valley head on, at right angles, the shortest way over. The two end sections then turn, each one swinging round to meet its own anchoring point on the slopes.

Now walk out to the middle and look down. Before this bridge, getting from one side to the other meant going all the way down into the valley and all the way back up the other side. In a town built on a slope this steep, that's a proper walk.

Here's what I like about it. It's a piece of public transport disguised as a sculpture. Covilhã has spent the last twenty years building lifts, funiculars and bridges to get its people up and down the hill, and this is the one that also happens to be beautiful.

[beat]

When you reach the town side, carry on to the Public Garden, the Jardim Público. There's a pair of lifts there, opened in 2015, that finish the job the bridge starts: from Penedos Altos to the centre without climbing a single step.
""",
"respell": {**COMMON, "Carpinteira": "car peen tay ra", "Ribeira": "ree bay ra", "Pedonal": "peh doe nal",
            "João Luís Carrilho da Graça": "zhwow loo eesh ca reel yoo da grah sa", "Carrilho da Graça": "ca reel yoo da grah sa",
            "Penedos Altos": "peh nay doosh al toosh", "Jardim Público": "zhar deem poo blee koo", "Ibero-American": "ibero American"},
"sources": [
 ("Carrilho da Graça, Covilhã footbridge (2009; 'sinuous and segmented'; 'about 220 m'; central section perpendicular to the valley, the other two inflected towards their anchoring points; VIII BIAU award, 2012)", "https://www.carrilhodagraca.pt/covilha"),
 ("Center of Portugal, Architectural icons (Carpinteira bridge about 220 m; Public Garden lifts opened 2015, linking Penedos Altos to the centre together with the bridge; the city's network of lifts and funicular)", "https://centerofportugal.com/article/architectural-icons"),
 ("Nominatim/OSM: Ponte Pedonal da Ribeira da Carpinteira (40.285549, -7.502855)", "https://www.openstreetmap.org/search?query=Ponte%20pedonal%20da%20Carpinteira"),
],
"notes": "The height above the stream and the structure and materials are not on either page read, so the script describes only what the listener can see. Which end is Penedos Altos and which is the old town should be checked on site; the tourism page says the lifts and bridge together link Penedos Altos to the centre. 'Twenty years' of lifts and bridges is approximate (lifts dated 2009, 2013, 2015; the funicular 'free since 2013'). Centerofportugal's Travel + Leisure claim is not used.",
},
{
"slug": "serra_11_museu_de_lanificios",
"title": "Museu de Lanifícios da Universidade da Beira Interior",
"tts_title": "Moo zay oo deh lanny fee see oosh",
"subtitle": "The Royal Cloth Factory, Covilhã",
"address": "Rua Marquês d'Ávila e Bolama, Universidade da Beira Interior (Polo I), 6200-001 Covilhã",
"coord": "≈40.2830, -7.5035 (approximate — confirm the entrance on site)",
"body": """\
In 1764, the most powerful man in Portugal decided this town would make the country's cloth.

You're at the University of Beira Interior, its oldest campus, near the Goldra stream. Look for the museum signs, for the Museu de Lanifícios, the wool museum, and the entrance to the old dye works.

The man was the Marquis of Pombal, who ran Portugal for the king in the years after the great Lisbon earthquake, and this was his Royal Cloth Factory, a state manufacture. Have a look at what's under your feet once you're inside. When the university was converting these buildings, the builders found the dye works of the old royal factory, and rather than build over them, they kept the remains. The museum opened around them in 1992. That part alone covers about seven hundred and fifty square metres, and the whole thing is classified as national heritage.

There's more of it round the town, if you've the appetite. The museum also looks after the Veiga factory, the headquarters of a wool company founded here by José Mendes Veiga in 1784, which opened as part of the museum in 2005. And it looks after the sun tenters at Sineiro, where the finished cloth was stretched out in the open to dry.

What's worth knowing, standing here, is what happened next. When the mills closed, Covilhã didn't knock them down. It put a university inside them. The town that used to make the cloth now teaches, in the very same rooms. The museum's motto says it better than I can: the thread from the past weaving the future.

[beat]

It's open Tuesday to Saturday, morning and afternoon. Ask about the guided walking routes, which take you out to the other wool sites in the town, the sun tenters included.
""",
"respell": {**COMMON, "Lanifícios": "lanny fee see oosh", "Museu de Lanifícios": "moo zay oo deh lanny fee see oosh",
            "Beira Interior": "bay ra in teh ree or", "Goldra": "gold ra", "Pombal": "pom bal",
            "José Mendes Veiga": "zho zeh mendesh vay ga", "Veiga": "vay ga", "Sineiro": "see nay roo"},
"sources": [
 ("Museu de Lanifícios da UBI, official site, About (Royal Textile Factory, 'a state manufacture, founded by the Marquis of Pombal in 1764'; dye-house area preserved, 'the archaeological remains gathered during the architectonic intervention'; about 750 m², near the Goldra stream, Pole I of UBI; inaugurated 1992; National Cultural Heritage; Royal Veiga Factory, company founded by José Mendes Veiga in 1784, inaugurated 30 April 2005; Sun Tenters at Sineiro)", "https://museu.ubi.pt/?cix=2999&lang=4"),
 ("Museu de Lanifícios da UBI, motto ('The thread from the past weaving the future')", "https://museu.ubi.pt/?cix=2990&lang=4"),
 ("Museu de Lanifícios da UBI, news (open Tuesday to Saturday, 10h–13h and 14h30–18h; guided visits, walking routes, textile workshops)", "https://museu.ubi.pt/?cix=3029&lang=1"),
 ("VisitPortugal, Museu de Lanifícios (address Rua Marquês d'Ávila e Bolama; read via search summary)", "https://www.visitportugal.com/en/node/138390"),
],
"notes": "⚠️ COORDINATE IS APPROXIMATE. Neither OSM, the museum site nor VisitPortugal gave a point; it is placed on Rua Marquês d'Ávila e Bolama at UBI's Polo I and must be checked against the museum entrance before wiring. The museum says 'archaeological remains gathered during the architectonic intervention', so the script says the builders found the dye works, not that they were excavated. The museum calls the Veiga site the 'Royal Veiga Factory' while describing it as a company's headquarters; the script calls it the Veiga factory. Pombal's role after the 1755 earthquake is general knowledge. 'When the mills closed... put a university inside them' is the script's reading of UBI occupying the factory buildings.",
},
{
"slug": "serra_12_elevador_santo_andre",
"title": "Elevador de Santo André",
"tts_title": "Elevador deh santoo an dray",
"subtitle": "Covilhã's lifts, funicular and bridges",
"address": "Escadas de Santo André, 6200 Covilhã",
"coord": "40.278650, -7.505515",
"body": """\
In most towns, the public transport goes along. In Covilhã, it goes up.

At the foot of the Santo André steps, by the lift station. Look up the slope: a glass cabin on rails, running up the hill alongside the stairs.

This is the Santo André lift. It opened in March 2009, with a panoramic cabin for eight people, climbing at an angle of twenty-nine degrees. It's the easy way up to the University of Beira Interior, and the students know it.

It isn't alone. In 2013 another lift opened at the Goldra Park, taking eleven people up to Rua Ávila e Bolama. There's a funicular at São João de Malta, two hundred metres long, free to use. And in 2015 a pair of lifts opened at the Public Garden, which, together with the Carpinteira footbridge, link the neighbourhood of Penedos Altos to the centre.

Here's the thing. Covilhã sits on the side of the Serra da Estrela, and for most of its history, getting about meant stairs. Instead of fighting the hill with roads, the town has been quietly building a network of lifts and bridges, one piece at a time. You're standing on one of the pieces.

[beat]

Ride it up, and at the top, turn round. The whole valley opens out behind you, the one the wool mills grew up in. Then go and find the Goldra lift for the next bit of the climb.
""",
"respell": {**COMMON, "Santo André": "santoo an dray", "Elevador": "elevador", "Goldra": "gold ra",
            "Rua Ávila e Bolama": "roo ah ah vee la ee boo lah ma", "São João de Malta": "sow zhwow deh malta",
            "Carpinteira": "car peen tay ra", "Penedos Altos": "peh nay doosh al toosh", "Beira Interior": "bay ra in teh ree or"},
"sources": [
 ("Center of Portugal, Architectural icons (Elevador de Santo André: opened March 2009, panoramic cabin for 8, 29°, access to UBI; Goldra Park lift: September 2013, 11 people, 32°, to Rua Ávila e Bolama; S. João de Malta funicular: free since 2013, 200 m; Public Garden lifts: 2015, with the Carpinteira bridge linking Penedos Altos to the centre)", "https://centerofportugal.com/article/architectural-icons"),
 ("UBI thesis on Covilhã's urban mobility (treats the Elevador de Santo André and the funicular as separate installations; read via search summary)", "https://ubibliorum.ubi.pt/bitstreams/eb108b8a-3306-4ccd-bbf1-9ab11d0afce7/download"),
 ("Nominatim/OSM: Elevador de Santo André, Escadas de Santo André (40.278650, -7.505515; tagged funicular)", "https://www.openstreetmap.org/search?query=Elevador%20de%20Santo%20Andr%C3%A9%20Covilh%C3%A3"),
],
"notes": "WEAK SOURCING, flagged. Only the regional tourism board gives the details, and travel listings disagree about a 'Funicular de Santo André' installed in 2013 (likely the São João de Malta funicular, which the same tourism page dates to 2013). There is also an Elevador de Santo André in Guarda; do not confuse them. 'A glass cabin on rails, alongside the stairs' rests on 'panoramic cabin', the 29° incline and OSM's funicular tag; confirm on site. The view from the top is not sourced; check it. No municipal page was found.",
},
{
"slug": "serra_13_museu_abel_manta",
"title": "Museu Municipal de Arte Moderna Abel Manta",
"tts_title": "Moo zay oo moo nee see pal deh arteh moderna ah bell manta",
"subtitle": "The Solar dos Condes de Vinhó e Almedina, Gouveia",
"address": "Rua Direita, 6290-356 Gouveia",
"coord": "40.493250, -7.592227",
"body": """\
A small mountain town is not where you'd expect to find Paula Rego. And yet.

Rua Direita, the old main street of Gouveia. The manor house in front of you, with the family coat of arms over the main door, is the Solar dos Condes de Vinhó e Almedina. Since 1985 it's been the town's museum of modern art, named after the painter Abel Manta.

Abel Manta was born here in Gouveia in 1888 and died in Lisbon in 1982, having spent most of a long life painting and teaching. You'll find his best-known pictures in the big national collections; his Game of Draughts, from 1927, is in the Chiado museum in Lisbon. Here, the town keeps part of his own estate. Have a look for his self-portrait from around 1939.

The house itself is plain and handsome: a cellar and two floors, bought by the council for the purpose. Until 1995 it was the town library as well.

But the interesting bit is what's hanging beside him. The collection runs to around a hundred works by Portuguese painters of the twentieth century, among them Vieira da Silva, Júlio Pomar and Paula Rego. In a town of this size, at the foot of the mountain, that's quite something to come across.

[beat]

When you come out, walk the length of Rua Direita. It's the street Abel Manta grew up on, and it's still the best way to see the old town.
""",
"respell": {**COMMON, "Abel Manta": "ah bell manta", "Rua Direita": "roo ah dee ray ta",
            "Solar dos Condes de Vinhó e Almedina": "solar doosh con desh deh veen yo ee al meh dee na",
            "Vieira da Silva": "vee ay ra da silva", "Júlio Pomar": "joolee oh poo mar", "Paula Rego": "paula ray go",
            "Chiado": "shee ah doo"},
"sources": [
 ("Câmara Municipal de Gouveia, Solar dos Condes de Vinhó e Almedina – Museu Abel Manta (bought by the council; museum since 1985; cellar and two floors; coat of arms over the main door on Rua Direita; library until August 1995; 'parte do espólio do pintor, natural de Gouveia')", "https://www.cm-gouveia.pt/espaco/solar-dos-condes-de-vinho-e-almedina-museu-abel-manta/"),
 ("Wikipedia (pt), Abel Manta (born 12 October 1888, Gouveia; died 9 August 1982, Lisbon; painter and teacher; Jogo de Damas, 1927, Museu do Chiado; self-portrait c. 1939 in the Gouveia museum)", "https://pt.wikipedia.org/wiki/Abel_Manta"),
 ("Wikipedia (pt), Museu Municipal de Arte Moderna Abel Manta (opened February 1985; 108 works by 72 painters incl. Vieira da Silva, Júlio Pomar, Paula Rego; 18th-century building)", "https://pt.wikipedia.org/wiki/Museu_Municipal_de_Arte_Moderna_Abel_Manta"),
 ("Nominatim/OSM: Museu de Arte Moderna Abel Manta, Rua Direita (40.493250, -7.592227)", "https://www.openstreetmap.org/search?query=Museu%20de%20Arte%20Moderna%20Abel%20Manta"),
],
"notes": "The collection count (108 works by 72 painters) is an uncited Wikipedia lead, so the script says 'around a hundred'. The artist names are from the same article; confirm they are on show before recording. 'Grew up on Rua Direita' is NOT sourced: he was born in the parish of São Pedro, Gouveia; soften to 'the old town he grew up in' if unconfirmed. OSM names the street Rua Direita at the pin; the municipal page agrees.",
},
{
"slug": "serra_14_cise",
"title": "Centro de Interpretação da Serra da Estrela",
"tts_title": "Centro deh in ter preh ta sown da serra da shtrayla",
"subtitle": "CISE, Seia",
"address": "Praceta Os Doze de Inglaterra, Quintela, 6270 Seia",
"coord": "40.419148, -7.710814",
"body": """\
Before you go up the mountain, it helps to know what you're looking at. That's what this place is for.

On the edge of Seia, in a park of about three hectares: the low building in front of you is CISE, the Serra da Estrela Interpretation Centre.

The town calls it the perfect starting point for exploring the highest range of mountains in mainland Portugal, and for once the brochure is right. Inside there's a permanent exhibition on the mountain's plants, its animals and its rocks, with interactive displays and a bit of virtual reality for the walk to the top you may not get round to.

Have a look, especially, at the geology. The Serra da Estrela is a granite mountain shaped by ice. During the last ice age, glaciers sat on the plateau and ground out the valleys, and near Manteigas the ice was more than three hundred metres thick. Once you know that, the whole mountain starts to read differently: the flat bowls, the scattered boulders, the long U-shaped valleys.

So treat this as the key to the map. Half an hour here, and the next fifty kilometres make a great deal more sense.

[beat]

When you're done, take the road up the mountain from Seia. On the way you'll pass the Lagoa Comprida reservoir, whose first dam went up in 1911, and the higher you climb, the more of what you've just seen you'll be able to spot from the car.
""",
"respell": {**COMMON, "CISE": "see zeh", "Lagoa Comprida": "la go ah com pree da"},
"sources": [
 ("Visit Seia, Centro de Interpretação da Serra da Estrela ('o ponto de partida perfeito para explorar a maior cadeia montanhosa de Portugal Continental'; permanent exhibition with interactive technologies and virtual reality on fauna, flora and geology; park of about three hectares; Tue–Sun 10:00–18:00)", "https://visitseia.pt/centro-de-interpretacao-da-serra-da-estrela/centro-de-interpretacao-da-serra-da-estrela/"),
 ("Câmara Municipal de Seia, CISE hosts water-resources exhibition (Lagoa Comprida dam built 1911)", "https://cm-seia.pt/a-nao-perder/cise-acolhe-exposicao-recursos-hidricos-historia-sociedade-e-saber/"),
 ("Estrela UNESCO Global Geopark via DGEG, Zêzere Glacial Valley geosite (U-shaped valley; ice reached 340 m thick near Covão da Albergaria)", "https://roteirodasminas.dgeg.gov.pt/en/lista-de-pontos/zezere-glacial-valley-geosite-en-1/"),
 ("Nominatim/OSM: Centro de Interpretação da Serra da Estrela, Praceta Os Doze de Inglaterra (40.419148, -7.710814)", "https://www.openstreetmap.org/search?query=CISE%20Seia"),
],
"notes": "CISE's own site returned only a title, so facts come from the municipal tourism site. The building's architect and opening date were not found; the script says nothing about them. 'The highest range in mainland Portugal' is the municipality's claim, quoted as theirs. The ice thickness is placed 'near Manteigas' (Covão da Albergaria is in the Zêzere valley above Manteigas). That the Seia road (N339) passes Lagoa Comprida is general knowledge; confirm the route. 'First dam went up in 1911' follows the municipal note's 'built in 1911'.",
},
# ──────────────────────────────── OBSERVE ────────────────────────────────
{
"slug": "serra_15_nossa_senhora_da_boa_estrela",
"title": "Santuário de Nossa Senhora da Boa Estrela",
"tts_title": "Sanctuary of nossa sen yora da boa shtrayla",
"subtitle": "The Madonna in the rock, Covão do Boi",
"address": "Covão do Boi, off the N339, Unhais da Serra, Covilhã",
"coord": "40.323041, -7.602072",
"body": """\
Somebody carved a Madonna more than seven metres tall into the side of this mountain. Most people drive straight past her.

Covão do Boi, just off the road below the Torre, about eighteen hundred and fifty metres up. Face the rock wall. She's cut in low relief into the granite, so the shape comes and goes with the light. Give your eyes a moment.

This is Nossa Senhora da Boa Estrela, Our Lady of the Good Star, patron saint of the shepherds of this mountain. The idea came from the local parish priest. In 1940 a cross had been put up on the highest point of the Serra, and he'd watched the crowds who came for it. Six years later, in 1946, this was unveiled, carved by the sculptor António Duarte.

Have a look at how little was added. There's no plinth, no niche, no building round her. The rock is the church. Every year, on the second Sunday of August, a pilgrimage comes up here, and the shepherds' patron gets her congregation, at about the height where the sheep used to spend the summer.

What I find rather lovely is the name. Estrela is the mountain, and estrela is a star, so she's the good star of the Star Mountain, and the shepherds who walked up here at night would have known exactly what that meant.

[beat]

Before you go, look at the rock around her. The granite here breaks into tall, column-like blocks; it's a protected geological site in its own right. And from here, the Torre, the top of the mountain, is only a couple of minutes up the road.
""",
"respell": {**COMMON, "Nossa Senhora da Boa Estrela": "nossa sen yora da boa shtrayla", "Covão do Boi": "coo vown doo boy",
            "António Duarte": "an tonee oo dwar teh", "estrela": "shtrayla", "Torre": "torreh"},
"sources": [
 ("Geocaching GC289XA, Senhora da Boa Estrela (Covão do Boi; low relief in the rock at 1,850 m; unveiled 1946; over 7 m; by António Duarte; idea of the local parish priest after a cross was erected on the highest point in 1940; patroness of shepherds; festival on the second Sunday of August)", "https://www.geocaching.com/geocache/GC289XA"),
 ("Wikipedia (pt), Torre (Serra da Estrela) ('um monumento gravado na rocha em homenagem a Nossa Senhora da Boa Estrela, padroeira dos pastores')", "https://pt.wikipedia.org/wiki/Torre_(Serra_da_Estrela)"),
 ("Estrela UNESCO Global Geopark via DGEG, Granite columns of Covão do Boi geosite (found by search)", "https://roteirodasminas.dgeg.gov.pt/en/lista-de-pontos/granite-collumns-of-covao-do-boi-geosite-en-1/"),
 ("Nominatim/OSM: Santuário de Nossa Senhora da Boa Estrela, Unhais da Serra (40.323041, -7.602072); Atlas Obscura gives 40.323038, -7.602109", "https://www.openstreetmap.org/search?query=Nossa%20Senhora%20da%20Boa%20Estrela"),
],
"notes": "WEAK SOURCING, flagged. The core facts (1946, António Duarte, over 7 m, 1,850 m, the priest's idea, August pilgrimage) come from a geocache listing, consistent with a search summary of Atlas Obscura (which 403'd). Atlas Obscura's summary calls Duarte 'a local priest'; the geocache credits the priest with the idea, so the script treats Duarte as the sculptor only. The granite-columns geosite was found by search and not read in full; 'protected geological site' is from its geosite status. 'Sheep spent the summer at about this height' and the night-walking shepherds are editorial. The Torre is about 1 km west of this pin.",
},
{
"slug": "serra_16_covao_dametade",
"title": "Covão d'Ametade",
"tts_title": "Coo vown da meh tah deh",
"subtitle": "The head of the Zêzere glacial valley",
"address": "ER 338, Manteigas (São Pedro), 6260 Manteigas",
"coord": "40.328892, -7.588731",
"body": """\
Twenty thousand years ago, you'd have been standing under several hundred metres of ice.

Covão d'Ametade, at the top of the Zêzere valley. Walk in from the road to the flat floor of the basin, among the birch trees, with the stream running through. Ahead of you and above, the great grey cliffs of the Cântaros, the granite peaks at the head of the valley.

This flat ground is what a glacier leaves behind. The ice dug a hollow here, deeper than the valley around it, and when the ice went, the hollow filled up with sediment, which is why it's so level, and why it stays so damp. People farmed it and grazed their animals on it for centuries. And that stream at your feet is the young Zêzere, one of the great rivers of central Portugal, very near its start.

Now turn round and look down the valley. That's the Zêzere glacial valley, and it has the shape glaciers always leave: a U, not a V. It runs like that for ten kilometres, all the way to Manteigas. A little way down, near Covão da Albergaria, the ice was once three hundred and forty metres thick.

Here's the thing. Most landscapes take some imagination. This one hardly needs any. You can stand here and see the outline of the ice, simply by looking at the shape of the space it's left.

[beat]

If you've a couple of hours and decent shoes, walk down the valley floor towards Manteigas. And if you can, come back in autumn, when the birches go yellow.
""",
"respell": {**COMMON, "Covão d'Ametade": "coo vown da meh tah deh", "Cântaros": "kan ta roosh",
            "Covão da Albergaria": "coo vown da al ber ga ree ah"},
"sources": [
 ("Estrela UNESCO Global Geopark via DGEG, Covões da Ametade and Albergaria geosite ('glacial overdeepenings in the Zêzere valley, filled by post-glacial deposition'; used in the past for agriculture and shepherding)", "https://roteirodasminas.dgeg.gov.pt/en/lista-de-pontos/covoes-da-ametade-and-albergaria-geosite-en-1/"),
 ("Estrela UNESCO Global Geopark via DGEG, Zêzere Glacial Valley geosite ('a U-shaped cross-section profile along 10 km, between Covão da Ametade and the town of Manteigas'; 'the ice thickness reached 340 meters close to the Covão da Albergaria')", "https://roteirodasminas.dgeg.gov.pt/en/lista-de-pontos/zezere-glacial-valley-geosite-en-1/"),
 ("Atlas Obscura, Covão da Ametade (birches on the poorly drained floor; the stream as the start of the Zêzere; read via search summary, the page 403'd)", "https://atlasobscura.com/places/covao-da-ametade"),
 ("Geocaching GC12J04 (between the Cântaro Magro and Cântaro Gordo; birch wood; read via search summary)", "https://www.geocaching.com/geocache/GC12J04"),
 ("Nominatim/OSM: Covão d'Ametade (40.328892, -7.588731); information board on the ER 338 at 40.328100, -7.586761", "https://www.openstreetmap.org/search?query=Covao%20d%27Ametade"),
],
"notes": "The Geopark spells it 'Covões da Ametade' (plural) and 'Covão da Ametade'; Google Maps uses 'Covão d'Ametade'. 'Twenty thousand years ago' is the general dating of the last glacial maximum, not from the pages read; the Geopark pages give no date. 'Very near its start' softens the claim that this is the Zêzere's source (Atlas Obscura and a geocache say so; the Geopark does not). 'One of the great rivers of central Portugal' is general knowledge. Birches going yellow in autumn: general.",
},
{
"slug": "serra_17_poco_do_inferno",
"title": "Poço do Inferno",
"tts_title": "Posso doo een fer noo",
"subtitle": "The waterfall on the Leandres stream, Manteigas",
"address": "Poço do Inferno, CM 1022, Manteigas (São Pedro), 6260 Manteigas",
"coord": "40.372537, -7.516528",
"body": """\
The name means Hell's Well. It's one of the coolest, greenest places on the mountain, which is a joke somebody local presumably enjoyed.

From the little car park, follow the path down to the viewpoint below the falls. In front of you, a stream drops off a granite ledge into a dark pool, with the rock walls closing in on either side.

That stream is the Ribeira de Leandres, on its way down to join the Zêzere at Manteigas. The drop is about ten metres, at roughly a thousand and eighty metres above the sea. Have a look at the rock the water's cutting through. This is a listed geosite of the Estrela Geopark, picked out for the rock itself, the granite and the way it breaks.

The gift, if you're lucky with the weather, comes in winter. In the hardest winters the fall freezes, and the water hangs off the ledge as ice. That's when the name starts to look like a deliberate bit of irony.

Here's what I like about it. Hell, in most traditions, is hot. Up here, they gave the name to a cold, dark, wet hole in the hillside, and they were probably thinking less about fire than about how hard it was to get to.

[beat]

When you leave, take the road back down towards Manteigas slowly. It runs along the hillside above the Zêzere valley, and there are a few places to pull in and look straight down its U-shaped length.
""",
"respell": {**COMMON, "Poço do Inferno": "posso doo een fer noo", "Ribeira de Leandres": "ree bay ra deh lee an dresh"},
"sources": [
 ("Wikipedia (pt), Poço do Inferno (Ribeira de Leandres; 'cerca de 10 metros de altura'; '1080 metros de altitude'; geosite of the Estrela Geopark, BG 19, petrological; 'nos Invernos mais rigorosos, chega mesmo a transformar-se em gelo')", "https://pt.wikipedia.org/wiki/Po%C3%A7o_do_Inferno"),
 ("Estrela UNESCO Global Geopark, home page (geosites)", "https://geoparkestrela.pt"),
 ("Nominatim/OSM: Poço do Inferno waterfall (40.372537, -7.516528); trailhead at 40.373591, -7.517777", "https://www.openstreetmap.org/search?query=Po%C3%A7o%20do%20Inferno%20Manteigas"),
],
"notes": "Only Wikipedia could be read; the geopark's geosite page was not reachable (the DGEG list returned 500). That the Leandres joins the Zêzere at Manteigas, the car park, the path down to a viewpoint, and the road's pull-ins are general/observed knowledge, not sourced: confirm on site. 'Petrological' geosite is rendered as 'picked out for the rock itself'. The explanation of the name is the script's speculation and says so ('presumably', 'probably').",
},
{
"slug": "serra_18_torre",
"title": "Torre",
"tts_title": "Torreh",
"subtitle": "The summit of the Serra da Estrela",
"address": "Torre, Estrada Nacional 338-1, Loriga, Seia",
"coord": "40.321817, -7.613810",
"body": """\
You're standing on the highest point of mainland Portugal. It isn't, I'm afraid, a very pretty one.

The summit of the Serra da Estrela. Find the round stone tower with battlements along its top. That tower is what gives this place its name, Torre. Behind you, the white domes of the old radar station, and the summit buildings with their restaurant and shops.

The height is nineteen hundred and ninety-three metres. Seven short of two thousand, which has bothered people for a long time. The story goes that early in the nineteenth century, King João the Sixth had the stone tower built here to make up the difference, so that Portugal could have its two thousand metres. Nobody's ever proved it. But it's too good a story to leave out.

The domes are less romantic. They belong to an Air Force radar station, built in 1957, and they're the thing everyone sees from miles away.

And here's the thing. This is the most built-on summit you'll ever stand on, and almost all of it is here for the same reason: because it's the top. The tower, the radar, the café, the car park. None of it would be here if this hill were seven metres lower than another one.

[beat]

So turn your back on all of that and look out, east and south, over the plateau. Then drive a minute or two down the road towards Covilhã, and look out for a Madonna carved into the rock at Covão do Boi. Easily the best thing on this part of the mountain, and most people never stop.
""",
"respell": {**COMMON, "Torre": "torreh", "João": "zhwow", "Covão do Boi": "coo vown doo boy"},
"sources": [
 ("Wikipedia (pt), Torre (Serra da Estrela) (1,993 m; highest point of mainland Portugal; 'Diz-se, embora tal não seja confirmado, que o rei D. João VI teria no início do século XIX mandado erigir aqui um monumento em pedra... até chegar aos 2 000 m'; restaurant and shops)", "https://pt.wikipedia.org/wiki/Torre_(Serra_da_Estrela)"),
 ("Wikipedia (en), Torre (Serra da Estrela) ('Air Force radar station built in 1957'; trig point; 1,993 m per the Instituto Geográfico do Exército)", "https://en.wikipedia.org/wiki/Torre_(Serra_da_Estrela)"),
 ("Nominatim/OSM: Torre, Estrada Nacional 338-1 (40.321817, -7.613810); Estrela peak at 40.321882, -7.612926", "https://www.openstreetmap.org/search?query=Torre%20Seia"),
],
"notes": "The King João VI story is explicitly unconfirmed in the source, and the script presents it as a story. The tower described is the crenellated round stone tower seen in the 2026-12 Pexels candidates (e.g. Catarina Paulo, 38016580); a separate stone pillar topped with a cross stands nearby and is not named in the script. Whether the radar domes are still in use is not stated; the script says 'old radar station' and 'belong to an Air Force radar station', which may need adjusting. The Boa Estrela carving is about 1 km east of the summit on the road towards Covilhã and Penhas da Saúde; confirm the direction.",
},
{
"slug": "serra_19_castelo_de_linhares",
"title": "Castelo de Linhares",
"tts_title": "Castelo deh leen yar ush",
"subtitle": "Linhares da Beira, on the north slope of the Serra",
"address": "Largo do Castelo, Linhares, 6360 Celorico da Beira",
"coord": "40.541409, -7.462139",
"body": """\
Some castles are built on a rock. This one is built out of the rock, more or less.

Linhares da Beira, at the top of the village, by the castle walls. If you can, climb up beside the keep, the bigger of the two towers, and look out north over the Mondego valley.

The village is old. Its charter came from the first king of Portugal, Afonso Henriques, in 1169. The castle was already here under his son, Sancho the First, and in 1291 King Dinis gave it a thorough overhaul, which is largely what you see now. Have a look at how the walls follow the granite outcrop, about eight hundred and twenty metres up, swerving wherever the rock does, rather than marching in straight lines.

There are two towers: the keep, and a smaller one that, in the seventeenth century, was given a clock. A clock, on a castle. It's rather a nice detail. The soldiers had gone and the bell went on telling the village the time. Between them there are four gates and two cisterns, which, on a hilltop like this, mattered more than anything.

Linhares has been a national monument since 1922, and it's one of the Historic Villages of Portugal. What I like about it is how little has been done to it. No museum inside, no gift shop. Just granite, sky, and a very long view.

[beat]

On the way back down, find the Largo do Pelourinho, the little square with the pillory, the stone column where the town's justice was once done. Then wander the lanes below it. It's all granite, and nobody's in a hurry.
""",
"respell": {**COMMON, "Linhares da Beira": "leen yar ush da bay ra", "Linhares": "leen yar ush", "Mondego": "mon day go",
            "Afonso Henriques": "a fon so en ree kesh", "Sancho": "san shoo", "Dinis": "dee neesh",
            "Largo do Pelourinho": "largo doo peh lo ree nyoo"},
"sources": [
 ("Aldeias Históricas de Portugal, Linhares da Beira ('Vila de fundação medieval, com foral concedido em 1169 por D. Afonso Henriques'; castle 'reformado por D. Dinis em 1291'; existed under D. Sancho I; two towers, keep and clock tower; 4 gates and 2 cisterns; National Monument since 1922; about 820 m on a rocky knoll; Largo do Pelourinho)", "https://aldeiashistoricasdeportugal.com/aldeia/linhares-da-beira/"),
 ("Wikipedia (pt), Castelo de Linhares da Beira (rocky outcrop overlooking the Mondego valley; clock installed in the smaller tower in the 17th century; National Monument by decree of 17 June 1922)", "https://pt.wikipedia.org/wiki/Castelo_de_Linhares_da_Beira"),
 ("Nominatim/OSM: Castelo de Linhares, Largo do Castelo (40.541409, -7.462139)", "https://www.openstreetmap.org/search?query=Linhares%20da%20Beira%20castelo"),
],
"notes": "Wikipedia says D. Dinis led 'a campaign of works', the Historic Villages site says 'reformado' (renovated); the script says 'a thorough overhaul... largely what you see now', which is a slight stretch on the second half; soften if needed. 'No museum, no gift shop' should be checked on site. 'The soldiers had gone and the bell went on' is editorial colour, not sourced. Whether the keep can be climbed should be confirmed. The paragliding launch was not confirmed by any source and is left out. The pillory's description as where justice was done is general knowledge.",
},
{
"slug": "serra_20_praia_fluvial_loriga",
"title": "Praia Fluvial de Loriga",
"tts_title": "Pry ah floo vee al deh lor ee ga",
"subtitle": "The river beach in Loriga's glacial valley, Seia",
"address": "Praia Fluvial de Loriga, N231, 6270 Loriga, Seia",
"coord": "40.349734, -7.681793",
"body": """\
A beach, eight hundred metres up a mountain, with no sea for well over a hundred kilometres. Bring a towel, and be braced for the water.

Find a spot on the rocks beside the pools, facing upstream, towards the mountains. The water is coming down to you over granite boulders, in a run of small pools and little cascades, with the valley sides climbing steeply on either side. Downstream, behind you, it carries on towards the village of Loriga, about a kilometre away.

Have a look at the shape of the valley first. During the last Ice Age a glacier crept down from the high plateau above you, and the valley you're sitting in is what it scraped out. It's billed as the only river beach in Portugal in a glacial valley, and the traces of that ice are still there in the landscape, if you know to look.

Now the water. It rises high up in the Serra da Estrela and comes down the Ribeira de Loriga to reach you, which explains why it's so clear, and why it's so cold. It's good water, too. In two thousand and twenty-two it won a gold award from Quercus, the Portuguese environmental group, for its quality, and in two thousand and twenty-three a Blue Flag.

Then look at the slopes. They've been built up into terraces, stepped by hand so that a steep, rocky valley could be farmed. Add the granite houses and the peaks, and you can see why Loriga gets called the Portuguese Switzerland.

And here's the thing about this place. The beach itself has only been open since nineteen ninety-eight. Loriga is far older than that. Its name is said to come from lorica, the Roman word for a soldier's armour, and from the fifteenth century the village made its living from wool, with dozens of mills at its height. For most of that history, mountain water was something you worked with. Now people drive up the valley to lie down beside it.

[beat]

If you can, come back in winter. The mountains above are under snow, and the water comes down much harder over the falls. And if you've got the legs for it, the Garganta de Loriga trail heads up the valley from here, about nine kilometres of hard going, past the glacial lagoons on the plateau where all this water starts.
""",
"respell": {**COMMON, "Praia Fluvial de Loriga": "pry ah floo vee al deh lor ee ga", "Loriga": "lor ee ga", "Loriga's": "lor ee gaz",
            "Ribeira de Loriga": "ree bay ra deh lor ee ga", "Quercus": "kwer cuss", "lorica": "lor ee ka",
            "Garganta de Loriga": "gar gan ta deh lor ee ga"},
"sources": [
 ("Center of Portugal: Loriga river beach ('800 m-high'; 'the only river beach in Portugal situated in a glacial valley'; low-depth natural pools; crystal-clear but freezing water; facilities)", "https://centerofportugal.com/poi/loriga-river-beach"),
 ("Postal.pt, 2024 ('a única em Portugal situada num vale glaciário'; 'ainda conserva vestígios do seu passado'; water 'nasce nas alturas da Serra da Estrela e desce pela ribeira de Loriga'; 800 m; piscinas naturais e pequenas cascatas; Quercus gold award 2022; Bandeira Azul 2023; 7 Maravilhas finalist)", "https://postal.pt/nacional/conheca-a-praia-portuguesa-que-se-encontra-a-800-metros-de-altitude/"),
 ("Escapada Rural, 'Loriga, la Suiza portuguesa', 2023 (beach 'en funcionamiento desde 1998'; small pools among giant rocks about 1 km from the village; terraced slopes; name from Roman 'Lorica'; wool factories, craft since the 15th century; Garganta de Loriga route 9 km, hard, past the glacial valley and lagoons)", "https://www.escapadarural.com/blog/loriga-la-suiza-portuguesa/"),
 ("Time Out Portugal, 2019 ('no Vale glaciar de Loriga, cujos vestígios ainda hoje são visíveis'; water from a mountain spring; several pools; Blue Flag and Quercus gold; winter visit, snow and stronger waterfall)", "https://www.timeout.pt/lisboa/pt/atraccoes/praia-fluvial-de-loriga"),
],
"notes": "Visit Portugal and Vagamundos could not be read (bot check / empty page). 'Only river beach in Portugal in a glacial valley' is a tourism and press claim, not a geological one, so the script says 'billed as'. That the glacier came down from the plateau is general Serra da Estrela geology, not from these sources; no source gave U-shape or moraine detail, so the script points only to the valley's shape. 'Well over a hundred kilometres' to the sea is my estimate (the coast near Figueira da Foz is roughly 120 km away in a straight line); check it. The facing direction ('upstream, towards the mountains', village 'behind you' downstream) follows from the beach being about 1 km from and above the village; confirm on site. The Roman-name origin is a traditional derivation ('is said to'). 'Dozens of mills at its height' renders the source's 'dozens of wool factories'. The line contrasting working water with leisure is editorial, and makes no claim that the mills ran on this stream. The 7 Maravilhas finalist status is left out.",
},
]
