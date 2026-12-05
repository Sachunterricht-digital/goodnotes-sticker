"""Kategorien, Titel und Stichwörter der Sticker-Galerie. bauen.py liest diese Datei."""

# (Ordner, Titel, Gruppe in der Leiste). Leere Ordner erscheinen nicht.
KATEGORIEN = [
 ('winter', 'Winter', 'Jahreszeiten'), ('fruehling', 'Frühling', 'Jahreszeiten'), ('sommer', 'Sommer', 'Jahreszeiten'), ('herbst', 'Herbst', 'Jahreszeiten'),
 ('mathe', 'Mathe', 'Fächer'), ('deutsch', 'Deutsch', 'Fächer'), ('sachunterricht', 'Sachunterricht', 'Fächer'), ('ethik', 'Ethik', 'Fächer'),
 ('religion', 'Religion', 'Fächer'), ('kunst', 'Kunst', 'Fächer'), ('musik', 'Musik', 'Fächer'), ('sport', 'Sport', 'Fächer'),
 ('allgemein', 'Allgemein', 'Mehr'), ('schmuck', 'Schmuckelemente', 'Mehr'), ('design', 'Designelemente', 'Mehr')]

# Motive, die zusätzlich in einem weiteren Reiter erscheinen (Ordner/Name ohne Nummer)
ZUSATZ = {
 'mathe': ['allgemein/rechnen', 'allgemein/messen', 'allgemein/wuerfeln', 'allgemein/uhr'] + [f'allgemein/zahl-{i}' for i in range(1, 11)],
 'deutsch': ['allgemein/lesen', 'allgemein/schreiben', 'allgemein/sprechen', 'allgemein/hoeren', 'allgemein/unterstreichen', 'allgemein/markieren',
             'allgemein/einkreisen', 'allgemein/buchstabe-a', 'allgemein/buchstabe-b', 'allgemein/buchstabe-c', 'allgemein/buchstabe-d', 'allgemein/buch', 'allgemein/heft'],
 'sachunterricht': ['allgemein/lupe', 'allgemein/ansehen', 'allgemein/idee', 'allgemein/uhr', 'allgemein/sanduhr', 'allgemein/kalender', 'allgemein/ampel'],
 'ethik': ['allgemein/nachdenken', 'allgemein/frage', 'allgemein/partnerarbeit', 'allgemein/gruppenarbeit', 'allgemein/sprechen', 'allgemein/hoeren',
           'allgemein/smiley-gut', 'allgemein/smiley-mittel', 'allgemein/smiley-schlecht', 'allgemein/stopp'],
 'religion': ['ethik/taube', 'ethik/herz', 'ethik/herz-in-haenden', 'winter/engel', 'winter/stern', 'winter/adventskranz'],
 'kunst': ['allgemein/malen', 'allgemein/schneiden', 'allgemein/kleben', 'allgemein/radieren', 'allgemein/messen', 'allgemein/markieren'],
 'sport': ['allgemein/medaille', 'allgemein/pokal', 'allgemein/applaus', 'allgemein/sanduhr', 'sachunterricht/fahrrad'],
 'musik': ['allgemein/singen', 'allgemein/hoeren', 'allgemein/lautstaerke', 'allgemein/applaus', 'allgemein/leise', 'deutsch/mikrofon'],
}

# Zwischenüberschriften: erste Bildnummer der Gruppe
GRUPPEN = {'winter': {90: 'Bilder mit Rahmen'}, 'sommer': {41: 'Bilder mit Hintergrund'},
           'allgemein': {1: 'Arbeitsaufträge', 19: 'Sozialform und Lautstärke', 28: 'Zahlen und Ordnung', 46: 'Signale', 55: 'Rückmeldung', 64: 'Organisation'}}

