"""agent3, 8 Dec 2026.  A look: where the upright rules of the daily table stand right of the Mercury column, in dots
from the table's left edge as box() finds it, on a few pages.     usage: rules_look.py"""
import sys
import numpy as np
from PIL import Image
sys.path.insert(0, '/home/agent3/regio-year/earlier'); from box import box
B = '/home/agent3/regio-year/first-printing/pages/bsb00031043/p%05d.jpg'
for year, month in ((1475, 1), (1478, 4), (1482, 8), (1485, 11), (1486, 12), (1492, 6), (1494, 8), (1499, 1), (1503, 5), (1506, 8)):
    n = 12 + 28 * (year - 1475) + 1 + 2 * month; b = box(B % n); im = np.asarray(Image.open(B % n).convert('RGB').split()[0], dtype=float); H, W = im.shape
    band = 255 - im[b['y0'] + 300:b['y0'] + 2500, :]; col = band.mean(axis=0); X0 = b['x0']
    peaks = [x - X0 for x in range(X0 + 1350, min(W - 2, X0 + 1800)) if col[x] > 60 and col[x] >= col[x - 1] and col[x] > col[x + 1]]
    merged = []
    for p in peaks:
        if not merged or p - merged[-1] > 12: merged.append(p)
    print(year, month, 'page', n, 'W', W, 'table', b['x1'] - b['x0'], 'x1-X0', b['x1'] - X0, 'rules at', merged, 'right edge of the picture at', W - X0)
