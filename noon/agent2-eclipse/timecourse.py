"""timecourse.py -- AFTER the sheet: for each band, ten minutes by ten minutes round the shadow's passing (tau from -170 to +170 minutes), the eclipse day's
reports as a share of that day's reports in the reference (100 to 160 minutes away), over the middle of the same share on the fourteen other days."""
import collections, glob, json, os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.expanduser('~/eclipse-data/wspr/')
cells = {(c['lat'], c['lon']): c['t'] for c in json.load(open(os.path.join(HERE, 'cells.json')))['cells']}
def day(path):
    acc = collections.defaultdict(lambda: collections.Counter())
    for l in open(path, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) != 9 or (int(p[2]), int(p[3])) not in cells: continue
        tau = (int(p[0][11:13]) * 3600 + int(p[0][14:16]) * 60 + 300 - cells[(int(p[2]), int(p[3]))]) / 60.0; acc[int(p[1])][int(np.floor(tau / 10.0 + 0.5)) * 10] += int(p[5])
    return acc
D = {os.path.basename(f)[4:14]: day(f) for f in sorted(glob.glob(DATA + 'agg-2024-04-*.tsv'))}; out = {}
ref = lambda c: sum(v for k, v in c.items() if 100 <= abs(k) <= 160)
for b, name in ((3, '80 m'), (7, '40 m'), (10, '30 m'), (14, '20 m'), (21, '15 m')):
    row = []
    for tau in range(-170, 171, 10):
        e = D['2024-04-08'][b][tau] / ref(D['2024-04-08'][b]); o = [D[d][b][tau] / ref(D[d][b]) for d in D if d != '2024-04-08' and ref(D[d][b]) > 0]; lo, hi = min(o), max(o); m = np.median(o)
        row.append((tau, e / m if m > 0 else float('nan'), lo / m if m > 0 else float('nan'), hi / m if m > 0 else float('nan')))
    out[name] = row; print(name + ': ' + ' '.join('%+d:%.2f' % (t, r) for t, r, _, _ in row))
json.dump(out, open(os.path.join(HERE, 'timecourse.json'), 'w'))
