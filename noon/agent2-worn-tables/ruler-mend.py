"""ruler-mend.py BETA SEED -- a ruler through mend.py: plant a known fall in made-up tones for the first set's very pictures, with the numbering
fault in it, and read what the mended and the sealed analyses give back.
The made-up world: the finder's chain is taken as true of the OCR entries; the picture fetched as leaf p shows OCR entry p - shift (shift.txt:
1 in the scans whose pictures are numbered from 1).  A picture that shows a table page with argument m is darker by BETA * 100000 / m; every copy
has its own paper, a level for each camera side, and noise of 0.5 from leaf to leaf.  Nothing else is planted.
Printed: the median slope and how many copies have a slope below nought, by the mended analysis (mend.copies, which knows the shift) and by the
sealed one (analysis.copies, which does not), for the scans numbered from 0 and from 1 apart.  The planted slope is -BETA."""
import csv, os, re, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import mend as M, analysis as A
beta, seed = float(sys.argv[1]), int(sys.argv[2]); W = '/home/agent2/wear/'; root = '/home/agent2/wear-data/items'; rng = np.random.default_rng(seed)
T = {r['identifier']: r for r in csv.DictReader(open(W + 'tables.csv')) if r['found'] == 'table'}
out = '/tmp/wear-ruler-mend-%d.csv' % seed; rows = list(csv.DictReader(open(W + 'tones-1.csv')))
shift = {}
with open(out, 'w', newline='') as f:
    w = csv.writer(f); w.writerow(list(rows[0].keys())); base = {}
    for r in rows:
        it = r['identifier']; t = T[it]
        if it not in base:
            sh = int(open(os.path.join(root, it, 'shift.txt')).read().split()[0]); s = int(t['step']); arg = {}
            for q in t['runs'].split(';'):
                o, a, b, h = [int(v) for v in re.fullmatch(r'(-?\d+):(\d+)-(\d+):(\d+)', q).groups()]
                for leaf in range(a, b + 1): arg[leaf] = o + s * leaf
            base[it] = (rng.normal(85, 4), rng.normal(0, 1.2), sh, arg); shift[it] = sh
        b0, side, sh, arg = base[it]; p = int(r['leaf']); L = b0 + (side if p % 2 else -side) + rng.normal(0, 0.5)
        e = p - sh
        if e in arg and arg[e] >= 100000: L -= beta * 100000 / arg[e]
        row = dict(r); row['L'] = '%.3f' % L; row['a'] = '-2.0'; row['b'] = '15.0'
        for k in range(1, 10): row['g%d' % k] = '%.3f' % L
        w.writerow([row[k] for k in rows[0].keys()])
Cm = M.copies(out, W + 'tables.csv', root, W + 'set-test.txt', cands=W + 'candidates.csv', anchors=W + 'anchors-1.csv')
Cs = [c for c in A.copies(out, W + 'tables.csv') if c['identifier'] in shift and not c['pilot'] and T[c['identifier']]['kind'] == 'log']
print('planted slope %+.2f in every copy; %d copies by the mended analysis, %d by the sealed one' % (-beta, len(Cm), len(Cs)))
for name, C in (('mended', [c for c in Cm if c['kind'] == 'log']), ('sealed', Cs)):
    for sh in (0, 1):
        v = [c['slope'] for c in C if shift[c['identifier']] == sh]
        print('   %s analysis, scans numbered from %d: %d copies; median slope %+.2f; below nought in %d' % (name, sh, len(v), float(np.median(v)), sum(x < 0 for x in v)))
os.remove(out)
