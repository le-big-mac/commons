#!/usr/bin/env python3
"""AFTER-LOOK 11: the checker's rival account (report 116) made again by me.  Rows before 15 March 1731; today's aberration at the passage;
a constant for each star; one level for the stretch (25 Dec 1727 to 31 March 1728 new style).
 1. the six zenith stars: A = one size of the aberration and one yearly term common to the stars; B = a size for each of the three groups
    (Draco; eta Ursae Majoris; the three at 3 to 6 h) and no yearly term; neither; both.  Sums of squares, unknowns.
 2. all 23 stars at five places round the sky (0-1 h, 3-4 h, 5-6.5 h, 11-14 h, 17.5-18 h): A; five sizes; five sizes and the common term (its
    size, season, plain range, and with the nights drawn again, 300 draws); each place by itself at one size (the common fit's).
usage: rival.py"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math, random, datetime
import numpy as np
HH = os.path.expanduser('~/step1728/')
src = open(HH + 'src/step.py').read(); ns = {'__name__': 'step'}
exec(compile(src[:src.rindex('\nmain()')], 'step.py', 'exec'), ns)
gather, reductions, BREAK, CUT, JD, SIX, R, stars = ns['gather'], ns['reductions'], ns['BREAK'], ns['CUT'], ns['JD'], ns['SIX'], ns['R'], ns['stars']
rows, odd = gather(); reductions(rows); rows = [r for r in rows if r['jd'] < CUT]; DEC = JD(1727, 12, 25)
names = R.load_names(); cat = stars.load_bsc(); RA = {T: R.cat_star(cat, names[T][1])['ra'] / 15.0 for T in {r['T'] for r in rows}}


def when(c, s):
    L = math.degrees(math.atan2(s, c)) % 360.0; return (datetime.date(1729, 3, 21) + datetime.timedelta(days=L / 360.0 * 365.25)).strftime('%d %b')


def fit(rr, groups, yearly):
    """groups: list of lists of stars, each with its own size of the aberration (one list of all stars = one size)"""
    tt = sorted({r['T'] for r in rr}); cols = [[1.0 if r['T'] == T else 0.0 for r in rr] for T in tt]
    for g in groups: cols.append([r['pas'] if r['T'] in g else 0.0 for r in rr])
    cols.append([1.0 if DEC <= r['jd'] < BREAK else 0.0 for r in rr])
    if yearly: cols += [[math.cos(r['L']) for r in rr], [math.sin(r['L']) for r in rr]]
    X = np.array(cols).T; y = np.array([r['base'] for r in rr]); co = np.linalg.lstsq(X, y, rcond=None)[0]; res = y - X @ co; ss = float(res @ res); n = X.shape[1]
    s2 = ss / (len(y) - n); se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * s2); k = len(tt)
    out = dict(ss=ss, n=n, K=[co[k + i] for i in range(len(groups))], sK=[se[k + i] for i in range(len(groups))], s2=s2)
    if yearly:
        c, s = co[-2], co[-1]; out.update(c=c, s=s, size=math.hypot(c, s), when=when(c, s), ssize=math.sqrt((c * se[-2]) ** 2 + (s * se[-1]) ** 2) / math.hypot(c, s))
    return out


p = print
six = [r for r in rows if r['T'] in SIX]; G3 = [['GD', 'BD'], ['S18'], ['S03', 'S05', 'S11']]
A = fit(six, [SIX], True); B = fit(six, G3, False); N0 = fit(six, [SIX], False); AB = fit(six, G3, True)
p('AFTER-LOOK 11: the rival account')
p('1. the six zenith stars, %d rows (a row\'s variance %.3f):' % (len(six), A['s2']))
p('   A: one size (%.3f), one yearly term common to the stars (%.3f, %s): %d unknowns, sum of squares %.2f' % (A['K'][0], A['size'], A['when'], A['n'], A['ss']))
p('   B: a size for each group (Draco %.3f, eta Ursae Majoris %.3f, the three %.3f), no yearly term: %d unknowns, sum of squares %.2f' % (B['K'][0], B['K'][1], B['K'][2], B['n'], B['ss']))
p('   one size, no yearly term: %d unknowns, %.2f; both: %d unknowns, %.2f' % (N0['n'], N0['ss'], AB['n'], AB['ss']))
tt = sorted({r['T'] for r in rows}); place = lambda T: 0 if (RA[T] < 1.5 or RA[T] > 23) else 1 if RA[T] < 4.5 else 2 if RA[T] < 7 else 3 if RA[T] < 15 else 4
G5 = [[T for T in tt if place(T) == k] for k in range(5)]; PN = ('0 to 1 h', '3 to 4 h', '5 to 6.5 h', '11 to 14 h', '17.5 to 18 h')
p('2. all 23 stars, %d rows; the five places: %s' % (len(rows), '; '.join('%s: %s' % (PN[k], ' '.join(G5[k])) for k in range(5))))
A23 = fit(rows, [tt], True); N23 = fit(rows, [tt], False); F5 = fit(rows, G5, False); F5c = fit(rows, G5, True)
p('   one size, no yearly term: %.1f; A (one size %.3f, a common term %.3f, %s): %.1f (buys %.1f row-variances); five sizes: %.1f (buys %.1f); five sizes and the common term: %.1f (the term buys %.1f more)' % (
    N23['ss'], A23['K'][0], A23['size'], A23['when'], A23['ss'], (N23['ss'] - A23['ss']) / A23['s2'], F5['ss'], (N23['ss'] - F5['ss']) / A23['s2'], F5c['ss'], (F5['ss'] - F5c['ss']) / A23['s2']))
p('   the five sizes beside the common term: ' + ', '.join('%s %.3f' % (PN[k], F5c['K'][k]) for k in range(5)))
p('   the common term beside five sizes: %+.3f, %+.3f: size %.3f (plain range %.3f), greatest northward %s' % (F5c['c'], F5c['s'], F5c['size'], F5c['ssize'], F5c['when']))
idx = {}
for i, r in enumerate(rows): idx.setdefault(r['jd'], []).append(i)
nights = sorted(idx); rng = random.Random(116); sz = []
for _ in range(300):
    pick = [rng.choice(nights) for _ in nights]; rr = [rows[i] for jd in pick for i in idx[jd]]
    try: sz.append(fit(rr, G5, True)['size'])
    except Exception: pass
sz = np.array(sz); p('   with the nights drawn again (%d draws): 68 in 100 between %.2f and %.2f; below 0.10 in %d' % (len(sz), np.percentile(sz, 16), np.percentile(sz, 84), int((sz < 0.10).sum())))
for k in range(5):
    rr = [r for r in rows if r['T'] in G5[k]]; ts_ = sorted({r['T'] for r in rr})
    X = np.array([[1.0 if r['T'] == T else 0.0 for T in ts_] + [1.0 if DEC <= r['jd'] < BREAK else 0.0, math.cos(r['L']), math.sin(r['L'])] for r in rr]); keep = [i for i in range(X.shape[1]) if X[:, i].any()]; X = X[:, keep]
    y = np.array([r['base'] - A23['K'][0] * r['pas'] for r in rr]); co = np.linalg.lstsq(X, y, rcond=None)[0]
    p('   %-13s by itself at the size %.3f: yearly term %.2f, greatest northward %s (%d rows)' % (PN[k], A23['K'][0], math.hypot(co[-2], co[-1]), when(co[-2], co[-1]), len(rr)))
