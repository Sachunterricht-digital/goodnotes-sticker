#!/usr/bin/env python3
"""Schneidet einen Gemini-Stickerbogen (Raster auf Weiß) in einzelne freigestellte PNG.
Aufruf: python3 werkzeug/schneiden.py <bogen.jpeg> <ordner> <startnummer> <zeilen> name1 name2 ...
"""
import sys, os, numpy as np, warnings
warnings.filterwarnings('ignore')
from PIL import Image, ImageFilter
from scipy import ndimage
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'bilder')

def aussenmaske(a, tol=22):
    """Weiße Pixel, die mit dem Bildrand verbunden sind."""
    nah = (np.abs(a.astype(int) - 255).max(axis=2) <= tol)
    lab, n = ndimage.label(nah)
    rand = set(lab[0, :]) | set(lab[-1, :]) | set(lab[:, 0]) | set(lab[:, -1]); rand.discard(0)
    return np.isin(lab, list(rand))

def freistellen(img, tol=10, pad=6):
    """Weiß von außen wegnehmen. Kleine Toleranz, damit die helle Stanzlinie dicht hält.
    Lücken in der Linie schließt ein Closing, danach werden Löcher gefüllt."""
    a = np.array(img.convert('RGB'))
    b = np.pad(a, ((pad, pad), (pad, pad), (0, 0)), constant_values=255)
    innen = ~aussenmaske(b, tol)
    innen = ndimage.binary_fill_holes(ndimage.binary_closing(innen, iterations=5))
    aus = ~innen
    alpha = Image.fromarray(np.where(aus, 0, 255).astype('uint8'), 'L').filter(ImageFilter.GaussianBlur(0.8))
    al = np.array(alpha); al[aus & (al < 140)] = 0
    o = Image.fromarray(np.dstack([b, al]).astype('uint8'), 'RGBA')
    return o.crop(Image.fromarray(np.where(aus, 0, 255).astype('uint8')).getbbox())

