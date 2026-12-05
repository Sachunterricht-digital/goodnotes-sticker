#!/usr/bin/env python3
"""Baut index.html aus den Ordnern in bilder/ und den Angaben in daten.py."""
import glob, os, re, html, json
from PIL import Image
from daten import KATEGORIEN, ZUSATZ, GRUPPEN, META, FARBEN, WORTTEILE, ABSCHNITTE

def meta(name):
    return META.get(name) or META.get(re.sub(r'-\d+$', '', name)) or (name.replace('-', ' ').capitalize(), '')

B, K, NAME = {}, [], {}          # Bilder nach id, Kategorien, (Ordner/Name) -> id
for k, titel, gruppe in KATEGORIEN:
    ids = []
    muster = 'bilder/design/*-petrol.png' if k == 'design' else f'bilder/{k}/*'
    for f in sorted(glob.glob(muster)):
        if not f.lower().endswith(('.png', '.jpg')): continue
        basis = os.path.splitext(os.path.basename(f))[0]
        if k == 'design': basis = basis[:-len('-petrol')]
        nr = int(re.match(r'\d+', basis).group()); name = re.sub(r'^\d+-', '', basis)
        t, stich = meta(name); w, h = Image.open(f).size; bid = f'{k}/{basis}'
        stich = (stich + ' ' + WORTTEILE.get(name, '')).strip()
        B[bid] = {'s': f'bilder/design/{basis}-{{f}}.png' if k == 'design' else f, 'w': w, 'h': h, 't': t, 'k': stich, 'c': [k]}
        if k == 'design': B[bid]['f'] = 1
        NAME[f'{k}/{name}'] = bid
        if nr in GRUPPEN.get(k, {}): ids.append('#' + GRUPPEN[k][nr])
        ids.append(bid)
    K.append({'k': k, 't': titel, 'g': gruppe, 'ids': ids})
for k, liste in ZUSATZ.items():
    ziel = next(x for x in K if x['k'] == k)
    for n in liste:
        if n not in NAME: continue                      # Motiv kommt erst mit einem späteren Bogen
        bid = NAME[n]; ziel['ids'].append(bid); B[bid]['c'].append(k)
for k, teile in ABSCHNITTE.items():                     # feste Abschnitte, der Rest wandert unter "Weiteres"
    ziel = next(x for x in K if x['k'] == k); neu, drin = [], set()
    for titel, namen in teile:
        da = [NAME[n] for n in namen if n in NAME and NAME[n] not in drin]
        if not da: continue
        neu.append('#' + titel); neu += da; drin.update(da)
        for bid in da:
            if k not in B[bid]['c']: B[bid]['c'].append(k)
    rest = [i for i in ziel['ids'] if i[0] != '#' and i not in drin]
    ziel['ids'] = neu + (['#Weiteres'] + rest if rest else [])
K = [x for x in K if x['ids']]
ALLE = list(B)
vorschlaege = sorted({b['t'] for b in B.values()} | {x['t'] for x in K}, key=str.lower)

def js(o): return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')

leiste, letzte = [], None
for x in K:
    if x['g'] != letzte: leiste.append(f'<p class="gruppe">{html.escape(x["g"])}</p>'); letzte = x['g']
    zahl = len([i for i in x['ids'] if i[0] != '#'])
    leiste.append(f'<button type="button" data-k="{x["k"]}"><span>{html.escape(x["t"])}</span><i>{zahl}</i></button>')
farbknoepfe = '\n'.join(f'<button type="button" data-f="{f}" style="background:{wert}" aria-label="{html.escape(n)}" title="{html.escape(n)}"></button>' for f, n, wert in FARBEN)