# Feste Abschnitte eines Reiters: (Überschrift, Motive als Ordner/Name). Fehlende Motive werden übersprungen,
# alles Übrige des Reiters landet unter "Weiteres". Ansage Thomas 05.12.2026: Sachunterricht in Themen, je um die 10.
ABSCHNITTE = {'sachunterricht': [
 ('Natur', ['sachunterricht/' + n for n in 'baum blatt keimling wetter wassertropfen giesskanne blume sonnenblume tanne berg teich mond lagerfeuer steine wolke'.split()]),
 ('Tiere', ['sachunterricht/' + n for n in 'schmetterling vogel marienkaefer katze hund goldfisch frosch schnecke eichhoernchen kuh pferd eule'.split()]),
 ('Familie', ['sachunterricht/' + n for n in 'familie grosseltern baby eltern-kind wohnhaus stammbaum esstisch bett geburtstagskuchen'.split()]),
 ('Essen', ['sachunterricht/' + n for n in 'brot kaese karotte banane milch ei teller tomate brotdose'.split()] + ['allgemein/pause']),
 ('Medien', ['sachunterricht/' + n for n in 'smartphone laptop fernseher radio fotoapparat controller wlan abspielen email'.split()] + ['allgemein/tablet', 'deutsch/zeitung', 'musik/kopfhoerer']),
 ('Technik', ['sachunterricht/' + n for n in 'magnet batterie thermometer fahrrad zahnraeder hammer schraubenzieher schraubenschluessel stecker roboter windrad taschenlampe spielzeugauto'.split()]),
]}

