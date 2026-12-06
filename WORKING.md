Sticker-Galerie für die GoodNotes-SchiLf. Reiter für Jahreszeiten, Fächer, Allgemeines, Schmuck- und Designelemente, dazu eine Suche. Die Bilder werden im Split View aus Safari in GoodNotes gezogen.

==**Stand 05.12.2026, Umbau nach den Ansagen von Thomas**==

- ==**Seitennavigation, live (05.12., 22:55 Uhr):**== Kategorien links als Liste mit Anzahl und Abschnitten zum Anspringen, unter 900 px als Menü zum Aufklappen (397d6d7). Drehbuch-Board nachgezogen (Version 6). ==Am iPad getestet (Thomas, 06.12.)==
- **Live (05.12., 22:45 Uhr):** 399 Motive in fünfzehn Kategorien, zweite Runde gepusht (a11e053). Jahreszeiten (Winter 32, Frühling 9, Sommer 9 neue plus 25 alte Pixabay-Bilder, Herbst 9), Fächer (Mathe, Deutsch, Sachunterricht 83, Ethik 28, Religion, Kunst 24, Musik 24, Sport 23), Mehr (Allgemein, Schmuckelemente, Designelemente)
- **Suche:** Feld oben mit Vorschlägen, prüft Wortanfänge in Titel und Stichwörtern (`daten.py`, `META` und `WORTTEILE`)
- ==**Favoriten entfernt (06.12., lokal, nicht gepusht):**== Der Stern lag auf der Kachel und wurde beim Ziehen am iPad mit freigestellt. Stern, „Meine Favoriten“ und der Speicher dazu sind weg, im Kachelrahmen steht nur noch das `<img>`
- **Designelemente:** zwölf blasse Bildanker nach dem Designkatalog (Abschnitt A), sechs Farben per Klick, gezeichnet von `werkzeug/design.py`
- **Doppelt zeigen:** Ein Motiv liegt in einem Ordner und erscheint über `ZUSATZ` in `daten.py` in weiteren Reitern
- ==**Gemini-Bögen:**== alle 15 der zweiten Runde eingebaut, `werkzeug/offen.txt` ist leer. Gemini schafft rund 14 Bögen je Fenster, danach rund fünf Stunden Pause
- **Sachunterricht:** feste Abschnitte über `ABSCHNITTE` in `daten.py`, der Rest steht unter „Weiteres“
- **Offen, Thomas:** Ziehen am iPad testen
- **Eduki:** Angebot und Nachtrag zum neuen Stand gingen an die Session „Eduki“
- **Live seit 05.12.:** Umbau gepusht (1484cfa), 264 Motive, Drehbuch-Board nachgezogen (Version 4). Zweite Runde am Abend nachgepusht, Drehbuch auf 399 nachgezogen (Version 5)

- **Live:** https://sachunterricht-digital.github.io/goodnotes-sticker/
- **Bauen:** `python3 bauen.py` schreibt `index.html` aus allen Ordnern in `bilder/`, Reihenfolge nach Dateiname. Reiter, Titel, Stichwörter und Zwischenüberschriften stehen in `daten.py`
- **Neues Motiv:** Datei mit Nummer vorn in den Ordner legen, bauen, committen, pushen
- **Neuer Stickerbogen:** Rahmenprompt und Bogenliste in `werkzeug/prompts.txt`, Bogen im Gemini-Web erzeugen, nach `roh/` legen, mit `werkzeug/schneiden.py` in freigestellte PNG schneiden
- **Ziehen in Safari:** jedes Bild ist ein nacktes `<img>` ohne Link drumherum. Ein Link würde beim Ziehen nur die Adresse übergeben
- **Hintergrund:** PNG ohne Hintergrund wird in GoodNotes zum Sticker. Gegenbeispiele mit Absicht: vier Bilder mit mehreren Motiven auf Weiß mit dünnem Rahmen (`bilder/winter/90` bis `93-elemente-…`, seit 05.12.) und vier Notizzettel. Der Rahmen ist ins Bild gezeichnet, damit man in GoodNotes sieht, dass die ganze Bilddatei kam. Die Motive holt man per Screenshot-Weg heraus
- **Quellen:** Weihnachtsmann und die alten Sammlungen von Pixabay, 18 Motive (04.12.2026) und vier Mehr-Motiv-Bilder (05.12.2026) mit Gemini erzeugt, Rohbilder in `roh/` (nicht im Repo)

---
Stand 06.12.2026