SEITE = r'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="token-panel" content="aus">
<title>Sticker</title>
<style>
@font-face{font-family:"Sniglet";src:url("schriften/Sniglet-Regular.woff2") format("woff2");font-display:swap}
:root{--akzent:#007f98;--zweit:#c98b7e;--tinte:#111111;--grau:#4a5765;--kopf:60px}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#ffffff;color:var(--tinte);font-family:"Sniglet",sans-serif}
button,input{font:inherit}
header{position:sticky;top:0;z-index:4;padding:10px 16px;background:#ffffff;border-bottom:2px solid var(--tinte)}
.zeile{max-width:1320px;margin:0 auto;display:flex;gap:10px}
#q{flex:1;min-width:0;padding:7px 16px 8px;border:2px solid var(--akzent);border-radius:999px;font-size:18px;color:var(--tinte);background:#ffffff;-webkit-appearance:none;appearance:none}
#q::placeholder{color:#8893a0}
#favknopf{display:flex;align-items:center;gap:7px;padding:6px 16px 7px 12px;border:2px dashed var(--zweit);border-radius:999px;background:#ffffff;color:var(--akzent);font-size:18px;cursor:pointer;white-space:nowrap}
#favknopf svg{width:20px;height:20px;fill:#cb9d51;stroke:#a67c2e;stroke-width:1.6;stroke-linejoin:round}
#favknopf[aria-pressed=true]{border:2px solid var(--akzent);background:var(--akzent);color:#ffffff}
#menue,.navkopf,#schleier{display:none}
.rahmen{max-width:1352px;margin:0 auto;display:flex;align-items:flex-start}
#kat{flex:0 0 236px;position:sticky;top:var(--kopf);height:calc(100vh - var(--kopf));height:calc(100dvh - var(--kopf));overflow-y:auto;padding:12px 12px 24px 16px;border-right:2px dotted var(--zweit);background:#ffffff}
#kat .gruppe{margin:16px 0 4px 12px;font-size:13px;line-height:1.2;color:var(--grau)}
#kat .gruppe:first-of-type{margin-top:2px}
#kat button[data-k],#kat .unter button{display:flex;align-items:baseline;justify-content:space-between;gap:10px;width:100%;margin:0;border:0;background:none;text-align:left;cursor:pointer;line-height:1.2}
#kat button[data-k]{padding:7px 12px 8px;border-radius:10px;color:var(--akzent);font-size:17px}
#kat button[data-k] i{font-style:normal;font-size:13px;color:var(--grau)}
#kat button[data-k]:hover{background:#eaf4f6}
#kat button[aria-current=true],#kat button[aria-current=true]:hover{background:var(--akzent);color:#ffffff}
#kat button[aria-current=true] i{color:#ffffff}
#kat .unter{margin:3px 0 8px 16px;padding-left:6px;border-left:2px dotted var(--zweit)}
#kat .unter button{padding:5px 8px 6px;border-radius:8px;color:var(--grau);font-size:15px}
#kat .unter button:hover{background:#eaf4f6;color:var(--akzent)}
button:focus-visible,#q:focus-visible{outline:3px solid var(--tinte);outline-offset:2px}
main{flex:1;min-width:0;padding:14px 16px 8px 22px}
#titel{margin:2px 0 12px;font-weight:400;font-size:24px;line-height:1.2;color:var(--akzent)}
#farben{display:flex;align-items:center;gap:10px;margin:0 0 14px;font-size:16px;color:var(--grau)}
#farben[hidden],#leer[hidden]{display:none}
#farben button{width:34px;height:34px;padding:0;border:2px solid #ffffff;border-radius:50%;box-shadow:0 0 0 1px #cfd6da;cursor:pointer}
#farben button[aria-pressed=true]{box-shadow:0 0 0 3px var(--tinte)}
#raster{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px}
h2{grid-column:1/-1;justify-self:start;margin:10px 0 0;padding:0 14px 3px 0;border-bottom:2px dotted var(--zweit);font-weight:400;font-size:20px;line-height:1.2;color:var(--zweit)}
h2:first-child{margin-top:0}
h2{scroll-margin-top:calc(var(--kopf) + 12px)}
figure{position:relative;margin:0;min-width:0;display:flex;flex-direction:column;gap:4px}
.bild{position:relative;aspect-ratio:1/1;border:1px solid #cfd6da;border-radius:10px;
background-color:#ffffff;background-image:linear-gradient(45deg,#e3e9ec 25%,transparent 25%,transparent 75%,#e3e9ec 75%),linear-gradient(45deg,#e3e9ec 25%,transparent 25%,transparent 75%,#e3e9ec 75%);background-size:20px 20px;background-position:0 0,10px 10px}
.bild img{position:absolute;left:12px;top:12px;width:calc(100% - 24px);height:calc(100% - 24px);object-fit:contain;-webkit-user-drag:element;-webkit-touch-callout:default}
.stern{position:absolute;top:4px;right:4px;width:34px;height:34px;padding:0;display:grid;place-items:center;border:1px solid #cfd6da;border-radius:50%;background:rgba(255,255,255,.94);cursor:pointer}
.stern svg{width:20px;height:20px;fill:none;stroke:#8893a0;stroke-width:1.7;stroke-linejoin:round}
.stern[aria-pressed=true] svg{fill:#cb9d51;stroke:#a67c2e}
figcaption{font-size:13px;line-height:1.25;text-align:center;color:var(--grau);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#leer{margin:6px 0 20px;font-size:17px;color:var(--grau)}
footer{padding:14px 16px 28px;text-align:center;font-size:14px;color:var(--grau)}
footer a{color:inherit}
@media (max-width:899px){
#menue{display:flex;align-items:center;gap:10px;width:100%;max-width:1320px;margin:8px auto 0;padding:6px 14px 7px;border:2px dashed var(--zweit);border-radius:999px;background:#ffffff;color:var(--akzent);font-size:17px;line-height:1.2;text-align:left;cursor:pointer}
#menue svg{flex-shrink:0;width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
#menue #menuewort{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.rahmen{display:block}
#kat{position:fixed;z-index:6;top:0;left:0;bottom:0;width:min(310px,86vw);height:auto;padding:10px 12px 28px;border-right:2px solid var(--tinte);transform:translateX(-102%);visibility:hidden;transition:transform .18s ease,visibility .18s}
body.offen{overflow:hidden}
body.offen #kat{transform:none;visibility:visible}
#schleier{display:block;position:fixed;z-index:5;top:0;right:0;bottom:0;left:0;background:rgba(17,17,17,.38);opacity:0;pointer-events:none;transition:opacity .18s}
body.offen #schleier{opacity:1;pointer-events:auto}
.navkopf{display:flex;align-items:center;justify-content:space-between;margin:0 0 4px 12px;font-size:20px;color:var(--tinte)}
#zu{width:42px;height:42px;padding:0;display:grid;place-items:center;border:0;border-radius:50%;background:none;color:var(--tinte);cursor:pointer}
#zu svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round}
#kat button[data-k]{padding:9px 12px 10px}
#kat .unter button{padding:7px 8px 8px}
main{padding:12px 16px 6px}
}
@media (prefers-reduced-motion:reduce){#kat,#schleier{transition:none}}
@media (max-width:700px){
header{padding:8px 10px}
#q{font-size:16px;padding:6px 14px 7px}
#favknopf{padding:5px 12px 6px 10px;font-size:16px}
#favknopf .wort{display:none}
#menue{font-size:16px;padding:5px 12px 6px}
main{padding:12px 10px 6px}
#titel{font-size:21px}
#raster{grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:10px}
.bild img{left:9px;top:9px;width:calc(100% - 18px);height:calc(100% - 18px)}
.stern{width:30px;height:30px;top:3px;right:3px}
figcaption{font-size:12px}
}
</style>
</head>
<body>
<header>
<div class="zeile">
<input id="q" type="search" placeholder="Suchen, zum Beispiel Stern" list="vorschlaege" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Sticker suchen">
<datalist id="vorschlaege">@@VORSCHLAEGE@@</datalist>
<button id="favknopf" type="button" aria-pressed="false">@@STERN@@<span class="wort">Meine Favoriten</span><span id="favzahl"></span></button>
</div>
<button id="menue" type="button" aria-expanded="false" aria-controls="kat"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><span id="menuewort">Kategorien</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 10l5 5 5-5"/></svg></button>
</header>
<div id="schleier"></div>
<div class="rahmen">
<nav id="kat" aria-label="Kategorien">
<div class="navkopf"><span>Kategorien</span><button id="zu" type="button" aria-label="Menü schließen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
@@LEISTE@@
</nav>
<main>
<h1 id="titel"></h1>
<div id="farben" hidden><span>Farbe</span>
@@FARBEN@@
</div>
<p id="leer" hidden></p>
<div id="raster"></div>
<noscript><p>Diese Seite braucht JavaScript, um die Sticker zu zeigen.</p></noscript>
</main>
</div>
<footer>Bilder: <a href="https://pixabay.com/de/">Pixabay</a> · KI-generiert mit Gemini</footer>
<script>
const B=@@B@@;
const K=@@K@@;
const ALLE=@@ALLE@@;
const F=@@F@@;
const STERN='@@STERN@@';
(function(){
const $=function(s){return document.querySelector(s)};
const raster=$('#raster'),titel=$('#titel'),leer=$('#leer'),q=$('#q'),nav=$('#kat'),favknopf=$('#favknopf'),favzahl=$('#favzahl'),farben=$('#farben'),menue=$('#menue'),menuewort=$('#menuewort'),schleier=$('#schleier'),kopfleiste=$('header');
function hoehe(){document.documentElement.style.setProperty('--kopf',kopfleiste.offsetHeight+'px')}
function auf(an){document.body.classList.toggle('offen',an);menue.setAttribute('aria-expanded',an?'true':'false')}
const lager={
 lies:function(k,d){try{const v=localStorage.getItem(k);return v===null?d:JSON.parse(v)}catch(e){return d}},
 schreib:function(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const KT={};K.forEach(function(x){KT[x.k]=x.t});
const norm=function(s){return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/ß/g,'ss').replace(/ae/g,'a').replace(/oe/g,'o').replace(/ue/g,'u')};
const heu={};ALLE.forEach(function(id){const b=B[id];heu[id]=' '+norm(b.t+' '+b.k+' '+b.c.map(function(k){return KT[k]||''}).join(' ')).replace(/[^a-z0-9]+/g,' ')});
let fav=new Set((lager.lies('sticker-favoriten',[])||[]).filter(function(id){return B[id]}));
let farbe=lager.lies('sticker-farbe',F[0]);if(F.indexOf(farbe)<0)farbe=F[0];
let sicht='kat',kat=K[0].k;
const ausHash=decodeURIComponent(location.hash.slice(1)),gemerkt=lager.lies('sticker-reiter','');
if(KT[ausHash])kat=ausHash;else if(ausHash==='favoriten')sicht='fav';else if(KT[gemerkt])kat=gemerkt;

function quelle(b){return b.f?b.s.replace('{f}',farbe):b.s}
function kachel(id){
 const b=B[id],fig=document.createElement('figure');fig.dataset.id=id;
 const rahmen=document.createElement('div');rahmen.className='bild';
 const img=new Image();img.loading='lazy';img.width=b.w;img.height=b.h;img.alt=b.t;img.draggable=true;if(b.f)img.dataset.f='1';img.src=quelle(b);
 rahmen.appendChild(img);
 const st=document.createElement('button');st.type='button';st.className='stern';st.innerHTML=STERN;
 st.setAttribute('aria-pressed',fav.has(id)?'true':'false');st.setAttribute('aria-label','Favorit: '+b.t);
 const cap=document.createElement('figcaption');cap.textContent=b.t;
 fig.appendChild(rahmen);fig.appendChild(st);fig.appendChild(cap);return fig}
function zeigen(){
 const roh=q.value.trim(),such=norm(roh).replace(/[^a-z0-9]+/g,' ').trim();let ids=[],kopf='',hinweis='',modus=sicht;
 if(such){modus='suche';const teile=such.split(/\s+/);
  ids=ALLE.filter(function(id){return teile.every(function(t){return heu[id].indexOf(' '+t)>=0})});
  kopf='Suche: '+roh+' ('+ids.length+')';if(!ids.length)hinweis='Keine Treffer für „'+roh+'“.'}
 else if(sicht==='fav'){ids=ALLE.filter(function(id){return fav.has(id)});kopf='Meine Favoriten';
  if(!ids.length)hinweis='Noch keine Favoriten. Der Stern an einem Motiv legt es hier ab.'}
 else{const k=K.find(function(x){return x.k===kat})||K[0];kat=k.k;ids=k.ids;kopf=k.t}
 const frag=document.createDocumentFragment();let design=false;
 ids.forEach(function(id){
  if(id.charAt(0)==='#'){if(modus==='kat'){const h=document.createElement('h2');h.textContent=id.slice(1);frag.appendChild(h)}return}
  if(B[id].f)design=true;frag.appendChild(kachel(id))});
 raster.textContent='';raster.appendChild(frag);
 titel.textContent=kopf;leer.textContent=hinweis;leer.hidden=!hinweis;farben.hidden=!design;
 nav.querySelectorAll('button[data-k]').forEach(function(b){b.setAttribute('aria-current',modus==='kat'&&b.dataset.k===kat?'true':'false')});
 const alt=nav.querySelector('.unter');if(alt)alt.remove();
 const teile=modus==='kat'?ids.filter(function(id){return id.charAt(0)==='#'}):[];
 if(teile.length){const u=document.createElement('div');u.className='unter';
  teile.forEach(function(id,i){const b=document.createElement('button');b.type='button';b.dataset.h=i;b.textContent=id.slice(1);u.appendChild(b)});
  nav.querySelector('button[data-k="'+kat+'"]').after(u)}
 menuewort.textContent=modus==='kat'?kopf:'Kategorien';
 favknopf.setAttribute('aria-pressed',modus==='fav'?'true':'false');
 farben.querySelectorAll('button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===farbe?'true':'false')});
 favzahl.textContent=fav.size?String(fav.size):''}
function merken(){try{history.replaceState(null,'','#'+(sicht==='fav'?'favoriten':kat))}catch(e){}}

nav.addEventListener('click',function(e){
 const h=e.target.closest('button[data-h]');
 if(h){auf(false);const z=raster.querySelectorAll('h2')[Number(h.dataset.h)];if(z)z.scrollIntoView({behavior:'smooth',block:'start'});return}
 const b=e.target.closest('button[data-k]');if(!b)return;
 kat=b.dataset.k;sicht='kat';q.value='';lager.schreib('sticker-reiter',kat);merken();auf(false);zeigen();window.scrollTo(0,0)});
menue.addEventListener('click',function(){auf(!document.body.classList.contains('offen'))});
schleier.addEventListener('click',function(){auf(false)});
$('#zu').addEventListener('click',function(){auf(false);menue.focus()});
document.addEventListener('keydown',function(e){if(e.key==='Escape')auf(false)});
window.addEventListener('resize',hoehe);
favknopf.addEventListener('click',function(){sicht=(sicht==='fav'&&!q.value.trim())?'kat':'fav';q.value='';merken();zeigen();window.scrollTo(0,0)});
q.addEventListener('input',zeigen);
raster.addEventListener('click',function(e){const st=e.target.closest('.stern');if(!st)return;
 const id=st.closest('figure').dataset.id;if(fav.has(id))fav.delete(id);else fav.add(id);
 lager.schreib('sticker-favoriten',Array.from(fav));
 if(sicht==='fav'&&!q.value.trim())zeigen();else{st.setAttribute('aria-pressed',fav.has(id)?'true':'false');favzahl.textContent=fav.size?String(fav.size):''}});
farben.addEventListener('click',function(e){const b=e.target.closest('button[data-f]');if(!b)return;
 farbe=b.dataset.f;lager.schreib('sticker-farbe',farbe);
 raster.querySelectorAll('img[data-f]').forEach(function(img){img.src=quelle(B[img.closest('figure').dataset.id])});
 farben.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x.dataset.f===farbe?'true':'false')})});
zeigen();hoehe();
})();
</script>
</body>
</html>
'''
STERN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.2l2.7 5.6 6.1.8-4.5 4.3 1.1 6.1L12 17.1 6.6 20l1.1-6.1L3.2 9.6l6.1-.8z"/></svg>'
seite = (SEITE
    .replace('@@VORSCHLAEGE@@', ''.join(f'<option value="{html.escape(v)}">' for v in vorschlaege))
    .replace('@@LEISTE@@', '\n'.join(leiste)).replace('@@FARBEN@@', farbknoepfe).replace('@@STERN@@', STERN)
    .replace('@@B@@', js(B)).replace('@@K@@', js(K)).replace('@@ALLE@@', js(ALLE)).replace('@@F@@', js([f for f, _, _ in FARBEN])))
open('index.html', 'w').write(seite)
print('index.html gebaut:', len(B), 'Motive,', {x['k']: len([i for i in x['ids'] if i[0] != '#']) for x in K})
ohne = sorted({b['t'] for i, b in B.items() if not b['k']})
if ohne: print('Ohne Stichwörter:', ohne)