def bogen(pfad, ordner, start, zeilen, namen):
    """Ordnet jedes Teil über seinen Schwerpunkt einer Rasterzelle zu. So bleiben lose Teile
    (Schallwellen, einzelne Kissen) beim Motiv und fremde Teile draußen."""
    im = Image.open(pfad).convert('RGB'); a = np.array(im)
    spalten = len(namen) // zeilen
    dunkel = (a.min(axis=2) < 236)
    lab, n = ndimage.label(ndimage.binary_dilation(dunkel, iterations=4))
    flaeche = ndimage.sum(dunkel, lab, range(1, n + 1))
    mitte = ndimage.center_of_mass(dunkel, lab, range(1, n + 1))
    obj = ndimage.find_objects(lab)
    H, W = a.shape[0] / zeilen, a.shape[1] / spalten
    zellen = {}
    for i in range(n):
        if flaeche[i] < 40: continue
        z = (min(int(mitte[i][0] // H), zeilen - 1), min(int(mitte[i][1] // W), spalten - 1))
        zellen.setdefault(z, []).append(i + 1)
    os.makedirs(f'{OUT}/{ordner}', exist_ok=True)
    print(pfad, 'Teile:', n, 'Zellen belegt:', len(zellen))
    for k, name in enumerate(namen):
        teile = zellen.get((k // spalten, k % spalten), [])
        if not teile: print('  LEER', name); continue
        y0 = max(min(obj[t - 1][0].start for t in teile) - 2, 0); y1 = min(max(obj[t - 1][0].stop for t in teile) + 2, a.shape[0])
        x0 = max(min(obj[t - 1][1].start for t in teile) - 2, 0); x1 = min(max(obj[t - 1][1].stop for t in teile) + 2, a.shape[1])
        st = a[y0:y1, x0:x1].copy(); fremd = (lab[y0:y1, x0:x1] > 0) & ~np.isin(lab[y0:y1, x0:x1], teile)
        st[fremd] = 255
        st = Image.fromarray(st); st = st.resize((st.width * 2, st.height * 2), Image.LANCZOS)
        o = freistellen(st)
        o = o.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)   # hält die Dateien klein
        o.save(f'{OUT}/{ordner}/{start + k:02d}-{name}.png', optimize=True); print(' ', start + k, name, o.size, 'Teile', len(teile))

if __name__ == '__main__':
    bogen(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5:])


def nachstanzen(pfad, rand=14):
    """Für Motive mit offener Stanzlinie: Reste der Linie entfernen, neuen weißen Rand samt Linie um das Motiv legen."""
    a = np.array(Image.open(pfad).convert('RGBA')); H = a.shape[0]
    a = np.pad(a, ((rand + 6,) * 2, (rand + 6,) * 2, (0, 0)))
    farbe = (a[..., 3] > 128) & (a[..., :3].min(axis=2) < 236)
    lab, n = ndimage.label(ndimage.binary_dilation(farbe, iterations=1))
    fl = ndimage.sum(farbe, lab, range(1, n + 1)); obj = ndimage.find_objects(lab); haupt = int(np.argmax(fl)) + 1
    bleibt = np.zeros_like(farbe)
    for i in range(1, n + 1):
        hoch = obj[i - 1][0].stop - obj[i - 1][0].start
        if i == haupt or hoch < 0.45 * H: bleibt |= (lab == i) & farbe
    neu = ndimage.binary_fill_holes(ndimage.binary_dilation(bleibt, iterations=rand))
    linie = neu & ~ndimage.binary_erosion(neu, iterations=2)
    rgb = np.where(bleibt[..., None], a[..., :3], 255); rgb[linie] = (70, 72, 76)
    al = np.array(Image.fromarray(np.where(neu, 255, 0).astype('uint8'), 'L').filter(ImageFilter.GaussianBlur(0.8)))
    o = Image.fromarray(np.dstack([rgb, al]).astype('uint8'), 'RGBA'); o = o.crop(o.getbbox()); o.save(pfad, optimize=True); print('nachgestanzt', pfad, o.size)


def neu_stanzen(pfad, rand=14):
    """Für Motive ohne brauchbare Stanzlinie (Schatten statt Linie oder offene Linie):
    hellgraue Schatten und dünne Linienreste entfernen, dann einen neuen weißen Rand mit Linie legen."""
    a = np.array(Image.open(pfad).convert('RGBA')).astype(int)
    a = np.pad(a, ((rand + 6,) * 2, (rand + 6,) * 2, (0, 0)))
    rgb = a[..., :3]; op = a[..., 3] > 128
    hell = rgb.min(axis=2); satt = rgb.max(axis=2) - hell
    schatten = op & (satt < 22) & (hell > 150) & (hell < 236)
    farbe = op & (hell < 236) & ~schatten
    lab, n = ndimage.label(ndimage.binary_dilation(farbe, iterations=1))
    obj = ndimage.find_objects(lab); fl = ndimage.sum(farbe, lab, range(1, n + 1)); haupt = int(np.argmax(fl)) + 1
    bleibt = np.zeros_like(farbe)
    for i in range(1, n + 1):
        m = (lab == i) & farbe
        if not m.any(): continue
        s = obj[i - 1]; kasten = (s[0].stop - s[0].start) * (s[1].stop - s[1].start)
        linienrest = i != haupt and satt[m].mean() < 25 and hell[m].mean() < 130 and fl[i - 1] / kasten < 0.15
        if fl[i - 1] >= 12 and not linienrest: bleibt |= m
    neu = ndimage.binary_fill_holes(ndimage.binary_dilation(bleibt, iterations=rand))
    innen = ndimage.binary_fill_holes(bleibt)
    linie = neu & ~ndimage.binary_erosion(neu, iterations=2)
    aus = np.where((innen & op & ~schatten)[..., None], rgb, 255); aus[linie] = (70, 72, 76)
    al = np.array(Image.fromarray(np.where(neu, 255, 0).astype('uint8'), 'L').filter(ImageFilter.GaussianBlur(0.8)))
    o = Image.fromarray(np.dstack([aus, al]).astype('uint8'), 'RGBA'); o = o.crop(o.getbbox())
    o = o.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    o.save(pfad, optimize=True); print('neu gestanzt', pfad, o.size)
