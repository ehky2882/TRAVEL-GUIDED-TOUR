#!/usr/bin/env python3
"""Build TTS-safe .txt and both .md versions from the *_clean.txt scripts.

TTS-safe rules (owner's standing preference): phonetic respelling only, lowercase
syllables with no caps-for-stress and no hyphens; no markup or brackets; [beat]
removed and replaced by a paragraph break; numbers already spelled out in the
clean text. Titles are respelled too. Exits 1 if any non-ASCII letter or a known
hard pattern survives, so nothing un-respelled can slip through.
"""
import glob, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "..", "scripts")

# Ordered: longer phrases first. Basque z/tz is respelled as s/ts, Spanish ñ as ny.
R = [
 ("Hotel de Londres y de Inglaterra", "Hotel deh Lon dress ee deh Ing lah teh rah"),
 ("Real Club Náutico de San Sebastián", "Ray al Club Now tee koh deh San Seh bass tee an"),
 ("Basílica de Santa María del Coro", "Bah see lee kah deh Santa Mah ree ah del Koh roh"),
 ("Catedral del Buen Pastor", "Kah teh dral del Bwen Pass tor"),
 ("Koldo Mitxelena Kulturunea", "Kol doh Mee cheh leh nah Kool too roo neh ah"),
 ("Aitor Lasa Gaztategia", "Eye tor Lah sah Gas tah teh ghee ah"),
 ("Andre Zigarrogileen plaza", "Andreh See gah roh ghee leh en plah sah"),
 ("Petritegi Sagardotegia", "Peh tree teh ghee Sah gar doh teh ghee ah"),
 ("Albaola Itsas Kultur Faktoria", "Al bah oh lah"),
 ("Itsas Kultur Faktoria", ""),
 ("La Cuchara de San Telmo", "Lah Koo chah rah deh San Tel moh"),
 ("Calle Treinta y Uno de Agosto", "Kah yeh Train tah ee Oo noh deh Ah goss toh"),
 ("Treinta y Uno de Agosto", "Train tah ee Oo noh deh Ah goss toh"),
 ("Paseo de la República Argentina", "Pah seh oh deh lah Reh poo blee kah Ar hen tee nah"),
 ("Paseo Ramón María Lili", "Pah seh oh Rah mon Mah ree ah Lee lee"),
 ("Avenida Alcalde Elósegui", "Ah veh nee dah Al kal deh Eh loh seh ghee"),
 ("Paseo de la Concha", "Pah seh oh deh lah Kon chah"),
 ("Puente de María Cristina", "Pwen teh deh Mah ree ah Kris tee nah"),
 ("Palacio de Miramar", "Pah lah thee oh deh Mee rah mar"),
 ("Teatro Victoria Eugenia", "Teh ah troh Victoria Eh oo heh nee ah"),
 ("Victoria Eugenia", "Victoria Eh oo heh nee ah"),
 ("Construcción vacía", "Kon strook thee on vah thee ah"),
 ("Peine del Viento", "Pay neh del Vee en toh"),
 ("Castillo de la Mota", "Kass tee yoh deh lah Moh tah"),
 ("Sagrado Corazón", "Sah grah doh Koh rah thon"),
 ("Peña del Ballenero", "Pen yah del Bah yeh neh roh"),
 ("Punta de la Plata", "Poon tah deh lah Plah tah"),
 ("Faro de la Plata", "Fah roh deh lah Plah tah"),
 ("Pasai Donibane", "Pah sigh Doh nee bah neh"),
 ("Pasai San Pedro", "Pah sigh San Peh droh"),
 ("Bodega Donostiarra", "Boh deh gah Doh noss tee ah rah"),
 ("Sakona Coffee Roasters", "Sah koh nah Coffee Roasters"),
 ("Loreak Mendian", "Loh reh ak Men dee an"),
 ("Casa Otaegui", "Kah sah Oh tah eh ghee"),
 ("Casa Ponsol", "Kah sah Pon sol"),
 ("Casa Urola", "Kah sah Oo roh lah"),
 ("Bar de Bares", "Bar deh Bah ress"),
 ("Bar Martínez", "Bar Mar tee neth"),
 ("Bar Nestor", "Bar Ness tor"),
 ("Antonio Bar", "An toh nee oh Bar"),
 ("La Viña", "Lah Veen yah"),
 ("Borda Berri", "Bor dah Beh ree"),
 ("Borda berri", "Bor dah beh ree"),
 ("Chillida Leku", "Chee yee dah Leh koo"),
 ("San Telmo Museoa", "San Tel moh Moo seh oh ah"),
 ("San Telmo", "San Tel moh"),
 ("Cristina Enea", "Kris tee nah Eh neh ah"),
 ("Monte Igueldo", "Mon teh Ee gel doh"),
 ("Monte Urgull", "Mon teh Oor gool"),
 ("Monte Ulía", "Mon teh Oo lee ah"),
 ("Santa María", "Santa Mah ree ah"),
 ("María Cristina", "Mah ree ah Kris tee nah"),
 ("San Sebastián", "San Seh bass tee an"),
 ("Juan Sebastián Elkano", "Hwan Seh bass tee an El kah noh"),
 ("Juan Mari Arzak", "Hwan Mah ree Ar sak"),
 ("Juan Mari", "Hwan Mah ree"),
 ("José María Arzak", "Hoh seh Mah ree ah Ar sak"),
 ("Escolástica Lete", "Ess koh lass tee kah Leh teh"),
 ("Paquita Arratibel", "Pah kee tah Ah rah tee bel"),
 ("Pedro Subijana", "Peh droh Soo bee hah nah"),
 ("Espazio Oteiza", "Ess pah see oh Oh tay ee sah"),
 ("Andoni Luis Aduriz", "An doh nee Loo eess Ah doo rees"),
 ("Ferran Adrià", "Feh ran Ad ree ah"),
 ("Aitor Arregui", "Eye tor Ah reh ghee"),
 ("Javier García", "Hah vee air Gar thee ah"),
 ("Santiago", "San tee ah goh"),
 ("Eladio Rivera", "Eh lah dee oh Ree veh rah"),
 ("Carmen Jiménez", "Kar men Hee meh neth"),
 ("Manolo Martínez", "Mah noh loh Mar tee neth"),
 ("Juliana Gil", "Hoo lee ah nah Heel"),
 ("José Ignacio", "Hoh seh Eeg nah thee oh"),
 ("Pablo Loureiro Rodil", "Pah bloh Loh oo ray roh Roh deel"),
 ("José Miguel de Barandiarán", "Hoh seh Mee ghel deh Bah ran dee ah ran"),
 ("Lucía Huezo", "Loo thee ah Weh thoh"),
 ("Alex Montiel", "Alex Mon tee el"),
 ("Bernardo Ponsol", "Bair nar doh Pon sol"),
 ("José Leclercq", "Hoh seh Leh klair"),
 ("Iñaki Leclercq", "Een yah kee Leh klair"),
 ("Emiliana Malcorra", "Eh mee lee ah nah Mal koh rah"),
 ("Agapito Goikoetxea", "Ah gah pee toh Goy koh eh cheh ah"),
 ("Antonio Cortázar", "An toh nee oh Kor tah thar"),
 ("José de Goicoa", "Hoh seh deh Goy koh ah"),
 ("Rafael Moneo", "Rah fah el Moh neh oh"),
 ("Arata Isozaki", "Ah rah tah Ee soh zah kee"),
 ("Nieto Sobejano", "Nee eh toh Soh beh hah noh"),
 ("Josep María Sert", "Joh sep Mah ree ah Sairt"),
 ("Eduardo Chillida", "Eh dwar doh Chee yee dah"),
 ("Luis Peña Ganchegui", "Loo eess Pen yah Gan cheh ghee"),
 ("Peña Ganchegui", "Pen yah Gan cheh ghee"),
 ("Jorge Oteiza", "Hor heh Oh tay ee sah"),
 ("José Manuel Aizpurúa", "Hoh seh Mahn wel Ice poo roo ah"),
 ("Joaquín Labayen", "Hwah keen Lah bah yen"),
 ("Selden Wornum", "Selden Wornum"),
 ("Joseba Elosegi", "Hoh seh bah Eh loh seh ghee"),
 ("Francisco de Urcola", "Fran thees koh deh Oor koh lah"),
 ("Miguel Induráin", "Mee ghel In doo rine"),
 ("Robert Grenier", "Robert Gren yay"),
 ("Selma Huxley", "Selma Huxley"),
 ("Charles Mewès", "Charles Meh vess"),
 ("Isabel the Second", "Isabel the Second"),
 ("Peña y Goñi", "Pen yah ee Gon yee"),
 ("Fermín Calbetón", "Fair meen Kal beh ton"),
 ("San Jerónimo", "San Heh roh nee moh"),
 ("Plaza Zuloaga", "Plah thah Soo loh ah gah"),
 ("Plaza Gipuzkoa", "Plah thah Ghee pooss koh ah"),
 ("Plaza Okendo", "Plah thah Oh ken doh"),
 ("Calle Mayor", "Kah yeh Mah yor"),
 ("Place Vendôme", "Plass Von dome"),
 ("Belle Époque", "Bell Ay pock"),
 ("São Paulo", "Sow Pow loh"),
 ("Opinionated About Dining", "Opinionated About Dining"),
 ("a la donostiarra", "ah lah doh noss tee ah rah"),
 ("Aquí se guisa", "Ah kee seh ghee sah"),
 ("el séptimo cielo", "el sep tee moh thee eh loh"),
 ("De Taffe, Bruxelles", "Deh Taff, Broo sell"),
 ("Red Bay", "Red Bay"),
 # single words
 ("Donostia", "Doh noss tee ah"), ("Urumea", "Oo roo meh ah"), ("Urgull", "Oor gool"),
 ("Igueldo", "Ee gel doh"), ("Ulía", "Oo lee ah"), ("Zurriola", "Soo ree oh lah"), ("Zurri", "Soo ree"),
 ("Kursaal", "Koor sahl"), ("Gros", "Gross"), ("Egia", "Eh ghee ah"), ("Amara", "Ah mah rah"),
 ("Miramón", "Mee rah mon"), ("Miracruz", "Mee rah krooth"), ("Miramar", "Mee rah mar"),
 ("Ondarreta", "On dah reh tah"), ("Concha", "Kon chah"), ("Santa Clara", "Santa Klah rah"),
 ("Gipuzkoa", "Ghee pooss koh ah"), ("Getaria", "Geh tah ree ah"), ("Herrerieta", "Eh reh ree eh tah"),
 ("Astigarraga", "Ass tee gah rah gah"), ("Errenteria", "Eh ren teh ree ah"), ("Hernani", "Air nah nee"),
 ("Zarautz", "Sah rowts"), ("Bergara", "Bair gah rah"), ("Pasaia", "Pah sigh ah"), ("Labrador", "Labrador"),
 ("Zabalaga", "Sah bah lah gah"), ("Errezil", "Eh reh theel"), ("Idiazabal", "Ee dee ah sah bal"),
 ("Garibay", "Gah ree bye"), ("Narrika", "Nah ree kah"), ("Aldamar", "Al dah mar"), ("Arroka", "Ah roh kah"),
 ("Urdaneta", "Oor dah neh tah"), ("Zubieta", "Soo bee eh tah"), ("Pescadería", "Pess kah deh ree ah"),
 ("Arrandegi", "Ah ran deh ghee"), ("Avenida", "Ah veh nee dah"), ("Paseo Nuevo", "Pah seh oh Nweh voh"),
 ("Paseo", "Pah seh oh"), ("Parte Vieja", "Par teh Vee eh hah"), ("centro", "then troh"),
 ("Bretxa", "Breh chah"), ("Tabakalera", "Tah bah kah leh rah"), ("Akelarre", "Ah keh lah reh"),
 ("Arzak", "Ar sak"), ("Mugaritz", "Moo gah reets"), ("Elkano", "El kah noh"), ("Sakona", "Sah koh nah"),
 ("Petritegi", "Peh tree teh ghee"), ("Txepetxa", "Cheh peh chah"), ("Ganbara", "Gan bah rah"),
 ("Kaxilda", "Kah sheel dah"), ("Otaegui", "Oh tah eh ghee"), ("Malcorra", "Mal koh rah"),
 ("Ponsol", "Pon sol"), ("Urola", "Oo roh lah"), ("Nestor", "Ness tor"), ("Lapiko", "Lah pee koh"),
 ("Maixux", "My shoosh"), ("Agapito", "Ah gah pee toh"), ("Urbistondo", "Oor bee ston doh"),
 ("Balda", "Bal dah"), ("Mateu", "Mah teh oo"), ("Hotel Inglés", "Hotel Een gless"), ("Otaño", "Oh tahn yoh"),
 ("Jokin", "Hoh keen"), ("Nagore", "Nah goh reh"), ("Amaia", "Ah my ah"), ("Montiel", "Mon tee el"),
 ("Subijana", "Soo bee hah nah"), ("Aduriz", "Ah doo rees"), ("Chillida", "Chee yee dah"),
 ("Oteiza", "Oh tay ee sah"), ("Moneo", "Moh neh oh"), ("Mewès", "Meh vess"), ("Aizpurúa", "Ice poo roo ah"),
 ("Elosegi", "Eh loh seh ghee"), ("Urcola", "Oor koh lah"), ("Induráin", "In doo rine"),
 ("Barandiarán", "Bah ran dee ah ran"), ("Mitxelena", "Mee cheh leh nah"), ("Koldo", "Kol doh"),
 ("Sert", "Sairt"), ("Wornum", "Wornum"), ("Mandas", "Man dass"), ("Enea", "Eh neh ah"),
 ("Albaola", "Al bah oh lah"), ("Sagrado", "Sah grah doh"), ("Torreón", "Toh reh on"),
 ("Peironcely", "Pay ron theh lee"),
 ("pintxos", "peen chohs"), ("pintxo", "peen choh"), ("txuleta", "choo leh tah"), ("txakoli", "chah koh lee"),
 ("txotx", "chotch"), ("txangurro", "chan goo roh"), ("kokotxas", "koh koh chass"), ("pantxineta", "pan chee neh tah"),
 ("Latxa", "Lah chah"), ("caseras", "kah seh rass"), ("ultramarinos", "ool trah mah ree nohs"),
 ("ikurriña", "ee koo reen yah"), ("bodega", "boh deh gah"), ("guindilla", "gheen dee yah"),
 ("ganbara", "gan bah rah"), ("cuchara", "koo chah rah"), ("plateros", "plah teh rohs"),
 ("Plateresque", "Plat eh resk"), ("neo-Plateresque", "neo Plat eh resk"),
 ("Gernika", "Ghair nee kah"), ("Marcona", "Mar koh nah"), ("Caracas", "Kah rah kass"),
 ("Bodega", "Boh deh gah"), ("Espazio", "Ess pah see oh"), ("Gaztategia", "Gas tah teh ghee ah"),
 ("Kulturunea", "Kool too roo neh ah"), ("Museoa", "Moo seh oh ah"), ("Sagardotegia", "Sah gar doh teh ghee ah"),
 ("Calle", "Kah yeh"), ("aquí", "ah kee"), ("Andre", "Andreh"),
 ("Real", "Ray al"), ("Náutico", "Now tee koh"),
 ("Plaza", "Plah thah"), ("Jerónimo", "Heh roh nee moh"),
 ("María", "Mah ree ah"), ("José", "Hoh seh"), ("Martínez", "Mar tee neth"),
 ("Pedro", "Peh droh"), ("San Martín", "San Mar teen"), ("San Bartolomé", "San Bar toh loh meh"),
 ("Haritz", "Hah reets"), ("VAUMM", "Vowm"), ("Aitor Lasa", "Eye tor Lah sah"), ("Aitor", "Eye tor"), ("La Cuchara", "Lah Koo chah rah"),
 ("El Bulli", "El Boo yee"), ("Mies van der Rohe", "Mees van der Roh eh"), ("La Plata", "Lah Plah tah"), ("Antonio", "An toh nee oh"),
 ("Guipuzcoan", "Ghee pooth koh an"), ("Thyssen", "Tiss en"), ("completo", "kom pleh toh"), ("Gran Kursaal", "Gran Koor sahl"), ("muga", "moo gah"), ("Elena", "Eh leh nah"),
 ("Peña", "Pen yah"), ("café", "cafe"), ("cafés", "cafes"),
]
R.sort(key=lambda p: -len(p[0]))

