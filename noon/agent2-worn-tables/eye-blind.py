"""eye-blind.py ROOT PLAN.csv COPIES.csv SETFILE OUTDIR KEYFILE -- sheets for a blind eye: for sixteen copies (the eight long tables of logarithms
with the largest grade, four with a grade nearest nought, the two with the most negative grade, and the two tables of antilogarithms with the most
leaves), six leaves from the head of the table and six from its end, as two rows A and B in an order drawn at random (seed 20261202), small enough
(150 pixels a leaf) that the figures cannot be read, the copies in random order and named only by a number.  The key goes to KEYFILE, outside the
folder the reader sees."""
import csv, math, os, random, sys
from PIL import Image, ImageDraw
root, plan, copies, setf, outdir, keyfile = sys.argv[1:7]
only = set(open(setf).read().split()); R = [r for r in csv.DictReader(open(copies)) if r['identifier'] in only and not r['pilot']]
lg = [r for r in R if r['kind'] == 'log' and int(r['hits']) >= 24 and r['grade'] != 'nan']
lg.sort(key=lambda r: float(r['grade']))
pick = lg[-8:] + sorted(lg, key=lambda r: abs(float(r['grade'])))[:4] + lg[:2] + sorted([r for r in R if r['kind'] == 'antilog'], key=lambda r: -int(r['n']))[:2]
rng = random.Random(20261202); rng.shuffle(pick)
P = {}
for r in csv.DictReader(open(plan)): P.setdefault(r['identifier'], []).append(r)
w = 150
with open(keyfile, 'w') as kf:
    kf.write('sheet,identifier,kind,grade,row_A_is\n')
    for k, c in enumerate(pick, 1):
        it = c['identifier']; rows = [r for r in P[it] if r['role'] == 'table' and os.path.exists(os.path.join(root, it, 'pages', 'leaf%04d.jpg' % int(r['leaf'])))]
        head, end = rows[:6], rows[-6:]; a_is_head = rng.random() < 0.5; order = (head, end) if a_is_head else (end, head)
        ims = [[Image.open(os.path.join(root, it, 'pages', 'leaf%04d.jpg' % int(r['leaf']))).convert('RGB') for r in row] for row in order]
        ims = [[im.resize((w, round(im.height * w / im.width)), Image.BOX) for im in row] for row in ims]
        H = max(im.height for row in ims for im in row) + 6; S = Image.new('RGB', (30 + 6 * (w + 4), 2 * H + 6), (128, 128, 128)); d = ImageDraw.Draw(S)
        for j, row in enumerate(ims):
            d.text((8, j * H + H // 2), 'AB'[j], fill=(255, 255, 255))
            for i, im in enumerate(row): S.paste(im, (30 + i * (w + 4), j * H + 3))
        S.save(os.path.join(outdir, 'eye-%02d.png' % k))
        kf.write('%d,%s,%s,%s,%s\n' % (k, it, c['kind'], c['grade'], 'head' if a_is_head else 'end'))
print(len(pick), 'sheets')
