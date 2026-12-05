#!/usr/bin/env python3
"""Baut index.html aus den Bildern in bilder/weihnachten, bilder/schmuck und bilder/unterricht."""
import glob, os, re, html
from PIL import Image

REITER = [('weihnachten', 'Weihnachten'), ('schmuck', 'Schmuckelemente'), ('unterricht', 'Unterricht')]

# Zwischenüberschriften im Reiter Unterricht: erste Bildnummer der Gruppe
GRUPPEN = {'unterricht': {1: 'Arbeitsaufträge', 19: 'Sozialform und Lautstärke', 28: 'Zahlen und Ordnung',
                          46: 'Signale', 55: 'Rückmeldung', 64: 'Organisation'}}

ALT = {'weihnachtsmann':'Weihnachtsmann','kugel':'Christbaumkugel','tannenbaum':'Tannenbaum','adventskranz':'Adventskranz',
 'stern':'Stern','geschenk':'Geschenk','kerze':'Kerze','zuckerstange':'Zuckerstange','schneeflocke':'Schneeflocke',
 'glocke':'Glocke','muetze':'Nikolausmütze','rentier':'Rentier','schneemann':'Schneemann','lebkuchenmann':'Lebkuchenmann',
 'engel':'Engel','strumpf':'Weihnachtsstrumpf','stechpalme':'Stechpalme','kakao':'Tasse Kakao','schlitten':'Schlitten',
 'elemente-kugeln':'Drei Christbaumkugeln am Tannenzweig mit Stern und Schleife','elemente-baum':'Tannenbaum mit vier Geschenken und Zuckerstange',
 'elemente-schnee':'Schneemann, Schlitten, Tanne und Rentier','elemente-advent':'Lebkuchenhaus, Kerze, Kakao, Sternplätzchen und Stechpalme',
 'banner-weihnachten':'Banner Weihnachten','banner-leer':'Banner leer',
 # Unterricht
 'lesen':'Lesen','schreiben':'Schreiben','hoeren':'Hören','sprechen':'Sprechen','malen':'Malen','schneiden':'Ausschneiden',
 'kleben':'Kleben','ankreuzen':'Ankreuzen','verbinden':'Verbinden','einkreisen':'Einkreisen','unterstreichen':'Unterstreichen',
 'markieren':'Markieren','ansehen':'Ansehen','radieren':'Radieren','messen':'Messen','rechnen':'Rechnen','wuerfeln':'Würfeln','singen':'Singen',
 'einzelarbeit':'Einzelarbeit','partnerarbeit':'Partnerarbeit','gruppenarbeit':'Gruppenarbeit','sitzkreis':'Sitzkreis','leise':'Leise sein',
 'fluestern':'Flüstern','melden':'Melden','lautstaerke':'Lautstärke','tafel':'Tafel',
 'zahl-10':'Zahl 10','buchstabe-a':'Buchstabe a','buchstabe-b':'Buchstabe b','buchstabe-c':'Buchstabe c','buchstabe-d':'Buchstabe d',
 'haken':'Haken','stern-1':'Ein Stern','stern-2':'Zwei Sterne','stern-3':'Drei Sterne',
 'achtung':'Achtung','frage':'Frage','idee':'Idee','merke':'Merke','nachdenken':'Nachdenken','lupe':'Lupe','stopp':'Stopp','ziel':'Ziel','schluessel':'Schlüssel',
 'smiley-gut':'Smiley fröhlich','smiley-mittel':'Smiley neutral','smiley-schlecht':'Smiley traurig','daumen-hoch':'Daumen hoch',
 'daumen-runter':'Daumen runter','ampel':'Ampel','medaille':'Medaille','pokal':'Pokal','applaus':'Applaus',
 'hausaufgabe':'Hausaufgabe','uhr':'Uhr','sanduhr':'Sanduhr','heft':'Heft','buch':'Buch','tablet':'Tablet','schultasche':'Schultasche',
 'kalender':'Kalender','pause':'Pause'}
ALT.update({f'zahl-{i}': f'Zahl {i}' for i in range(1, 10)})