def respell(t):
    # protect replaced spans with placeholders so shorter keys don't re-hit them
    keep = []
    def sub(m, rep):
        keep.append(rep); return f"\x00{len(keep)-1}\x00"
    for a, b in R:
        pat = re.compile(r"(?<![\w\x00])" + re.escape(a) + r"(?![\w])")
        t = pat.sub(lambda m, b=b: sub(m, b), t)
    t = re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m.group(1))], t)
    return t

def tts(text):
    text = text.replace("[beat]\n\n", "").replace("\n[beat]", "").replace("[beat]", "")
    text = respell(text)
    text = re.sub(r"(?<=\w)-(?=\w)", " ", text)      # no hyphens
    text = text.replace("—", ", ").replace("–", ", ")
    text = re.sub(r"[\[\]{}<>*_#`]", "", text)         # no markup/brackets
    text = re.sub(r" {2,}", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    return text

bad = []
for clean in sorted(glob.glob(os.path.join(SCRIPTS, "*_clean.txt"))):
    stem = clean[:-len("_clean.txt")]
    src = open(clean, encoding="utf-8").read().strip() + "\n"
    out = tts(src)
    open(stem + "_tts-safe.txt", "w", encoding="utf-8").write(out)
    for path, body in ((stem + "_clean.md", src), (stem + "_tts-safe.md", out)):
        title, rest = body.split("\n", 1)
        open(path, "w", encoding="utf-8").write(f"# {title}\n{rest}")
    leftovers = sorted(set(re.findall(r"\w*[^\x00-\x7f]\w*", out)))
    hard = sorted(set(re.findall(r"\b\w*(?:tx|tz|ñ|\bx\w+)\w*\b", out, flags=re.I)) - {"Ritz"})
    if leftovers or hard or re.search(r"\b[A-Z]{2,}\b", out) or "[beat]" in out or re.search(r"\d", out):
        bad.append((os.path.basename(clean), leftovers, hard))
for b in bad: print("CHECK", b)
print(f"{len(glob.glob(os.path.join(SCRIPTS,'*_clean.txt')))} scripts; {len(bad)} flagged")
sys.exit(1 if bad else 0)
