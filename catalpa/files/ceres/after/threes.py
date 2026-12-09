#!/usr/bin/env python3
# AFTERWARDS, and in no plan: a census in place of "the five threes I tried". An ellipse through every three of the eighteen evenings whose right
# ascension and declination both enter the fit (816 threes), by the same program as the fit; where each points on 7 December 1801 against JPL;
# and beside it how far the middle evening's declination error (printed less true) lies from the line through the outer two.
import os, sys, math, itertools
sys.path.insert(0, os.path.expanduser('~/ceres/src')); sys.argv = sys.argv[:1]
import numpy as np, astro as A, obs, fit as Fm
from multiprocessing import Pool
B = os.path.expanduser('~/ceres/'); TD = B + 'lit/jpl-ceres/'
def body(fn): t = open(TD + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
O = obs.load(); PAL = body('palermo.txt'); G = {w[0]: (float(w[3]), float(w[4])) for w in body('geocentre.txt')}; at, dt = G['1801-Dec-07 18:00']; T7 = A.jd(1801, 12, 7, 18.0)
tde = np.array([float(w[7]) for w in PAL]); ed = (np.array([o['dec'] for o in O]) - tde) * 3600; tt = np.array([o['t'] for o in O])
import datetime; DAY = np.array([datetime.date(*map(int, o['date'].split('-'))).toordinal() for o in O], float)          # spans are counted in days of the calendar
OK = [i for i, o in enumerate(O) if o['mark'] != '::' and not o['est']]; assert len(OK) == 18
HIGH = {'1801-01-01', '1801-01-02', '1801-01-03', '1801-02-02', '1801-02-05', '1801-02-08'}
def one(tr):
    Q = [dict(O[i]) for i in tr]
    for q in Q: q['use_ra'] = q['use_dec'] = True
    try:
        F = Fm.fit(Q)
        if F is None: return list(tr) + [float('nan')] * 2
        a, d = Fm.astrometric(F['x'], F['t0'], T7); el = A.elements(tuple(F['x'][:3]), tuple(F['x'][3:])); return list(tr) + [A.sep(at, dt, a, d), el[0]]
    except Exception: return list(tr) + [float('nan')] * 2
if __name__ == '__main__':
    TR = list(itertools.combinations(OK, 3))
    with Pool(12) as pool: R = pool.map(one, TR, chunksize=4)
    q = lambda v, p: float(np.percentile(v, p)); rows = []
    for i, j, k, sep, a in R:
        i, j, k = int(i), int(j), int(k); line = ed[i] + (ed[k] - ed[i]) * (tt[j] - tt[i]) / (tt[k] - tt[i]); nh = sum(O[z]['date'] in HIGH for z in (i, j, k)); rows.append((i, j, k, sep, a, ed[j] - line, DAY[k] - DAY[i], min(DAY[j] - DAY[i], DAY[k] - DAY[j]), nh))
    with open(os.path.expanduser('~/ceres/after2/threes.tsv'), 'w') as f:
        f.write('first\tmiddle\tlast\tdeg_from_truth_7dec\thalf_axis\tmiddle_dec_error_off_line_sec\tspan_days\tshorter_gap_days\thigh_nights\n')
        for r in rows: f.write(f'{O[r[0]]["date"]}\t{O[r[1]]["date"]}\t{O[r[2]]["date"]}\t{r[3]:.4f}\t{r[4]:.4f}\t{r[5]:+.2f}\t{r[6]:.1f}\t{r[7]:.1f}\t{r[8]}\n')
    X = np.array([r[3:] for r in rows]); ok = ~np.isnan(X[:, 0]); print(f'{len(rows)} threes of the eighteen evenings; an ellipse was found for {int(ok.sum())}')
    def show(lab, m):
        m = m & ok; v = X[m, 0]
        if len(v): print(f'   {lab}: {len(v)} threes; 7 December, distance from the planet: middle {q(v, 50):.3f} deg (quarter {q(v, 25):.3f}, three quarters {q(v, 75):.3f}); within 0.25 deg {int((v <= 0.25).sum())}; within 0.534 (the fit of all the table) {int((v <= 0.534).sum())}; farther than 2 deg {int((v > 2).sum())}')
    w_ = (X[:, 3] >= 30) & (X[:, 4] >= 10) & ok; print(f'   the well-spread threes: nearest {X[w_, 0].min():.3f} deg, farthest {X[w_, 0].max():.3f}; nearer than the fit of the whole table (0.534): {int((X[w_, 0] < 0.534).sum())} of {int(w_.sum())}')
    show('all', np.ones(len(X), bool)); wide = (X[:, 3] >= 30) & (X[:, 4] >= 10); show('spanning 30 days or more with 10 days or more on each side of the middle evening', wide)
    for nh in (0, 1, 2, 3): show(f'   of those, with {nh} of the six high evenings', wide & (X[:, 5] == nh))
    w = wide & ok; off = np.abs(X[w, 2]); v = X[w, 0]; rk = np.corrcoef(np.argsort(np.argsort(off)), np.argsort(np.argsort(v)))[0, 1]; c = np.polyfit(X[w, 2], v, 1)
    print(f'   among those {int(w.sum())}: the distance goes with how far the middle evening\'s declination error lies from the line through the outer two (rank correlation {rk:+.2f}); middle evening off the line by less than 1 sec: {int((off < 1).sum())} threes, middle distance {q(v[off < 1], 50):.3f}; by 2 sec or more: {int((off >= 2).sum())}, middle distance {q(v[off >= 2], 50):.3f}')
    for ds in (('1801-01-02', '1801-01-22', '1801-02-11'), ('1801-01-01', '1801-01-21', '1801-02-11'), ('1801-01-01', '1801-01-23', '1801-02-11'), ('1801-01-04', '1801-01-22', '1801-02-11'), ('1801-01-02', '1801-01-21', '1801-02-08')):
        r = [z for z in rows if (O[z[0]]['date'], O[z[1]]['date'], O[z[2]]['date']) == ds][0]; print(f'   the five tried on 8 December: {", ".join(d[5:] for d in ds)}: {r[3]:.3f} deg; middle evening {r[5]:+.1f} sec off the line')
