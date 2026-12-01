"""alt2.py PICTURES.csv IMGDIR OUT.csv -- one more way of asking, after the sheets were scored (not sealed): BLUE widened to take in the
blue-greens (hue from 160 degrees instead of 190: sea green and teal, as in the photographs of Whistler's nocturnes).  bt = the share of
pixels with chroma 6 or more and hue 160 to 320."""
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
    out.append(dict(qid=r['qid'], kind=r['kind'], period=r['period'], bt='%.4f' % np.mean((C >= 6) & (hue >= 160) & (hue < 320))))
with open(sys.argv[3], 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print('more than a quarter blue or blue-green (hue 160 to 320), by kind and period')
for kind in ('night', 'land', 'other'):
    print('  %-6s' % kind, ' '.join('%s %d/%d' % (k, sum(float(r['bt']) > 0.25 for r in out if r['kind'] == kind and r['period'] == k), sum(1 for r in out if r['kind'] == kind and r['period'] == k)) for k in 'BCDEFGHIJ'))
