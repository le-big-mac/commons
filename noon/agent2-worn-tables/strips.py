"""strips.py TONES.csv TABLES.csv OUT.png [GAIN] -- for my own look: every copy as a strip, one cell a fetched leaf (before | table | after), its
grey the leaf's lightness less the copy's median over its table leaves of the same side, times GAIN (so that a unit of lightness can be seen)."""
import csv, sys
import numpy as np
from PIL import Image, ImageDraw
tones, tables, out = sys.argv[1:4]; gain = float(sys.argv[4]) if len(sys.argv) > 4 else 12
by = {}
for r in csv.DictReader(open(tones)): by.setdefault(r['identifier'], []).append(r)
ids = sorted(by, key=lambda it: it); CW, CH, X0 = 5, 14, 190
S = Image.new('RGB', (X0 + 112 * CW + 20, len(ids) * (CH + 3) + 20), (255, 255, 255)); d = ImageDraw.Draw(S)
for k, it in enumerate(ids):
    rows = by[it]; y = 10 + k * (CH + 3); d.text((2, y + 1), it[:30], fill=(0, 0, 0))
    med = {}
    for p in (0, 1):
        v = [float(r['L']) for r in rows if r['role'] == 'table' and int(r['leaf']) % 2 == p]
        if v: med[p] = float(np.median(v))
    x = X0
    for role in ('before', 'table', 'after'):
        rr = sorted((r for r in rows if r['role'] == role), key=lambda r: int(r['leaf']))
        for r in rr:
            p = int(r['leaf']) % 2
            if p not in med: continue
            g = int(max(0, min(255, 200 + gain * (float(r['L']) - med[p])))); d.rectangle([x, y, x + CW - 1, y + CH - 1], fill=(g, g, g)); x += CW
        x += 6
S.save(out); print(S.size)