def kacheln(ordner):
    out = []
    for f in sorted(glob.glob(f'bilder/{ordner}/*')):
        if not f.lower().endswith(('.png', '.jpg')): continue
        w, h = Image.open(f).size
        basis = os.path.splitext(os.path.basename(f))[0]
        nr = int(re.match(r'\d+', basis).group()); key = re.sub(r'^\d+-', '', basis)
        if nr in GRUPPEN.get(ordner, {}): out.append(f'<h2>{html.escape(GRUPPEN[ordner][nr])}</h2>')
        alt = ALT.get(key, 'Schmuckelement')
        out.append(f'<figure><img src="{html.escape(f)}" width="{w}" height="{h}" alt="{html.escape(alt)}" loading="lazy" draggable="true"></figure>')
    return '\n'.join(out)

def sel(muster, trenner=','):
    return trenner.join(muster.replace('@', k) for k, _ in REITER)

SEITE = '''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="token-panel" content="aus">
<title>Sticker</title>
<style>
@font-face{font-family:"Sniglet";src:url("schriften/Sniglet-Regular.woff2") format("woff2");font-display:swap}
:root{--akzent:#007f98;--zweit:#c98b7e;--tinte:#111111}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#ffffff;color:var(--tinte);font-family:"Sniglet",sans-serif}
input[name=reiter]{position:absolute;opacity:0;pointer-events:none}
nav{position:sticky;top:0;z-index:2;display:flex;flex-wrap:wrap;justify-content:center;gap:8px 10px;padding:12px 16px;background:#ffffff;border-bottom:2px solid var(--tinte)}
nav label{padding:7px 22px 8px;border:2px dashed var(--zweit);border-radius:999px;font-size:20px;line-height:1.2;color:var(--akzent);cursor:pointer}
@@AKTIV@@{border:2px solid var(--akzent);background:var(--akzent);color:#ffffff}
input[name=reiter]:focus-visible~nav label{outline-offset:3px}
@@FOKUS@@{outline:3px solid var(--tinte)}
main section{display:none;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px;padding:16px;max-width:1100px;margin:0 auto}
@@ZEIGEN@@{display:grid}
h2{grid-column:1/-1;justify-self:start;margin:10px 0 0;padding:0 14px 3px 0;border-bottom:2px dotted var(--zweit);font-weight:400;font-size:20px;line-height:1.2;color:var(--zweit)}
h2:first-child{margin-top:0}
figure{margin:0;aspect-ratio:1/1;display:flex;align-items:center;justify-content:center;padding:12px;border:1px solid #cfd6da;border-radius:10px;
background-color:#ffffff;background-image:linear-gradient(45deg,#e3e9ec 25%,transparent 25%,transparent 75%,#e3e9ec 75%),linear-gradient(45deg,#e3e9ec 25%,transparent 25%,transparent 75%,#e3e9ec 75%);background-size:20px 20px;background-position:0 0,10px 10px}
figure img{display:block;max-width:100%;max-height:100%;width:auto;height:auto;-webkit-user-drag:element;-webkit-touch-callout:default}
footer{padding:10px 16px 28px;text-align:center;font-size:14px;color:#4a5765}
footer a{color:inherit}
@media (max-width:540px){nav{gap:6px;padding:10px 8px}nav label{padding:5px 12px 6px;font-size:16px}main section{grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:10px;padding:12px}}
</style>
</head>
<body>
@@RADIOS@@
<nav>
@@LABELS@@
</nav>
<main>
@@SEKTIONEN@@
</main>
<footer>Bilder: <a href="https://pixabay.com/de/">Pixabay</a> · KI-generiert mit Gemini</footer>
</body>
</html>
'''
seite = (SEITE
    .replace('@@AKTIV@@', sel('#r-@:checked~nav label[for=r-@]'))
    .replace('@@FOKUS@@', sel('#r-@:focus-visible~nav label[for=r-@]'))
    .replace('@@ZEIGEN@@', sel('#r-@:checked~main #@'))
    .replace('@@RADIOS@@', '\n'.join(f'<input type="radio" name="reiter" id="r-{k}"{" checked" if i == 0 else ""}>' for i, (k, _) in enumerate(REITER)))
    .replace('@@LABELS@@', '\n'.join(f'<label for="r-{k}">{t}</label>' for k, t in REITER))
    .replace('@@SEKTIONEN@@', '\n'.join(f'<section id="{k}">\n{kacheln(k)}\n</section>' for k, _ in REITER)))
open('index.html', 'w').write(seite)
print('index.html gebaut:', {k: len(glob.glob(f'bilder/{k}/*')) for k, _ in REITER})
