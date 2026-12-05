#!/usr/bin/env python3
"""Baut index.html aus den Bildern in bilder/weihnachten und bilder/schmuck."""
import glob, os, re, html
from PIL import Image

ALT = {'weihnachtsmann':'Weihnachtsmann','kugel':'Christbaumkugel','tannenbaum':'Tannenbaum','adventskranz':'Adventskranz',
 'stern':'Stern','geschenk':'Geschenk','kerze':'Kerze','zuckerstange':'Zuckerstange','schneeflocke':'Schneeflocke',
 'glocke':'Glocke','muetze':'Nikolausmütze','rentier':'Rentier','schneemann':'Schneemann','lebkuchenmann':'Lebkuchenmann',
 'engel':'Engel','strumpf':'Weihnachtsstrumpf','stechpalme':'Stechpalme','kakao':'Tasse Kakao','schlitten':'Schlitten',
 'elemente-kugeln':'Drei Christbaumkugeln am Tannenzweig mit Stern und Schleife','elemente-baum':'Tannenbaum mit vier Geschenken und Zuckerstange',
 'elemente-schnee':'Schneemann, Schlitten, Tanne und Rentier','elemente-advent':'Lebkuchenhaus, Kerze, Kakao, Sternplätzchen und Stechpalme','banner-weihnachten':'Banner Weihnachten','banner-leer':'Banner leer'}

def kacheln(ordner):
    out = []
    for f in sorted(glob.glob(f'bilder/{ordner}/*')):
        if not f.lower().endswith(('.png', '.jpg')): continue
        w, h = Image.open(f).size
        key = re.sub(r'^\d+-', '', os.path.splitext(os.path.basename(f))[0])
        alt = ALT.get(key, 'Schmuckelement')
        out.append(f'<figure><img src="{html.escape(f)}" width="{w}" height="{h}" alt="{html.escape(alt)}" loading="lazy" draggable="true"></figure>')
    return '\n'.join(out)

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
nav{position:sticky;top:0;z-index:2;display:flex;justify-content:center;gap:10px;padding:12px 16px;background:#ffffff;border-bottom:2px solid var(--tinte)}
nav label{padding:7px 22px 8px;border:2px dashed var(--zweit);border-radius:999px;font-size:20px;line-height:1.2;color:var(--akzent);cursor:pointer}
#r-weihnachten:checked~nav label[for=r-weihnachten],#r-schmuck:checked~nav label[for=r-schmuck]{border:2px solid var(--akzent);background:var(--akzent);color:#ffffff}
input[name=reiter]:focus-visible~nav label{outline-offset:3px}
#r-weihnachten:focus-visible~nav label[for=r-weihnachten],#r-schmuck:focus-visible~nav label[for=r-schmuck]{outline:3px solid var(--tinte)}
main section{display:none;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px;padding:16px;max-width:1100px;margin:0 auto}
#r-weihnachten:checked~main #weihnachten,#r-schmuck:checked~main #schmuck{display:grid}
figure{margin:0;aspect-ratio:1/1;display:flex;align-items:center;justify-content:center;padding:12px;border:1px solid #cfd6da;border-radius:10px;
background-color:#ffffff;background-image:linear-gradient(45deg,#e3e9ec 25%,transparent 25%,transparent 75%,#e3e9ec 75%),linear-gradient(45deg,#e3e9ec 25%,transparent 25%,transparent 75%,#e3e9ec 75%);background-size:20px 20px;background-position:0 0,10px 10px}
figure img{display:block;max-width:100%;max-height:100%;width:auto;height:auto;-webkit-user-drag:element;-webkit-touch-callout:default}
footer{padding:10px 16px 28px;text-align:center;font-size:14px;color:#4a5765}
footer a{color:inherit}
</style>
</head>
<body>
<input type="radio" name="reiter" id="r-weihnachten" checked>
<input type="radio" name="reiter" id="r-schmuck">
<nav>
<label for="r-weihnachten">Weihnachten</label>
<label for="r-schmuck">Schmuckelemente</label>
</nav>
<main>
<section id="weihnachten">
@@W@@
</section>
<section id="schmuck">
@@S@@
</section>
</main>
<footer>Bilder: <a href="https://pixabay.com/de/">Pixabay</a> · KI-generiert mit Gemini</footer>
</body>
</html>
'''
open('index.html', 'w').write(SEITE.replace('@@W@@', kacheln('weihnachten')).replace('@@S@@', kacheln('schmuck')))
print('index.html gebaut')
