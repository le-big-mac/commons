"""after3.py -- after the referee's first part (2 December): three things scored a second way, beside the sealed way.
(a) One copy's arguments mended: the chain that findtable.py made for Shortrede's table of antilogarithms (logarithmictable00shorrich) has a middle
    run of twelve leaves (205 to 216) whose arguments are not in step with the runs before and after it.  Mended: those twelve leaves get arguments
    evenly between leaf 204's and leaf 217's.  Line 9 scored again.
(b) Bleached scans left out: a scan whose table leaves have a median L of 97 or more is paper photographed to white; it can show no darkening.
    Lines 1 and 8 again without them.
(c) The leaves before the table, with covers and boards out: line 4 again with the MEDIAN over a copy's before-leaves (the referee's way), and
    again with the mean over before-leaves that are numbered 5 or more and have L of 50 or more."""
import csv, math, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import analysis as A, score1 as S
W = '/home/agent2/wear/'; test = set(open(W + 'set-test.txt').read().split())
rows = list(csv.DictReader(open(W + 'tones-1.csv'))); T = {r['identifier']: r for r in csv.DictReader(open(W + 'tables.csv')) if r['found'] == 'table'}
# (a)
sh = 'logarithmictable00shorrich'; a204 = [float(r['argument']) for r in rows if r['identifier'] == sh and r['leaf'] == '204'][0]; a217 = [float(r['argument']) for r in rows if r['identifier'] == sh and r['leaf'] == '217'][0]
def grade_of(it, mend):
    tb = [r for r in rows if r['identifier'] == it and r['role'] == 'table']
    arg = [(a204 + (int(r['leaf']) - 204) * (a217 - a204) / 13) if mend and 205 <= int(r['leaf']) <= 216 else float(r['argument']) for r in tb]
    x = 100000 / np.array(arg); L = np.array([float(r['L']) for r in tb]); par = np.array([int(r['leaf']) % 2 for r in tb]); lev, eff = A.levels(x, L, par)
    return eff[4] - eff[0], A.slope(x, L, par)
g0, s0 = grade_of(sh, False); g1, s1 = grade_of(sh, True)
C = S.load(W + 'copies-1.csv', W + 'set-test.txt'); Sh = S.load(W + 'copies-1.csv', W + 'set-test.txt', 'short'); An = S.load(W + 'copies-1.csv', W + 'set-test.txt', 'antilog')
gl = S.med([c['grade'] for c in C if not math.isnan(c['grade'])]); ga = [g1 if c['identifier'] == sh else c['grade'] for c in An]
print('(a) Shortrede as sealed: grade %+.2f, slope %+.2f; mended: grade %+.2f, slope %+.2f.  Line 9 mended: grades %s, median %+.2f against %.2f for the long tables: %s' % (g0, s0, g1, s1, ' '.join('%+.2f' % v for v in ga), S.med(ga), gl, 'HELD' if gl > 0 and S.med(ga) < gl / 2 else 'FAILED'))
# (b)
medL = {}
for r in rows:
    if r['role'] == 'table': medL.setdefault(r['identifier'], []).append(float(r['L']))
medL = {k: float(np.median(v)) for k, v in medL.items()}
for name, V in (('long', C), ('short', Sh)):
    keep = [c for c in V if medL[c['identifier']] < 97]; out = [c for c in V if medL[c['identifier']] >= 97]
    print('(b) %s tables: %d bleached (median L of 97 or more), of which %d had a slope below nought; without them %d of %d have the head darker (%.2f); as sealed %d of %d' % (name, len(out), sum(c['slope'] < 0 for c in out), sum(c['slope'] < 0 for c in keep), len(keep), sum(c['slope'] < 0 for c in keep) / len(keep), sum(c['slope'] < 0 for c in V), len(V)))
# (c)
by = {}
for r in rows: by.setdefault(r['identifier'], []).append(r)
def before(it, how):
    tb = [r for r in by[it] if r['role'] == 'table']; x = 100000 / np.array([float(r['argument']) for r in tb]); L = np.array([float(r['L']) for r in tb]); par = np.array([int(r['leaf']) % 2 for r in tb]); lev, eff = A.levels(x, L, par)
    bf = [r for r in by[it] if r['role'] == 'before' and int(r['leaf']) % 2 in lev]
    if how == 'clean': bf = [r for r in bf if int(r['leaf']) >= 5 and float(r['L']) >= 50]
    v = [float(r['L']) - lev[int(r['leaf']) % 2] for r in bf]
    if len(v) < 4 or math.isnan(eff[0]): return float('nan')
    return float(np.median(v)) if how == 'median' else float(np.mean(v))
for how, label in (('mean', 'as sealed (the mean over all before-leaves)'), ('median', 'the median over the before-leaves'), ('clean', 'the mean over before-leaves numbered 5 or more with L of 50 or more')):
    B = {c['identifier']: before(c['identifier'], how) for c in C}
    flat = [B[c['identifier']] for c in C if not math.isnan(B[c['identifier']]) and not math.isnan(c['grade']) and abs(c['grade']) < 0.5]
    steep = [c for c in C if not math.isnan(B[c['identifier']]) and not math.isnan(c['grade']) and c['grade'] >= 1.0]
    ink = S.med(flat); r = [(B[c['identifier']] - ink) / c['grade'] for c in steep]
    print('(c) %s: ink %.2f from %d flat copies; over %d copies with a grade of 1 or more the median of (before - ink) / grade = %.2f; above nought in %d, at or above 0.5 in %d: line 4 %s' % (label, ink, len(flat), len(steep), S.med(r), sum(v > 0 for v in r), sum(v >= 0.5 for v in r), 'HELD' if S.med(r) >= 0.5 else 'FAILED'))
