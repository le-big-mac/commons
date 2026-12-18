#!/usr/bin/env python3
"""AFTER-LOOK 4 (after looks2.out and his1901.out were read).  Busch's rows, leftovers northward, today's aberration at the passage.
 G1. the same months a year apart, within each star (M: today's constant; no fit at all): polar distance, the first year less the second
 G2. the stretch between the breaks (25 Dec 1727 to 31 March 1728 n.s.) and the months before it, by halves of the sky and by the side of
     the zenith (fit c with the yearly term, three levels)
 G3. the six zenith stars of the page of 22 Dec (rows before 15 March 1731): the yearly term and the aberration with no jump, a lasting jump,
     the stretch, three levels; in his reduction and with today's aberration (size free)
 G4. the nights about the December break (13 Dec 1727 old style): means by date as in the sealed run's part 2 (window 49 days before the
     break's morrow, 41 after)
usage: looks3.py"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math
import numpy as np
HH = os.path.expanduser('~/step1728/')
src = open(HH + 'src/step.py').read(); ns = {'__name__': 'step'}
exec(compile(src[:src.rindex('\nmain()')], 'step.py', 'exec'), ns)
gather, reductions, BREAK, CUT, JD, greg, SIX, R, stars = ns['gather'], ns['reductions'], ns['BREAK'], ns['CUT'], ns['JD'], ns['greg'], ns['SIX'], ns['R'], ns['stars']
rows, odd = gather(); reductions(rows); rows = [r for r in rows if r['jd'] < CUT]; ts = sorted({r['T'] for r in rows}); N = len(rows)
DEC = JD(1727, 12, 25); LAT = 51.0 + 34.5 / 60.0
names = R.load_names(); cat = stars.load_bsc(); place = {}
for T in ts:
    st = R.cat_star(cat, names[T][1]); place[T] = (st['ra'] / 15.0, st['de'])
p = print
p('AFTER-LOOK 4')
p('   the stars\' places as the catalogue has them (hours, degrees): ' + ' '.join('%s %.1f %+.1f' % (T, place[T][0], place[T][1]) for T in ts))
p('G1. THE SAME MONTHS A YEAR APART, within each star (M, no fit): polar distance, first year less second; weights n1 n2 / (n1 + n2)')
def season(y0, months, y1):
    out = []
    for T in ts:
        a = [-r['M'] for r in rows if r['T'] == T and any(JD(y, m, 1) <= r['jd'] < JD(y + (m == 12), m % 12 + 1, 1) for y, m in months(y0))]
        b = [-r['M'] for r in rows if r['T'] == T and any(JD(y, m, 1) <= r['jd'] < JD(y + (m == 12), m % 12 + 1, 1) for y, m in months(y1))]
        if a and b: out.append((sum(a) / len(a) - sum(b) / len(b), len(a) * len(b) / (len(a) + len(b)), T))
    if not out: return None
    W = sum(w for _, w, _ in out); m = sum(d * w for d, w, _ in out) / W; var = sum(w * (d - m) ** 2 for d, w, _ in out) / W
    return m, math.sqrt(var / (len(out) - 1)) if len(out) > 1 else float('nan'), len(out), W, sum(1 for d, _, _ in out if d > 0)
for lab, months, y0, y1 in (('September to November 1727 less 1728', lambda y: [(y, 9), (y, 10), (y, 11)], 1727, 1728), ('September to November 1728 less 1729', lambda y: [(y, 9), (y, 10), (y, 11)], 1728, 1729),
                            ('December 1727 less December 1728', lambda y: [(y, 12)], 1727, 1728), ('December 1728 less December 1729', lambda y: [(y, 12)], 1728, 1729),
                            ('January to March 1728 less 1729', lambda y: [(y, 1), (y, 2), (y, 3)], 1728, 1729), ('January to March 1729 less 1730', lambda y: [(y, 1), (y, 2), (y, 3)], 1729, 1730),
                            ('April to June 1728 less 1729', lambda y: [(y, 4), (y, 5), (y, 6)], 1728, 1729), ('July and August 1728 less 1729', lambda y: [(y, 7), (y, 8)], 1728, 1729), ('July and August 1729 less 1730', lambda y: [(y, 7), (y, 8)], 1729, 1730)):
    v = season(y0, months, y1)
    p('     %-40s %s' % (lab, ('%+.3f  range by the stars\' scatter %.3f  stars %2d (positive %2d)  weight %.1f' % (v[0], v[1], v[2], v[4], v[3])) if v else 'no star in both'))


def solve(rr, sel, key, free_k, extra=()):
    tt = sorted({r['T'] for r in rr if r['T'] in sel}); rr = [r for r in rr if r['T'] in sel]
    cols = [np.array([1.0 if r['T'] == T else 0.0 for r in rr]) for T in tt] + [np.array([math.cos(r['L']) for r in rr]), np.array([math.sin(r['L']) for r in rr])]; names_ = list(tt) + ['c', 's']
    if free_k: cols.append(np.array([r['pas'] for r in rr])); names_.append('K')
    for nm, fn in extra: cols.append(np.array([1.0 if fn(r) else 0.0 for r in rr])); names_.append(nm)
    X = np.column_stack(cols); y = np.array([r[key] for r in rr]); co = np.linalg.lstsq(X, y, rcond=None)[0]; res = y - X @ co; s2 = float(res @ res) / (len(y) - X.shape[1]); se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * s2)
    return dict(zip(names_, co)), dict(zip(names_, se)), float(res @ res), len(y)


step = ('step', lambda r: r['jd'] < BREAK); box = ('box', lambda r: DEC <= r['jd'] < BREAK); early = ('early', lambda r: r['jd'] < DEC)
p('G2. BY HALVES (fit c with the yearly term, three levels; D in polar distance against the level after the March break; plain ranges)')
for lab, sel in (('right ascension 0 to 12 h', [T for T in ts if place[T][0] < 12]), ('right ascension 12 to 24 h', [T for T in ts if place[T][0] >= 12]), ('north of the zenith', [T for T in ts if place[T][1] > LAT]), ('south of the zenith', [T for T in ts if place[T][1] <= LAT]), ('all', ts)):
    c, se, ss, n = solve(rows, sel, 'base', True, [early, box]); c1, se1, _, _ = solve(rows, sel, 'base', True, [step])
    p('     %-26s stars %2d rows %4d   before December %+.3f +- %.3f   between the breaks %+.3f +- %.3f   | one lasting jump %+.3f +- %.3f   aberration %.3f' % (lab, len(sel), n, -c['early'], se['early'], -c['box'], se['box'], -c1['step'], se1['step'], c['K']))
p('G3. THE SIX ZENITH STARS (rows before 15 March 1731)')
for lab, key, fk in (('his reduction', 'C', False), ('today\'s aberration at the passage, size free', 'base', True)):
    for nm, ex in (('no jump', []), ('a lasting jump', [step]), ('the stretch between the breaks', [box]), ('three levels', [early, box])):
        c, se, ss, n = solve(rows, SIX, key, fk, ex)
        p('     %-46s %-32s yearly %+.3f, %+.3f (size %.3f)%s%s   sum of squares %.1f' % (lab, nm, c['c'], c['s'], math.hypot(c['c'], c['s']), ('   aberration %.3f +- %.3f' % (c['K'], se['K'])) if fk else '',
                                                                                         ''.join('   %s D %+.3f +- %.3f' % (k, -c[k], se[k]) for k, _ in ex), ss))
p('G4. THE NIGHTS ABOUT THE DECEMBER BREAK (polar distance, each star\'s window mean taken off; old-style dates; M)')
b = DEC; win = [r for r in rows if b - 49 <= r['jd'] < b + 41]; per = {}
for r in win: per.setdefault(r['T'], []).append(r['M'])
mean = {T: sum(v) / len(v) for T, v in per.items()}; bd = {}
for jd in sorted({r['jd'] for r in win}):
    rs = [r for r in win if r['jd'] == jd]; v = [-(r['M'] - mean[r['T']]) for r in rs]; y, m, d = greg(jd - 11); bd[jd] = (sum(v) / len(v), len(v))
    p('     %2d %s  %+.2f  rows %2d%s' % (d, ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')[m - 1], sum(v) / len(v), len(v), '   <- the first day after the break' if jd == b else ''))
days = sorted(bd); before = [d for d in days if d < b][-4:]; after = [d for d in days if d >= b][:4]
mb = sum(bd[d][0] * bd[d][1] for d in before) / sum(bd[d][1] for d in before); ma = sum(bd[d][0] * bd[d][1] for d in after) / sum(bd[d][1] for d in after)
p('   the last four days with rows before the break %+.3f (%d rows), the first four after %+.3f (%d rows): before less after %+.3f' % (mb, sum(bd[d][1] for d in before), ma, sum(bd[d][1] for d in after), mb - ma))