# Name: (Titel, Stichwörter für die Suche)
META = {
 # Winter
 'weihnachtsmann': ('Weihnachtsmann', 'nikolaus santa weihnachten'), 'kugel': ('Christbaumkugel', 'weihnachten baumschmuck'),
 'tannenbaum': ('Tannenbaum', 'christbaum weihnachtsbaum weihnachten baum'), 'adventskranz': ('Adventskranz', 'advent kerzen weihnachten'),
 'stern': ('Stern', 'weihnachten himmel gold'), 'geschenk': ('Geschenk', 'paket schleife weihnachten geburtstag'),
 'kerze': ('Kerze', 'licht flamme advent'), 'zuckerstange': ('Zuckerstange', 'weihnachten süßigkeit'),
 'schneeflocke': ('Schneeflocke', 'schnee winter kalt'), 'glocke': ('Glocke', 'läuten weihnachten kirche'),
 'muetze': ('Nikolausmütze', 'mütze weihnachten nikolaus'), 'rentier': ('Rentier', 'rudolph tier weihnachten'),
 'schneemann': ('Schneemann', 'schnee winter'), 'lebkuchenmann': ('Lebkuchenmann', 'plätzchen backen weihnachten'),
 'engel': ('Engel', 'weihnachten himmel'), 'strumpf': ('Weihnachtsstrumpf', 'socke nikolaus weihnachten'),
 'stechpalme': ('Stechpalme', 'ilex beeren weihnachten pflanze'), 'kakao': ('Tasse Kakao', 'trinken warm winter tasse'),
 'schlitten': ('Schlitten', 'rodeln schnee winter'),
 'elemente-kugeln': ('Kugeln am Zweig', 'bild mit rahmen mehrere motive christbaumkugel weihnachten zuschneiden'),
 'elemente-baum': ('Baum mit Geschenken', 'bild mit rahmen mehrere motive tannenbaum weihnachten zuschneiden'),
 'elemente-schnee': ('Schneemann und Rentier', 'bild mit rahmen mehrere motive schlitten winter zuschneiden'),
 'elemente-advent': ('Lebkuchenhaus und Plätzchen', 'bild mit rahmen mehrere motive kerze kakao advent zuschneiden'),
 # Sommer (altes Material, mit Hintergrund)
 'palme': ('Palme', 'sommer urlaub strand'), 'walflosse': ('Walflosse', 'sommer meer wal'), 'limonade': ('Limonade', 'sommer trinken glas'),
 'sonnenbrille': ('Sonnenbrille', 'sommer brille sonne'), 'muschel': ('Muschel', 'sommer meer strand'), 'schwimmring': ('Schwimmring', 'sommer schwimmen baden reifen'),
 'sonnenhut': ('Sonnenhut', 'sommer hut'), 'welle': ('Welle', 'sommer meer wasser'), 'sonne': ('Sonne', 'sommer wetter warm'),
 'melone': ('Melone', 'sommer obst wassermelone'), 'zitrone': ('Zitrone', 'sommer obst'), 'blatt': ('Blatt', 'pflanze natur'),
 'wasserball': ('Wasserball', 'sommer strand ball spielen'), 'kokosnuss': ('Kokosnuss', 'sommer urlaub'), 'surfbrett': ('Surfbrett', 'sommer meer sport'),
 'bademode': ('Badesachen', 'sommer schwimmen baden'), 'saft': ('Saft', 'sommer trinken orange'), 'palmen': ('Palmeninsel', 'sommer urlaub insel'),
 'kamera': ('Kamera', 'foto urlaub sommer'), 'eis': ('Eis', 'sommer eiswaffel süß'),
 # Mathe
 'geodreieck': ('Geodreieck', 'zeichnen winkel messen geometrie lineal'), 'zirkel': ('Zirkel', 'kreis zeichnen geometrie'),
 'abakus': ('Rechenrahmen', 'abakus rechnen zählen perlen'), 'zahlenstrahl': ('Zahlenstrahl', 'rechnen zählen sprung plus'),
 'muenzen': ('Münzen', 'geld euro cent rechnen'), 'waage': ('Waage', 'wiegen gewicht gleich'), 'formen': ('Formen', 'kreis dreieck quadrat geometrie'),
 'massband': ('Maßband', 'messen länge meter zentimeter'), 'bruch': ('Viertel', 'bruch kreis teilen bruchteil'),
 # Deutsch
 'abc': ('ABC', 'alphabet buchstaben würfel'), 'fueller': ('Füller', 'schreiben stift füllfederhalter'), 'feder': ('Feder und Tinte', 'schreiben tintenfass märchen'),
 'brief': ('Brief', 'umschlag post schreiben'), 'brille': ('Lesebrille', 'lesen brille'), 'buecher': ('Bücherstapel', 'bücher lesen bibliothek'),
 'zeitung': ('Zeitung', 'lesen nachrichten sachtext'), 'schriftrolle': ('Schriftrolle', 'urkunde text gedicht'), 'mikrofon': ('Mikrofon', 'vortragen sprechen präsentieren singen'),
 # Sachunterricht
 'globus': ('Globus', 'erde welt länder kontinente'), 'keimling': ('Keimling', 'pflanze wachsen topf'), 'wetter': ('Wetter', 'sonne wolke'),
 'wassertropfen': ('Wassertropfen', 'wasser tropfen regen'), 'schmetterling': ('Schmetterling', 'insekt tier wiese'), 'magnet': ('Magnet', 'magnetismus versuch'),
 'thermometer': ('Thermometer', 'temperatur wetter messen'), 'fahrrad': ('Fahrrad', 'rad verkehr radfahren'), 'kompass': ('Kompass', 'himmelsrichtung norden karte'),
 'baum': ('Baum', 'laubbaum wald natur'), 'vogel': ('Vogel', 'tier singvogel'), 'marienkaefer': ('Marienkäfer', 'käfer insekt tier'),
 'batterie': ('Batterie', 'strom stromkreis energie'), 'landkarte': ('Landkarte', 'karte ort plan'), 'zahn': ('Zahn', 'zähne körper gesundheit'),
 'erste-hilfe': ('Erste Hilfe', 'verbandskasten helfen unfall'), 'giesskanne': ('Gießkanne', 'gießen pflanze garten'),
 # Ethik
 'herz': ('Herz', 'liebe gefühl mögen'), 'haendedruck': ('Händedruck', 'hände einigung freundschaft vertragen'), 'taube': ('Friedenstaube', 'frieden vogel'),
 'dialog': ('Gespräch', 'sprechblasen dialog reden'), 'regenbogen': ('Regenbogen', 'bunt vielfalt wetter'), 'puzzle': ('Puzzleteile', 'zusammen passen team'),
 'herz-in-haenden': ('Herz in Händen', 'helfen fürsorge geben'), 'pflaster': ('Pflaster', 'trösten helfen wunde'), 'zusammenhalt': ('Zusammenhalt', 'hände team gemeinschaft'),
 # Religion
 'kreuz': ('Kreuz', 'christentum kirche'), 'bibel': ('Bibel', 'buch christentum'), 'kirche': ('Kirche', 'gotteshaus christentum'),
 'fisch': ('Fisch-Symbol', 'christentum zeichen'), 'kelch-brot': ('Kelch und Brot', 'abendmahl kommunion'), 'beten': ('Betende Hände', 'gebet beten'),
 'davidstern': ('Davidstern', 'judentum stern'), 'halbmond': ('Halbmond mit Stern', 'islam mond'), 'arche': ('Arche', 'noah schiff regenbogen'),
 'buch-offen': ('Offenes Buch', 'bibel lesen heilige schrift'), 'schaf': ('Schaf', 'lamm hirte tier'), 'aehre-trauben': ('Ähre und Trauben', 'brot wein erntedank'),
 'leuchter': ('Menora', 'leuchter judentum kerzen'), 'moschee': ('Moschee', 'islam gotteshaus'), 'krone': ('Krone', 'könig sternsinger'),
 'palmzweig': ('Palmzweig', 'palmsonntag ostern zweig'),
 # Kunst
 'palette': ('Farbpalette', 'malen farben'), 'malkasten': ('Malkasten', 'wasserfarben farbkasten malen'), 'wasserglas': ('Wasserglas mit Pinsel', 'malen pinsel wasser'),
 'buntstifte': ('Buntstifte', 'stifte malen zeichnen'), 'wachsmalkreiden': ('Wachsmalkreiden', 'stifte malen kreide'), 'staffelei': ('Staffelei', 'leinwand malen bild'),
 'farbtube': ('Farbtube', 'farbe malen'), 'bilderrahmen': ('Bilderrahmen', 'rahmen bild ausstellung'), 'farbkleckse': ('Farbkleckse', 'farben klecks mischen'),
 # Musik
 'violinschluessel': ('Violinschlüssel', 'noten notenschlüssel'), 'trommel': ('Trommel', 'rhythmus schlagen instrument'), 'gitarre': ('Gitarre', 'instrument saiten'),
 'blockfloete': ('Blockflöte', 'flöte instrument'), 'glockenspiel': ('Glockenspiel', 'xylophon instrument schlägel'), 'triangel': ('Triangel', 'instrument rhythmus'),
 'klavier': ('Klavier', 'tasten keyboard instrument'), 'rasseln': ('Rasseln', 'maracas rhythmus instrument'), 'kopfhoerer': ('Kopfhörer', 'hören musik'),
 # Allgemein
 'lesen': ('Lesen', 'buch arbeitsauftrag'), 'schreiben': ('Schreiben', 'stift bleistift arbeitsauftrag'), 'hoeren': ('Hören', 'ohr zuhören arbeitsauftrag'),
 'sprechen': ('Sprechen', 'sprechblase erzählen arbeitsauftrag'), 'malen': ('Malen', 'pinsel farbe arbeitsauftrag'), 'schneiden': ('Ausschneiden', 'schere arbeitsauftrag'),
 'kleben': ('Kleben', 'kleber klebestift arbeitsauftrag'), 'ankreuzen': ('Ankreuzen', 'kreuz kästchen arbeitsauftrag'), 'verbinden': ('Verbinden', 'linie zuordnen arbeitsauftrag'),
 'einkreisen': ('Einkreisen', 'kreis markieren arbeitsauftrag'), 'unterstreichen': ('Unterstreichen', 'linie text arbeitsauftrag'), 'markieren': ('Markieren', 'textmarker hervorheben arbeitsauftrag'),
 'ansehen': ('Ansehen', 'auge schauen beobachten'), 'radieren': ('Radieren', 'radiergummi verbessern'), 'messen': ('Messen', 'lineal länge zeichnen'),
 'rechnen': ('Rechnen', 'plus minus mal geteilt'), 'wuerfeln': ('Würfeln', 'würfel spielen zufall'), 'singen': ('Singen', 'note musik lied'),
 'einzelarbeit': ('Einzelarbeit', 'allein sozialform kind'), 'partnerarbeit': ('Partnerarbeit', 'zu zweit sozialform kinder'), 'gruppenarbeit': ('Gruppenarbeit', 'gruppe team sozialform kinder'),
 'sitzkreis': ('Sitzkreis', 'kreis stuhlkreis sozialform'), 'leise': ('Leise', 'still stillarbeit ruhe psst'), 'fluestern': ('Flüstern', 'leise sprechen lautstärke'),
 'melden': ('Melden', 'hand aufzeigen'), 'lautstaerke': ('Lautstärke', 'laut lautsprecher'), 'tafel': ('Tafel', 'plenum klasse'),
 'zahl-10': ('Zahl 10', 'nummer zehn'), 'buchstabe-a': ('Buchstabe a', 'aufgabe a'), 'buchstabe-b': ('Buchstabe b', 'aufgabe b'),
 'buchstabe-c': ('Buchstabe c', 'aufgabe c'), 'buchstabe-d': ('Buchstabe d', 'aufgabe d'), 'haken': ('Haken', 'erledigt richtig fertig'),
 'stern-1': ('Ein Stern', 'niveau leicht stufe'), 'stern-2': ('Zwei Sterne', 'niveau mittel stufe'), 'stern-3': ('Drei Sterne', 'niveau schwer stufe'),
 'achtung': ('Achtung', 'ausrufezeichen wichtig warnung'), 'frage': ('Frage', 'fragezeichen'), 'idee': ('Idee', 'glühbirne tipp einfall'),
 'merke': ('Merke', 'pinnnadel reißzwecke merksatz'), 'nachdenken': ('Nachdenken', 'denkblase überlegen'), 'lupe': ('Lupe', 'forschen untersuchen genau'),
 'stopp': ('Stopp', 'halt hand'), 'ziel': ('Ziel', 'zielscheibe lernziel'), 'schluessel': ('Schlüssel', 'lösung'),
 'smiley-gut': ('Smiley fröhlich', 'rückmeldung gut grün gefühl'), 'smiley-mittel': ('Smiley neutral', 'rückmeldung mittel gelb gefühl'), 'smiley-schlecht': ('Smiley traurig', 'rückmeldung schlecht rot gefühl'),
 'daumen-hoch': ('Daumen hoch', 'gut super rückmeldung'), 'daumen-runter': ('Daumen runter', 'schlecht rückmeldung'), 'ampel': ('Ampel', 'rot gelb grün verkehr rückmeldung'),
 'medaille': ('Medaille', 'geschafft lob sieger'), 'pokal': ('Pokal', 'geschafft lob sieger'), 'applaus': ('Applaus', 'klatschen lob'),
 'hausaufgabe': ('Hausaufgabe', 'haus zuhause'), 'uhr': ('Uhr', 'zeit uhrzeit'), 'sanduhr': ('Sanduhr', 'zeit warten timer'),
 'heft': ('Heft', 'schulheft schreiben'), 'buch': ('Buch', 'lesen schulbuch'), 'tablet': ('Tablet', 'ipad digital stift'),
 'schultasche': ('Schultasche', 'ranzen rucksack'), 'kalender': ('Kalender', 'datum termin tag'), 'pause': ('Pause', 'apfel brotzeit essen'),
 # Schmuckelemente
 'banner-weihnachten': ('Banner Weihnachten', 'überschrift band'), 'banner-leer': ('Banner leer', 'überschrift band'), 'schmuck': ('Schmuckelement', 'linie trenner verzierung'),
 'briefumschlag': ('Briefumschlag', 'brief post'), 'doodles-sprechblasen-pfeile': ('Sprechblase oder Pfeil', 'doodle pfeil sprechblase'),
 'idee-gluehbirne': ('Glühbirne', 'idee tipp'), 'lesezeichen-banner': ('Lesezeichen', 'banner'), 'notizblock-rahmen': ('Notizblock', 'rahmen notiz'),
 'planner-todo-banner': ('To-do-Banner', 'planer liste notiz'), 'planner-wochentage-monate': ('Wochentage und Monate', 'planer kalender'),
 # Designelemente
 'kreis': ('Kreis', 'bildanker fläche rund bühne'), 'halbkreis': ('Halbkreis', 'bildanker fläche bühne'), 'klecks': ('Klecks', 'bildanker fläche weich'),
 'bogen': ('Bogen', 'bildanker fläche tor'), 'balken': ('Balken', 'titelbalken überschrift band'), 'karte': ('Karte', 'fläche kasten rechteck'),
 'ecke': ('Ecke', 'viertelkreis fläche'), 'ring': ('Ring', 'kreis rahmen'), 'punkte': ('Punkte', 'raster muster'),
 'verlauf-kreis': ('Verlauf rund', 'farbverlauf weich'), 'verlauf-band': ('Verlauf Band', 'farbverlauf weich'),
}
# Vorgemerkt für die noch offenen Gemini-Bögen (werkzeug/offen.txt)
META.update({
 # Sport
 'fussball': ('Fußball', 'ball spielen sport'), 'basketball': ('Basketball', 'ball korb sport'), 'springseil': ('Springseil', 'seil springen seilspringen'),
 'turnschuhe': ('Turnschuhe', 'schuhe sportschuhe'), 'pfeife': ('Pfeife', 'trillerpfeife schiedsrichter signal'), 'stoppuhr': ('Stoppuhr', 'zeit messen uhr'),
 'reifen': ('Reifen', 'hula hoop gymnastik'), 'federball': ('Federball', 'badminton schläger'), 'trinkflasche': ('Trinkflasche', 'trinken flasche wasser'),
 'schwimmbrille': ('Schwimmbrille', 'schwimmen brille'), 'huetchen': ('Hütchen', 'kegel markierung parcours'), 'sporttasche': ('Sporttasche', 'turnbeutel tasche'),
 'tischtennis': ('Tischtennis', 'schläger ball'), 'trikot': ('Trikot', 'sportkleidung shirt'), 'turnmatte': ('Turnmatte', 'matte turnen'),
 'tor': ('Tor', 'fußball netz'), 'frisbee': ('Frisbee', 'wurfscheibe werfen'), 'fahrradhelm': ('Fahrradhelm', 'helm rad sicherheit'),
 # Sachunterricht: Natur, Tiere, Familie, Essen, Medien, Technik
 'blume': ('Blume', 'blüte wiese pflanze'), 'sonnenblume': ('Sonnenblume', 'blume pflanze sommer'), 'tanne': ('Tanne', 'nadelbaum wald baum'),
 'berg': ('Berg', 'gebirge alpen gipfel'), 'teich': ('Teich', 'wasser see schilf'), 'mond': ('Mond und Sterne', 'nacht himmel'),
 'lagerfeuer': ('Lagerfeuer', 'feuer flamme'), 'steine': ('Steine', 'stein gestein'), 'wolke': ('Wolke', 'wetter himmel'),
 'katze': ('Katze', 'haustier tier'), 'hund': ('Hund', 'haustier tier'), 'goldfisch': ('Fisch', 'haustier tier wasser'), 'frosch': ('Frosch', 'tier teich amphibie'),
 'schnecke': ('Schnecke', 'tier garten'), 'eichhoernchen': ('Eichhörnchen', 'tier wald'), 'kuh': ('Kuh', 'tier bauernhof'), 'pferd': ('Pferd', 'tier bauernhof'),
 'eule': ('Eule', 'vogel tier wald nacht'),
 'familie': ('Familie', 'eltern kinder zusammenleben'), 'grosseltern': ('Großeltern', 'oma opa familie'), 'baby': ('Baby', 'kind familie geschwister'),
 'eltern-kind': ('Eltern und Kind', 'mutter vater familie hand'), 'wohnhaus': ('Wohnhaus', 'haus zuhause wohnen'), 'stammbaum': ('Stammbaum', 'familie verwandte'),
 'esstisch': ('Esstisch', 'tisch stühle essen familie'), 'bett': ('Bett', 'schlafen zimmer'), 'geburtstagskuchen': ('Geburtstagskuchen', 'kuchen feier geburtstag'),
 'brot': ('Brot', 'essen getreide frühstück'), 'kaese': ('Käse', 'essen milchprodukt'), 'karotte': ('Karotte', 'möhre gemüse essen'), 'banane': ('Banane', 'obst essen'),
 'milch': ('Milch', 'trinken glas'), 'ei': ('Ei', 'essen frühstück'), 'teller': ('Teller mit Besteck', 'essen mahlzeit gabel messer'), 'tomate': ('Tomate', 'gemüse essen'),
 'brotdose': ('Brotdose', 'pausenbrot pause frühstück'),
 'smartphone': ('Smartphone', 'handy telefon medien'), 'laptop': ('Laptop', 'computer medien'), 'fernseher': ('Fernseher', 'tv medien'), 'radio': ('Radio', 'hören medien'),
 'fotoapparat': ('Fotoapparat', 'kamera foto medien'), 'controller': ('Spielcontroller', 'spielen konsole medien'), 'wlan': ('WLAN', 'internet funk netz'),
 'abspielen': ('Abspielen', 'video play film'), 'email': ('E-Mail', 'nachricht post internet'),
 'zahnraeder': ('Zahnräder', 'getriebe technik'), 'hammer': ('Hammer', 'werkzeug bauen'), 'schraubenzieher': ('Schraubenzieher', 'werkzeug schraube'),
 'schraubenschluessel': ('Schraubenschlüssel', 'werkzeug'), 'stecker': ('Stecker', 'strom steckdose'), 'roboter': ('Roboter', 'technik programmieren'),
 'windrad': ('Windrad', 'energie wind strom'), 'taschenlampe': ('Taschenlampe', 'licht strom'), 'spielzeugauto': ('Spielzeugauto', 'auto fahrzeug rad'),
 # Kunst und Musik, zweite Bögen
 'farbroller': ('Farbroller', 'walze malen'), 'farbkreis': ('Farbkreis', 'farben mischen'), 'origami': ('Origami', 'falten papier kranich'), 'wolle': ('Wolle', 'garn stricken textil'),
 'klebeband': ('Klebeband', 'kleben tesa'), 'spitzer': ('Spitzer', 'anspitzen stift'), 'zeichenblock': ('Zeichenblock', 'block papier zeichnen'), 'tonvase': ('Tonvase', 'ton töpfern vase'),
 'stempel': ('Stempel', 'drucken stempelkissen'),
 'trompete': ('Trompete', 'instrument blasen'), 'geige': ('Geige', 'violine instrument streichen'), 'tamburin': ('Tamburin', 'schellen instrument rhythmus'),
 'metronom': ('Metronom', 'takt tempo'), 'notenstaender': ('Notenständer', 'noten ständer'), 'becken': ('Becken', 'instrument schlagen'),
 'klanghoelzer': ('Klanghölzer', 'claves rhythmus instrument'), 'schellen': ('Schellen', 'glöckchen rhythmus instrument'), 'notenzeile': ('Notenzeile', 'noten linien melodie'),
 # Jahreszeiten
 'rakete': ('Rakete', 'silvester neujahr feuerwerk'), 'handschuhe': ('Handschuhe', 'fäustlinge winter kalt'), 'wollmuetze': ('Wollmütze', 'mütze winter kalt'),
 'schlittschuhe': ('Schlittschuhe', 'eislaufen winter'), 'schneekugel': ('Schneekugel', 'kugel winter'), 'iglu': ('Iglu', 'schnee eis winter'),
 'pinguin': ('Pinguin', 'tier eis winter'), 'schal': ('Schal', 'winter kalt'), 'kleeblatt': ('Kleeblatt', 'glück neujahr'),
 'tulpe': ('Tulpe', 'blume frühling'), 'osterei': ('Osterei', 'ostern ei frühling'), 'hase': ('Hase', 'osterhase ostern tier frühling'), 'kueken': ('Küken', 'ostern tier frühling'),
 'regenschirm': ('Regenschirm', 'schirm regen wetter'), 'regenwolke': ('Regenwolke', 'regen wolke wetter'), 'biene': ('Biene', 'insekt tier frühling'),
 'nest': ('Vogelnest', 'eier vogel frühling'), 'bluetenzweig': ('Blütenzweig', 'kirschblüte frühling zweig'),
 'ahornblatt': ('Ahornblatt', 'blatt laub herbst'), 'eichel': ('Eichel', 'herbst wald frucht'), 'kastanie': ('Kastanie', 'herbst frucht'), 'kuerbis': ('Kürbis', 'herbst halloween gemüse'),
 'pilz': ('Pilz', 'herbst wald'), 'drachen': ('Drachen', 'herbst wind steigen'), 'igel': ('Igel', 'tier herbst'), 'gummistiefel': ('Gummistiefel', 'stiefel regen herbst'),
 'laterne': ('Laterne', 'sankt martin licht herbst'),
 'flipflops': ('Flipflops', 'sandalen strand sommer'), 'sandburg': ('Sandburg', 'strand sand sommer'),
 # Ethik, zweiter Bogen
 'wurzelbaum': ('Baum mit Wurzeln', 'herkunft halt wachsen'), 'wegweiser': ('Wegweiser', 'entscheidung richtung weg'), 'bruecke': ('Brücke', 'verbinden verständigung'),
 'spiegel': ('Spiegel', 'ich selbst'), 'gerechtigkeit': ('Waage der Gerechtigkeit', 'gerecht fair regeln'), 'frieden': ('Friedenszeichen', 'frieden peace'),
 'leuchtturm': ('Leuchtturm', 'orientierung licht werte'), 'welt-herz': ('Welt mit Herz', 'erde verantwortung gemeinschaft'), 'schutzschirm': ('Schutzschirm', 'schutz geborgenheit schirm'),
})
META.update({f'zahl-{i}': (f'Zahl {i}', 'nummer aufgabe') for i in range(1, 10)})

