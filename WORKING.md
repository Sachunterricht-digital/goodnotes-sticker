Sticker-Galerie für die GoodNotes-SchiLf. Reiter für Jahreszeiten, Fächer, Allgemeines, Schmuck- und Designelemente, dazu Suche und Favoriten. Die Bilder werden im Split View aus Safari in GoodNotes gezogen.

==**Stand 05.12.2026, Umbau nach den Ansagen von Thomas**==

- **Fertig, lokal:** 264 Motive in zwölf Reitern. Jahreszeiten (Winter mit allen Weihnachtsmotiven, Sommer mit 25 alten Pixabay-Bildern), Fächer (Mathe, Deutsch, Sachunterricht, Ethik, Religion, Kunst, Musik), Mehr (Allgemein, Schmuckelemente, Designelemente)
- **Suche:** Feld oben mit Vorschlägen, prüft Wortanfänge in Titel und Stichwörtern (`daten.py`, `META` und `WORTTEILE`)
- **Favoriten:** Stern an jeder Kachel, Bereich „Meine Favoriten“, gespeichert im Browser (`localStorage`), kein Login
- **Designelemente:** zwölf blasse Bildanker nach dem Designkatalog (Abschnitt A), sechs Farben per Klick, gezeichnet von `werkzeug/design.py`
- **Doppelt zeigen:** Ein Motiv liegt in einem Ordner und erscheint über `ZUSATZ` in `daten.py` in weiteren Reitern
- **Offen, Gemini-Limit:** zweite Bögen für Kunst und Musik, Winter (Neujahr), Frühling, Herbst, Sommer im gleichen Look, Ethik. Motive stehen in `werkzeug/offen.txt`, ein Wächter in der Session läuft um 13:43 Uhr an
- **Offen, Thomas:** Vorschau ansehen, dann „push“. Ziehen am iPad testen
- **Eduki:** Angebot und Nachtrag zum neuen Stand gingen an die Session „Eduki“
- **Nach dem Push:** Drehbuch-Board nachziehen (`~/goodnotes-schilf/whiteboard/drehbuch.py`: Reiter heißt Winter statt Weihnachten, neue Zahlen, Galeriebild)

- **Live:** https://sachunterricht-digital.github.io/goodnotes-sticker/
- **Bauen:** `python3 bauen.py` schreibt `index.html` aus allen Ordnern in `bilder/`, Reihenfolge nach Dateiname. Reiter, Titel, Stichwörter und Zwischenüberschriften stehen in `daten.py`
- **Neues Motiv:** Datei mit Nummer vorn in den Ordner legen, bauen, committen, pushen
- **Neuer Stickerbogen:** Rahmenprompt und Bogenliste in `werkzeug/prompts.txt`, Bogen im Gemini-Web erzeugen, nach `roh/` legen, mit `werkzeug/schneiden.py` in freigestellte PNG schneiden
- **Ziehen in Safari:** jedes Bild ist ein nacktes `<img>` ohne Link drumherum. Ein Link würde beim Ziehen nur die Adresse übergeben
- **Hintergrund:** PNG ohne Hintergrund wird in GoodNotes zum Sticker. Gegenbeispiele mit Absicht: vier Bilder mit mehreren Motiven auf Weiß mit dünnem Rahmen (`bilder/winter/90` bis `93-elemente-…`, seit 05.12.) und vier Notizzettel. Der Rahmen ist ins Bild gezeichnet, damit man in GoodNotes sieht, dass die ganze Bilddatei kam. Die Motive holt man per Screenshot-Weg heraus
- **Quellen:** Weihnachtsmann und die alten Sammlungen von Pixabay, 18 Motive (04.12.2026) und vier Mehr-Motiv-Bilder (05.12.2026) mit Gemini erzeugt, Rohbilder in `roh/` (nicht im Repo)

---
Stand 05.12.2026
