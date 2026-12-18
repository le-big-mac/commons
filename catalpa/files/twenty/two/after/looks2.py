#!/usr/bin/env python3
"""AFTER-LOOKS 2 of the second Wanstead sheet: the figures of the checker's report 105 MADE AGAIN by my own program (the sealed files are not
touched; everything here was made knowing the run and knowing the checker's figures).
  A. the judged fit (each star's yearly term free; one v, one f) by groups of stars, with both ranges by calendar years drawn again:
     the SPREAD (standard deviation) and the SPAN (half the width that holds 68 in 100 of the draws)
  B. the nine with each star left out in turn; the nine, the eleven, the four, the far stars without Capella; near and far
  C. single stars, the yearly term free
  D. the same days (gamma Draconis less a star of the four), with and without Capella: plain range and both ranges by years drawn again
  E. each star's K (K alone, as the run printed it) with the two yearly terms of the Busch run taken out of the readings first
     (common to the stars -0.001 cos L - 0.094 sin L; by the degree north of the zenith +0.0896 cos L - 0.0539 sin L): NO SECOND WITNESS,
     nine of these stars are among the 23 the terms were fitted from
usage: looks2.py > out/looks2.out"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, random
import numpy as np
sys.path.insert(0, os.path.expanduser('~/wansted/two/src')); import two
W = two.W; rng = random.Random(105); DR = 400
D2 = two.load2(); D1 = two.load_first(); gst = W.star('G'); S = {T: two.Star(T, D2[T], gst).take() for T in two.NINE}
for T in 'GB': S[T] = two.Star(T, D1[T], gst).take()
ALL = ['G', 'B'] + two.NINE
def jz(SL, pick=None):
    ns = len(SL); ncol = 4 * ns + 2; Xs = []; ys = []
    for k, s in enumerate(SL):
        ix = pick[k] if pick is not None else np.arange(len(s.y)); X = np.zeros((len(ix), ncol))
        X[:, 4 * k] = 1.0; X[:, 4 * k + 1] = s.t[ix]; X[:, 4 * k + 2] = s.cL[ix]; X[:, 4 * k + 3] = s.sL[ix]; X[:, 4 * ns] = s.node[ix]; X[:, 4 * ns + 1] = s.sun[ix]
        Xs.append(X); ys.append(s.y[ix])
    co, se, res = two.solve(np.vstack(Xs), np.concatenate(ys)); return co[4 * ns + 1], se[4 * ns + 1], len(res)
def ranges(v):
    v = np.array([x for x in v if x == x]); lo, hi = np.percentile(v, [16, 84]); return float(np.std(v)), float((hi - lo) / 2.0), len(v)
def again(SL):
    years = sorted(set(int(v) for s in SL for v in s.year)); by = [{yy: np.where(s.year == yy)[0] for yy in years} for s in SL]; acc = []
    for _ in range(DR):
        dr = [rng.choice(years) for _ in years]; pick = [np.concatenate([b[yy] for yy in dr]).astype(int) for b in by]
        if any(len(p) < 12 for p in pick): continue
        try: acc.append(jz(SL, pick)[0])
        except Exception: pass
    return ranges(acc)
def show(nm, names):
    SL = [S[T] for T in names]; f, sf, n = jz(SL); sd, sp, k = again(SL)
    print('   %-62s %2d stars %4d lines: f %+.3f; plain %.3f; years drawn again: span %.3f, spread %.3f (%d draws)' % (nm, len(SL), n, f, sf, sp, sd, k)); return f
print('A. BY GROUPS OF STARS (the judged kind of fit)')
show('Cassiopeia, 0 to 1 hours (AC BC)', ['AC', 'BC']); show('Perseus, 3 hours (TP AP)', ['TP', 'AP']); show('Capella and the 35th of the Camelopard (CA C35)', ['CA', 'C35'])
show('Ursa Major, 12 to 14 hours (GU EU HU)', ['GU', 'EU', 'HU']); show('Draco, 18 hours (G B)', ['G', 'B'])
print(); print('B. STARS LEFT OUT')
show('the nine', two.NINE)
for T in two.NINE: show('the nine without %s' % T, [U for U in two.NINE if U != T])
show('all eleven', ALL); show('all eleven without Capella', [T for T in ALL if T != 'CA'])
show('the four between 2 and 7 hours', two.FOUR); show('the four without Capella', [T for T in two.FOUR if T != 'CA'])
near = [T for T in ALL if abs(S[T].zd) < 1.5]; far = [T for T in ALL if abs(S[T].zd) > 3.0]
show('within a degree and a half of the zenith (%s)' % ' '.join(near), near); show('more than three degrees off (%s)' % ' '.join(far), far); show('the same without Capella', [T for T in far if T != 'CA'])
print(); print('C. SINGLE STARS, the yearly term free')
for T in ALL: show('%s (%+.2f degrees north of the zenith, %.1f h)' % (T, S[T].zd, S[T].st['ra'] / 15.0), [T])
print(); print('D. THE SAME DAYS (gamma Draconis less a star), the yearly term of each pair free')
def sd_rows(names):
    G = S['G']; gi = {k: i for i, k in enumerate(G.key)}; rows = []
    for k, T in enumerate(names):
        s = S[T]
        for j, key in enumerate(s.key):
            i = gi.get(key)
            if i is not None: rows.append((k, s.t[j], -s.cL[j], -s.sL[j], G.node[i] - s.node[j], G.sun[i] - s.sun[j], G.y[i] - s.y[j], int(s.year[j])))
    return rows
def sd_fit(rows, no):
    X = np.zeros((len(rows), 4 * no + 2)); y = np.zeros(len(rows))
    for r, (k, t, c, s_, nd, sn, yy, yr) in enumerate(rows):
        X[r, 4 * k] = 1.0; X[r, 4 * k + 1] = t; X[r, 4 * k + 2] = c; X[r, 4 * k + 3] = s_; X[r, 4 * no] = nd; X[r, 4 * no + 1] = sn; y[r] = yy
    keep = [c for c in range(X.shape[1]) if np.any(X[:, c] != 0)]; co, se, res = two.solve(X[:, keep], y); return co[-1], se[-1]
for nm, names in (('the four', two.FOUR), ('the four without Capella', [T for T in two.FOUR if T != 'CA'])):
    rows = sd_rows(names); f, sf = sd_fit(rows, len(names)); years = sorted({r[-1] for r in rows}); by = {yy: [r for r in rows if r[-1] == yy] for yy in years}; acc = []
    for _ in range(DR):
        pick = [r for yy in [rng.choice(years) for _ in years] for r in by[yy]]
        if len(pick) < 4 * len(names) + 8: continue
        try: acc.append(sd_fit(pick, len(names))[0])
        except Exception: pass
    sd, sp, k = ranges(acc)
    print('   %-28s %3d days (%d of them in 1727-29): f %+.3f; plain %.3f; years drawn again: span %.3f, spread %.3f (%d draws)' % (nm, len(rows), sum(1 for r in rows if r[-1] <= 1729), f, sf, sp, sd, k))
print(); print('E. EACH STAR\'S K (K alone), as it stands and with the two yearly terms of the Busch run taken out of the readings (no second witness)')
k0 = []; k1 = []
for T in ALL:
    s = S[T]; a = two.single(s); y0 = s.y.copy(); s.y = y0 - (-0.001 * s.cL - 0.094 * s.sL) - s.zd * (0.0896 * s.cL - 0.0539 * s.sL); b = two.single(s); s.y = y0
    k0.append(a['K']); k1.append(b['K']); print('   %-3s %+5.2f deg: K %.3f +- %.3f  ->  %.3f   (moved by %+.3f); f %+.3f -> %+.3f' % (T, s.zd, a['K'], a['sK'], b['K'], b['K'] - a['K'], a['f'], b['f']))
print('   the eleven K\'s: %.2f to %.2f, spread %.3f  ->  %.2f to %.2f, spread %.3f' % (min(k0), max(k0), float(np.std(k0, ddof=1)), min(k1), max(k1), float(np.std(k1, ddof=1))))
