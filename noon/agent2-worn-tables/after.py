"""after.py TONES.csv TABLES.csv [SETFILE] -- looks that come AFTER the sheet is scored (nothing here is on the sheet).
(1) Each side of the opening on its own: the slope of L on x for odd leaves and for even leaves of every long table of logarithms (two cameras:
    two series), and how the two agree over the copies.
(2) Where on the page: for the copies with a grade of 1 or more, the nine parts' lightness at the table's end less at its head, the page turned so
    that the gutter is always on the left (the gutter's side of a leaf is the darker of its two outer columns, taken over the copy's leaves of that side)."""
import csv, math, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import analysis as A
tones, tables = sys.argv[1], sys.argv[2]; only = set(open(sys.argv[3]).read().split()) if len(sys.argv) > 3 else None
T = {r['identifier']: r for r in csv.DictReader(open(tables)) if r['found'] == 'table'}
by = {}
for r in csv.DictReader(open(tones)):
    if only is None or r['identifier'] in only: by.setdefault(r['identifier'], []).append(r)
pairs = []; parts = []
for it, rows in by.items():
    t = T.get(it)
    if not t or t['kind'] != 'log' or int(t['hits']) < 24: continue
    tb = [r for r in rows if r['role'] == 'table']
    if len(tb) < 12: continue
    sl = {}
    for p in (0, 1):
        s = [r for r in tb if int(r['leaf']) % 2 == p]
        if len(s) >= 8:
            x = np.array([100000 / float(r['argument']) for r in s]); L = np.array([float(r['L']) for r in s])
            if x.max() - x.min() > 0.5: sl[p] = A.slope(x, L, np.zeros(len(x)))
    if len(sl) == 2: pairs.append((it, sl[0], sl[1]))
    # nine parts, end less head, gutter on the left
    acc = []
    for p in (0, 1):
        s = [r for r in tb if int(r['leaf']) % 2 == p]
        if len(s) < 8: continue
        G = np.array([[float(r['g%d' % k]) for k in range(1, 10)] for r in s]).reshape(-1, 3, 3); x = np.array([100000 / float(r['argument']) for r in s])
        if G[:, :, 0].mean() > G[:, :, 2].mean(): G = G[:, :, ::-1]             # the darker outer column is the gutter: put it on the left
        hd, en = G[x >= 0.5], G[x < 1 / 7]
        if len(hd) >= 2 and len(en) >= 2: acc.append(en.mean(0) - hd.mean(0))
    if acc:
        d = np.mean(acc, 0)
        if d.mean() >= 1.0: parts.append((it, d))
print('(1) the two sides: %d copies with both' % len(pairs))
if len(pairs) >= 3:
    a = np.array([p[1] for p in pairs]); b = np.array([p[2] for p in pairs])
    print('    slopes of even leaves and of odd leaves: correlation %.2f; both below nought in %d, both above in %d, of unlike sign in %d' % (np.corrcoef(a, b)[0, 1], ((a < 0) & (b < 0)).sum(), ((a > 0) & (b > 0)).sum(), ((a < 0) != (b < 0)).sum()))
    for it, u, v in pairs[:12]: print('    %-30s even %+6.2f  odd %+6.2f' % (it[:30], u, v))
print('(2) where on the page: %d copies whose nine parts are lighter at the end than at the head by 1 or more on average' % len(parts))
if parts:
    M = np.mean([d for _, d in parts], 0)
    print('    end less head, gutter at the left; rows from the top:')
    for r in range(3): print('      ' + '  '.join('%+5.2f' % M[r, c] for c in range(3)))
