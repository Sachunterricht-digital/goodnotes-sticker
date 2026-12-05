#!/usr/bin/env python3
"""Zeichnet die Designelemente (Bildanker nach dem Designkatalog, Abschnitt A) in sechs Farben.
Blasse Füllformen ohne Hintergrund, dazu zwei Verläufe. Aufruf: python3 werkzeug/design.py"""
import os, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'bilder', 'design')
FARBEN = {'petrol': (75, 124, 131), 'rose': (194, 129, 125), 'ocker': (203, 157, 81),
          'gruen': (81, 122, 96), 'rot': (166, 62, 60), 'grau': (140, 150, 156)}
BLASS = 0.42          # Anteil der Farbe, der Rest ist Weiß
S = 3                 # Überabtastung für glatte Kanten

def blass(c, a=BLASS): return tuple(round(255 - (255 - v) * a) for v in c)

def maske(w, h, zeichne):
    m = Image.new('L', (w * S, h * S), 0); zeichne(ImageDraw.Draw(m), w * S, h * S)
    return m.resize((w, h), Image.LANCZOS)

def klecks(d, w, h):
    rs = [(2, .09, .4), (3, .07, 1.9), (5, .035, 4.1), (7, .02, 2.2)]
    p = []
    for i in range(360):
        t = math.radians(i); r = 1 + sum(a * math.sin(k * t + ph) for k, a, ph in rs)
        p.append((w / 2 + math.cos(t) * r * w * .40, h / 2 + math.sin(t) * r * h * .38))
    d.polygon(p, fill=255)

def welle(d, w, h):
    p = [(0, h)] + [(x, h * .42 + math.sin(x / w * math.tau * 1.25 + .6) * h * .16) for x in range(0, w + 1, 4)] + [(w, h)]
    d.polygon(p, fill=255)

def punkte(d, w, h):
    n = 6; a = w / n
    for y in range(n):
        for x in range(n): d.ellipse((x * a + a * .28, y * a + a * .28, x * a + a * .72, y * a + a * .72), fill=255)

FORMEN = {  # name: (breite, höhe, zeichenfunktion)
 'kreis':     (640, 640, lambda d, w, h: d.ellipse((0, 0, w - 1, h - 1), fill=255)),
 'halbkreis': (720, 360, lambda d, w, h: d.pieslice((0, 0, w - 1, h * 2 - 1), 180, 360, fill=255)),
 'klecks':    (700, 620, klecks),
 'welle':     (900, 300, welle),
 'bogen':     (520, 660, lambda d, w, h: (d.pieslice((0, 0, w - 1, w - 1), 180, 360, fill=255), d.rectangle((0, w / 2, w - 1, h - 1), fill=255))),
 'balken':    (900, 150, lambda d, w, h: d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h / 2, fill=255)),
 'karte':     (760, 520, lambda d, w, h: d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h * .09, fill=255)),
 'ecke':      (480, 480, lambda d, w, h: d.pieslice((-w, -h, w - 1, h - 1), 0, 90, fill=255)),
 'ring':      (640, 640, lambda d, w, h: (d.ellipse((0, 0, w - 1, h - 1), fill=255), d.ellipse((w * .17, h * .17, w * .83, h * .83), fill=0))),
 'punkte':    (540, 540, punkte),
}

def verlauf_kreis(c, n=640):
    y, x = np.mgrid[0:n, 0:n]; r = np.hypot(x - n / 2, y - n / 2) / (n / 2)
    al = np.clip(1 - r, 0, 1) ** 1.3 * 235
    return Image.fromarray(np.dstack([np.full((n, n, 3), c, 'uint8'), al.astype('uint8')]), 'RGBA')

def verlauf_band(c, w=900, h=360):
    al = np.tile(np.linspace(225, 0, h)[:, None], (1, w))
    return Image.fromarray(np.dstack([np.full((h, w, 3), c, 'uint8'), al.astype('uint8')]), 'RGBA')

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for fn, c in FARBEN.items():
        for nr, (name, (w, h, z)) in enumerate(FORMEN.items(), 1):
            im = Image.new('RGBA', (w, h), blass(c) + (0,)); im.putalpha(maske(w, h, z))
            im.quantize(colors=64, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(f'{OUT}/{nr:02d}-{name}-{fn}.png', optimize=True)
        verlauf_kreis(blass(c, .75)).save(f'{OUT}/11-verlauf-kreis-{fn}.png', optimize=True)
        verlauf_band(blass(c, .75)).save(f'{OUT}/12-verlauf-band-{fn}.png', optimize=True)
    print(len(os.listdir(OUT)), 'Designelemente in', OUT)
