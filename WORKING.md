Sticker-Galerie für die GoodNotes-SchiLf. Drei Reiter: Weihnachten, Schmuckelemente und Unterricht (72 Unterrichtssymbole in sechs Gruppen, seit 05.12.2026). Die Bilder werden im Split View aus Safari in GoodNotes gezogen.

- **Live:** https://sachunterricht-digital.github.io/goodnotes-sticker/
- **Bauen:** `python3 bauen.py` schreibt `index.html` aus allen Dateien in `bilder/weihnachten`, `bilder/schmuck` und `bilder/unterricht`, Reihenfolge nach Dateiname. Reiter und Zwischenüberschriften stehen oben in `bauen.py` (`REITER`, `GRUPPEN`)
- **Neues Motiv:** Datei mit Nummer vorn in den Ordner legen, bauen, committen, pushen
- **Neuer Stickerbogen:** Rahmenprompt und Bogenliste in `werkzeug/prompts.txt`, Bogen im Gemini-Web erzeugen, nach `roh/` legen, mit `werkzeug/schneiden.py` in freigestellte PNG schneiden
- **Ziehen in Safari:** jedes Bild ist ein nacktes `<img>` ohne Link drumherum. Ein Link würde beim Ziehen nur die Adresse übergeben
- **Hintergrund:** PNG ohne Hintergrund wird in GoodNotes zum Sticker. Gegenbeispiele mit Absicht: vier Bilder mit mehreren Motiven auf Weiß mit dünnem Rahmen (`20` bis `23-elemente-…`, seit 05.12.) und vier Notizzettel. Der Rahmen ist ins Bild gezeichnet, damit man in GoodNotes sieht, dass die ganze Bilddatei kam. Die Motive holt man per Screenshot-Weg heraus
- **Quellen:** Weihnachtsmann und die alten Sammlungen von Pixabay, 18 Motive (04.12.2026) und vier Mehr-Motiv-Bilder (05.12.2026) mit Gemini erzeugt, Rohbilder in `roh/` (nicht im Repo)

---
Stand 05.12.2026
