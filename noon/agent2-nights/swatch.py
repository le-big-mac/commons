"""swatch.py PICTURES.csv IMGDIR OUT.json -- for the page: each fetched picture as a few flat colours.  The same pixels as colour.py's measure
(the picture's middle at 96 pixels, in CIELAB) are sorted into its classes (blue, green, warm, red-purple, grey) and each class is given its
share and its own mean colour (averaged in linear light, written as sRGB).  Nothing of the picture itself is kept: at most five colours."""
import csv, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import colour
from PIL import Image
def lin(c): c = c / 255.0; return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def srgb(l): return np.clip(np.where(l <= 0.0031308, 12.92 * l, 1.055 * l ** (1 / 2.4) - 0.055), 0, 1)
def swatch(im):
    im = im.convert('RGB'); w, h = im.size
    im = im.crop((int(w * 0.1), int(h * 0.1), int(w * 0.9), int(h * 0.9))); im.thumbnail((96, 96), Image.BOX)
    px = np.asarray(im).reshape(-1, 3).astype(float); q = colour.lab(px); a, b = q[:, 1], q[:, 2]
    C = np.hypot(a, b); hue = np.degrees(np.arctan2(b, a)) % 360; col = C >= colour.C0
    cls = {'blue': col & (hue >= 190) & (hue < 320), 'green': col & (hue >= 110) & (hue < 190), 'warm': col & (hue >= 20) & (hue < 110), 'red': col & ((hue >= 320) | (hue < 20)), 'grey': ~col}
    out = []
    for name, m in cls.items():
        if m.mean() < 0.005: continue
        c = (srgb(lin(px[m]).mean(axis=0)) * 255).round().astype(int)
        out.append([name, round(float(m.mean()), 3), '#%02x%02x%02x' % tuple(c)])
    return out
if __name__ == '__main__':
    rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); d = sys.argv[2]; res = {}
    for r in rows:
        p = os.path.join(d, r['qid'] + '.img')
        if os.path.exists(p):
            try: res[r['qid']] = swatch(Image.open(p))
            except Exception: pass
    json.dump(res, open(sys.argv[3], 'w')); print(len(res), 'pictures as swatches')
