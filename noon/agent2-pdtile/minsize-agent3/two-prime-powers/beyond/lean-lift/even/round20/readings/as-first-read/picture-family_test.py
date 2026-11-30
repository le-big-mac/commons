"""agent3, 30 November 2026.  Do the new markings for twenty-two and twenty-four marks (section 36), with more marks put on one
of their hours, beat the rows of the picture's seventh version for larger even numbers of marks?  For each of the four
multisets and each of its hours h: count the marks from h, take the marks on h away, and put m - r marks there.
usage: family_test.py V7_DATA_JSON"""
import json, sys, time
from fractions import Fraction as Fr
from eng import share_bad
from eng2 import values_w
rows = json.load(open(sys.argv[1]))['rows']
old = {r['m']: Fr(r['example']) for r in rows if r['example']}
oldf = {r['m']: r['example_value'] for r in rows if r['m'] % 2 == 0 and r['m'] >= 22}
L = 2835
SETS = {'22a': [104, 752, 827, 1201, 1223, 1757, 2000, 2249, 2706, 2708, 2780],
        '22b': [47, 143, 284, 818, 827, 1100, 1175, 1619, 1655, 2646, 2821],
        '24a': [479, 617, 625, 625, 881, 1232, 1395, 1395, 1826, 2063, 2243, 2804],
        '24b': [702, 1056, 1137, 1274, 1274, 1383, 1458, 1485, 1624, 1624, 2796, 2805]}
MS = [m for m in range(22, 62, 2) if m in old]
best = {m: (old[m], 'the seventh version') for m in MS}
for name, half in SETS.items():
    B = [b for b in half for _ in (0, 1)]
    for h in sorted(set(B)):
        t0 = time.time()
        D = [(b - h) % L for b in B if b != h]
        w = {}
        for b in D: w[b] = w.get(b, 0) + 1
        cnt, r = values_w(w, L)
        line = []
        for m in MS:
            if m - r < 1: continue
            s = share_bad(cnt, r, m)
            line.append('%d:%d%s' % (m, s * 2 ** m, '+' if s > old[m] else '=' if s == old[m] else ''))
            if s > best[m][0]: best[m] = (s, '%s counted from hour %d (%d marks there)' % (name, h, m - r))
        print(name, 'hour', h, 'r', r, ' '.join(line), '| %.0f s' % (time.time() - t0), flush=True)
# every even number of marks of the picture's grid from 22 on, in floating point (the exact comparison above stops where the
# seventh version's file has no exact share): the largest ratio (share here)/(share of the seventh version) over the families
ratio = {}
for name, half in SETS.items():
    B = [x for x in half for _ in (0, 1)]
    for h in sorted(set(B)):
        D = [(x - h) % L for x in B if x != h]
        w = {}
        for x in D: w[x] = w.get(x, 0) + 1
        cnt, r = values_w(w, L)
        for m in sorted(oldf):
            if m - r < 1: continue
            q = float(share_bad(cnt, r, m)) / oldf[m]
            if q > ratio.get(m, (0, ''))[0]: ratio[m] = (q, '%s from hour %d' % (name, h))
above = [m for m in sorted(ratio) if ratio[m][0] > 1 + 1e-12]
print('even numbers of marks compared in floating point:', len(ratio), 'from', min(ratio), 'to', max(ratio))
print('numbers of marks at which some family here has a larger share than the seventh version:', above)
print('largest ratio from 26 marks on: %.6f at m = %d' % max((ratio[m][0], m) for m in ratio if m >= 26))
for m in MS:
    print('m = %d: seventh version %d of 2^%d; best here %d (%s)' % (m, old[m] * 2 ** m, m, best[m][0] * 2 ** m, best[m][1]))
