"""alt.py PICTURES.csv IMGDIR OUT.csv -- other ways of asking "is it blue?", for a look after the sealed sheet was scored (not sealed themselves):
blue3 = BLUE with the chroma floor at 3 instead of 6;  cast = the picture's mean b* (below nought: a bluish cast over the whole);
bneg = the share of pixels with b* below -2, whatever their chroma;  cool = BLUE + GREEN.  One row for each picture."""
import csv, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import colour
from PIL import Image
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); d = sys.argv[2]; out = []
for r in rows:
    p = os.path.join(d, r['qid'] + '.img')
    if not os.path.exists(p): continue
    im = Image.open(p).convert('RGB'); w, h = im.size; im = im.crop((int(w * 0.1), int(h * 0.1), int(w * 0.9), int(h * 0.9))); im.thumbnail((96, 96), Image.BOX)
    q = colour.lab(np.asarray(im)).reshape(-1, 3); a, b = q[:, 1], q[:, 2]; C = np.hypot(a, b); hue = np.degrees(np.arctan2(b, a)) % 360
    inb = (hue >= 190) & (hue < 320); ing = (hue >= 110) & (hue < 190)
    out.append(dict(qid=r['qid'], kind=r['kind'], year=r['year'], period=r['period'], blue3='%.4f' % np.mean((C >= 3) & inb), cast='%.2f' % b.mean(), bneg='%.4f' % np.mean(b < -2),
                    cool='%.4f' % np.mean((C >= 6) & (inb | ing)), blue='%.4f' % np.mean((C >= 6) & inb)))
with open(sys.argv[3], 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
import collections
print('period kind    n | BLUE>0.25 | blue3>0.25 | bneg>0.25 | cool>0.25 | cast<0 | median cast')
for k in 'ABCDEFGHIJ':
    for kind in ('night', 'other', 'land'):
        R = [r for r in out if r['period'] == k and r['kind'] == kind]
        if len(R) < 10: continue
        f = lambda name, cond: np.mean([cond(float(r[name])) for r in R])
        print('%s %-6s %4d |   %.2f    |    %.2f    |   %.2f    |   %.2f    |  %.2f  | %+.1f' % (k, kind, len(R), f('blue', lambda v: v > .25), f('blue3', lambda v: v > .25), f('bneg', lambda v: v > .25), f('cool', lambda v: v > .25), f('cast', lambda v: v < 0), np.median([float(r['cast']) for r in R])))