# Farben der Designelemente: Schlüssel, Name, Farbwert des Knopfs
FARBEN = [('petrol', 'Petrol', '#4b7c83'), ('rose', 'Rosé', '#c2817d'), ('ocker', 'Ocker', '#cb9d51'), ('gruen', 'Grün', '#517a60'), ('rot', 'Rot', '#a63e3c'), ('grau', 'Grau', '#8c969c')]

# Zweiter Wortteil zusammengesetzter Titel. Die Suche prüft Wortanfänge, so findet "kugel" auch die Christbaumkugel.
WORTTEILE = {
 'kugel': 'kugel', 'adventskranz': 'kranz', 'zuckerstange': 'stange', 'schneeflocke': 'flocke', 'schneemann': 'mann', 'lebkuchenmann': 'mann',
 'strumpf': 'strumpf', 'stechpalme': 'palme', 'davidstern': 'stern', 'schwimmring': 'ring', 'geodreieck': 'dreieck', 'abakus': 'rahmen',
 'zahlenstrahl': 'strahl', 'massband': 'band', 'schriftrolle': 'rolle', 'giesskanne': 'kanne', 'haendedruck': 'druck', 'taube': 'taube',
 'puzzle': 'teile', 'regenbogen': 'bogen', 'palette': 'palette', 'malkasten': 'kasten', 'farbtube': 'tube', 'violinschluessel': 'schlüssel',
 'glockenspiel': 'spiel', 'kopfhoerer': 'hörer', 'einzelarbeit': 'arbeit', 'partnerarbeit': 'arbeit', 'gruppenarbeit': 'arbeit',
 'hausaufgabe': 'aufgabe', 'sanduhr': 'uhr', 'schultasche': 'tasche', 'briefumschlag': 'umschlag', 'idee-gluehbirne': 'birne',
 'notizblock-rahmen': 'block', 'wasserglas': 'glas', 'kokosnuss': 'nuss', 'surfbrett': 'brett', 'walflosse': 'flosse',
 'wassertropfen': 'tropfen', 'marienkaefer': 'käfer', 'landkarte': 'karte', 'fahrrad': 'rad', 'halbmond': 'mond', 'palmzweig': 'zweig',
 'buntstifte': 'stifte', 'wachsmalkreiden': 'kreiden', 'bilderrahmen': 'rahmen', 'farbkleckse': 'kleckse', 'blockfloete': 'flöte',
 'sitzkreis': 'kreis', 'halbkreis': 'kreis', 'sonnenbrille': 'brille', 'sonnenhut': 'hut', 'wasserball': 'ball', 'tannenbaum': 'baum',
 'weihnachtsmann': 'mann', 'muetze': 'mütze', 'buecher': 'stapel', 'keimling': 'keim', 'zahn': 'zahn', 'verlauf-kreis': 'kreis', 'verlauf-band': 'band',
}
