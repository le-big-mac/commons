#!/usr/bin/env python3
"""AFTER-LOOKS 1 of the second Wanstead sheet (made after the sealed run of 12:43 UTC, 16 Dec 2026, knowing its result: f stands above one
in the nine stars and well above in the four; the sealed files are not touched). The checker's report 102 named, before the run, the thing
that could feign or hide the nodding away from the zenith: a twice-yearly term in proportion to the zenith distance. Here:
  1. the joint fit (each star's yearly term free) for the stars within a degree and a half of the zenith and for those more than three off;
  2. the same fits with one more term, the same for all stars: z x (p cos 2L + q sin 2L), z the star's distance north of the zenith in
     degrees and L the Sun's longitude; f beside p and q;
  3. each star's own f again, with what such a term at the fitted p and q would add to it.
Ranges: plain, and calendar years drawn again (200 draws).                                          usage: looks1.py > out/looks1.out"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, random
import numpy as np
sys.path.insert(0, os.path.expanduser('~/wansted/two/src')); import two
W = two.W; rng = random.Random(1869)
D2 = two.load2(); D1 = two.load_first(); gst = W.star('G'); S = {T: two.Star(T, D2[T], gst).take() for T in two.NINE}
for T in 'GB': S[T] = two.Star(T, D1[T], gst).take()
ALL = ['G', 'B'] + two.NINE
def jz(SL, zterm=False, pick=None):
    """the judged joint fit (constant, line, yearly term for each star; one v, one f), with the term z (p cos 2L + q sin 2L) if asked"""
    ns = len(SL); ncol = 4 * ns + 2 + (2 if zterm else 0); Xs = []; ys = []
    for k, s in enumerate(SL):
        ix = pick[k] if pick is not None else np.arange(len(s.y)); X = np.zeros((len(ix), ncol))
        X[:, 4 * k] = 1.0; X[:, 4 * k + 1] = s.t[ix]; X[:, 4 * k + 2] = s.cL[ix]; X[:, 4 * k + 3] = s.sL[ix]; X[:, 4 * ns] = s.node[ix]; X[:, 4 * ns + 1] = s.sun[ix]
        if zterm: X[:, 4 * ns + 2] = s.zd * (s.cL[ix] ** 2 - s.sL[ix] ** 2); X[:, 4 * ns + 3] = s.zd * 2 * s.sL[ix] * s.cL[ix]
        Xs.append(X); ys.append(s.y[ix])
    co, se, res = two.solve(np.vstack(Xs), np.concatenate(ys))
    r = dict(f=co[4 * ns + 1], sf=se[4 * ns + 1], v=co[4 * ns], rms=float(np.sqrt(np.mean(res ** 2))), n=len(res))
    if zterm: r.update(p=co[4 * ns + 2], sp=se[4 * ns + 2], q=co[4 * ns + 3], sq=se[4 * ns + 3])
    return r
def again(SL, zterm, draws=200):
    years = sorted(set(int(v) for s in SL for v in s.year)); by = [{yy: np.where(s.year == yy)[0] for yy in years} for s in SL]; acc = []
    for _ in range(draws):
        dr = [rng.choice(years) for _ in years]; pick = [np.concatenate([b[yy] for yy in dr]).astype(int) for b in by]
        if any(len(p) < 12 for p in pick): continue
        r = jz(SL, zterm, pick); acc.append((r['f'], r.get('p', 0.0), r.get('q', 0.0)))
    a = np.array(acc); return a.std(axis=0), len(a)
def show(nm, names, zterm=False):
    SL = [S[T] for T in names]; r = jz(SL, zterm); sd, n = again(SL, zterm)
    t = '%-58s (%d stars, %4d lines): f %+.3f, years drawn again +- %.3f (plain %.3f)' % (nm, len(SL), r['n'], r['f'], sd[0], r['sf'])
    if zterm: t += '; by the degree: p %+.4f +- %.4f (plain %.4f) on cos 2L, q %+.4f +- %.4f (plain %.4f) on sin 2L' % (r['p'], sd[1], r['sp'], r['q'], sd[2], r['sq'])
    print(t + '; leftovers %.3f' % r['rms']); return r
near = [T for T in ALL if abs(S[T].zd) < 1.5]; far = [T for T in ALL if abs(S[T].zd) > 3.0]
print('1. NEAR AND FAR FROM THE ZENITH (the judged kind of fit)')
show('within a degree and a half of the zenith (%s)' % ' '.join(near), near); show('the same without gamma and beta Draconis', [T for T in near if T not in 'GB'])
show('more than three degrees off (%s)' % ' '.join(far), far); show('all eleven', ALL); show('the nine', two.NINE)
print(); print('2. WITH A TWICE-YEARLY TERM IN PROPORTION TO THE ZENITH DISTANCE, the same for all stars')
r11 = show('all eleven', ALL, True); show('the nine', two.NINE, True); show('all eleven without Capella', [T for T in ALL if T != 'CA'], True); show('the far stars and alpha Persei', far + ['AP'], True)
show('the four between 2 and 7 hours', two.FOUR, True)
print(); print('3. STAR BY STAR: its own f (K alone, as the run printed it), and what the term of the eleven-star fit would add to a star so placed')
for T in ALL:
    s = S[T]; o = two.single(s)
    # what z (p cos 2L + q sin 2L) does to this star's f: fit the term itself as if it were the star's readings
    X = np.column_stack([np.ones(len(s.y)), s.t, s.u, s.node, s.sun]); term = s.zd * (r11['p'] * (s.cL ** 2 - s.sL ** 2) + r11['q'] * 2 * s.sL * s.cL); co = np.linalg.lstsq(X, term, rcond=None)[0]
    print('   %-3s %+5.2f deg, %4.1f h: f %+.3f +- %.3f; the term would add %+.3f; f less that %+.3f' % (T, s.zd, s.st['ra'] / 15.0, o['f'], o['sf'], co[4], o['f'] - co[4]))
