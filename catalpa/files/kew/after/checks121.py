#!/usr/bin/env python3
"""checks121.py (after the checker's report 121; not sealed): the figures of that report that the reading uses, made again by my own program.
 1. Auwers's own list of the lessened weights in his prose (pp. 624 and 625, read by me on the scan; the days are the table's) against
    the weights of his printed equations.
 2. His five sums with the time for gamma Draconis against the equations (as printed, and with the two faults set right), and his two
    solutions from his own printed sums.
 3. The root of b squared and c squared, row by row (it should be one figure all year: the star's swing for a unit constant).
 4. 7 September 1726 with the observed -16.67 in place of the printed -16.77.
 5. His final figure: 20.4288 x 0.99786; the screw's range with his own 0.378 for the catalogues' difference; how far the result stands
    from today's value and from the Wanstead figures, in ranges joined by the root of the sum of squares.
 6. The days: the sum of squares of today's reckoning under his setting and under the two others.
Writes after/out/checks121.out."""
import os, sys, math
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
sys.path.insert(0, os.path.expanduser('~/kew/src')); import kew
stars = kew.stars; out = []; P = out.append
T1, EQ = kew.load(); EQP = kew.load(mend=False)[1]
# ---- 1. the prose list (table days)
PROSE = {0.5: [(1725, 12, 5), (1725, 12, 11), (1726, 4, 23), (1726, 5, 14), (1726, 7, 15), (1726, 8, 26), (1726, 5, 31), (1726, 6, 6), (1726, 6, 12), (1726, 7, 1), (1726, 9, 11), (1726, 9, 15), (1726, 9, 25), (1727, 5, 8)],
         0.25: [(1726, 4, 18), (1726, 5, 11), (1726, 5, 25), (1726, 6, 9), (1726, 7, 8), (1726, 11, 20), (1727, 2, 5), (1727, 9, 3), (1727, 9, 27), (1727, 12, 29), (1726, 4, 24), (1726, 9, 8), (1727, 7, 31)],
         0.0: [(1725, 12, 17), (1726, 6, 10), (1726, 7, 2), (1727, 6, 6), (1727, 8, 1)]}
want = {d: w for w, ds in PROSE.items() for d in ds}; assert len(want) == 32
tg = [r for r in T1 if r['star'] == 'G']; eg = [r for r in EQP if r['star'] == 'G']; em = [r for r in EQ if r['star'] == 'G']
P('1. HIS PROSE LIST OF WEIGHTS (pp. 624, 625; 14 at a half, 13 at a quarter, 5 left out) against the printed equations, by the table\'s day:')
dis = 0; seen = set()
for t, e, m in zip(tg, eg, em):
    d = (t['y'], t['m'], t['d']); w = want.get(d, 1.0); seen.add(d)
    if abs(w - e['w']) > 1e-9: dis += 1; P('   %d-%02d-%02d: the prose %.2f, the printed equation %.2f, his sums (data/faults.tsv) %.2f' % (d + (w, e['w'], m['w'])))
for d in want:
    if d not in seen: P('   %d-%02d-%02d: in the prose list at %.2f; no row of the table has that day' % (d + (want[d],)))
P('   rows where the prose and the printed list differ: %d of 92; dates of the prose with no row: %d' % (dis, sum(1 for d in want if d not in seen)))
P('   with the weights as his sums have them: differ in %d' % sum(1 for t, m in zip(tg, em) if abs(want.get((t['y'], t['m'], t['d']), 1.0) - m['w']) > 1e-9))
# ---- 2. the sums with the time
HT = dict(at=48.318, bt=-20.384, ct=-17.528, tt=48.244, tn=8.333)
P('2. HIS SUMS WITH THE TIME (gamma Draconis): his print ' + ' '.join('[%s] %.3f' % kv for kv in HT.items()))
for nm, E in (('as printed', eg), ('the two faults set right', em)):
    S = lambda p, q: sum(r['w'] * (r[p] if p != 'a' else 1.0) * (r[q] if q != 'a' else 1.0) for r in E if r['w'] > 0)
    v = dict(at=S('a', 'tau'), bt=S('b', 'tau'), ct=S('c', 'tau'), tt=S('tau', 'tau'), tn=S('tau', 'n'))
    P('   %-26s ' % (nm + ':') + ' '.join('[%s] %.3f' % kv for kv in v.items()) + '   off his: ' + ' '.join('%+.3f' % (v[k] - HT[k]) for k in HT))
def solve_time(tt):
    """his printed sums for the three stars with the term in the time (the time sums of 35 Camelopardi and the star in Ursa Major as on his p. 629), solved"""
    N = np.zeros((6, 6)); y = np.zeros(6)
    g = dict(aa=70.250, ab=-16.976, ac=-24.698, at=48.318, bb=31.070, bc=3.078, bt=-20.384, cc=34.460, ct=-17.528, tt=tt, an=11.041, bn=-4.334, cn=-1.465, tn=8.333)
    c35 = dict(aa=11.000, ab=-2.680, at=7.553, bb=1.396, bt=-1.513, tt=7.278, an=0.020, bn=1.047, tn=1.163); au = dict(aa=5.000, ab=-1.257, at=3.072, bb=0.539, bt=-0.373, tt=2.838, an=0.020, bn=-0.113, tn=-0.025)
    # unknowns: x, x', x'', kappa, pi, the term
    N[0, 0] = g['aa']; N[0, 3] = g['ab']; N[0, 4] = g['ac']; N[0, 5] = g['at']; y[0] = g['an']
    N[1, 1] = c35['aa']; N[1, 3] = c35['ab']; N[1, 5] = c35['at']; y[1] = c35['an']
    N[2, 2] = au['aa']; N[2, 3] = au['ab']; N[2, 5] = au['at']; y[2] = au['an']
    N[3, 3] = g['bb'] + c35['bb'] + au['bb']; N[3, 4] = g['bc']; N[3, 5] = g['bt'] + c35['bt'] + au['bt']; y[3] = g['bn'] + c35['bn'] + au['bn']
    N[4, 4] = g['cc']; N[4, 5] = g['ct']; y[4] = g['cn']
    N[5, 5] = g['tt'] + c35['tt'] + au['tt']; y[5] = g['tn'] + c35['tn'] + au['tn']
    N = N + np.triu(N, 1).T
    return np.linalg.solve(N, y)
for nm, tt in (('his printed [tt] 48.244', 48.244), ('the [tt] of his own equations', sum(r['w'] * r['tau'] ** 2 for r in em if r['w'] > 0))):
    s = solve_time(tt); P('   his printed sums solved with %-32s x %+.3f %+.3f %+.3f; kappa %+.4f; pi %+.4f; the term %+.4f   (his print: +0.118 -0.072 -0.061; +0.0165; +0.0980; +0.1128)' % ((nm + ':',) + tuple(s)))
# ---- 3. b and c
P('3. THE ROOT OF b SQUARED AND c SQUARED, gamma Draconis, 92 rows:')
rr = [math.hypot(r['b'], r['c']) for r in eg]; med = sorted(rr)[len(rr) // 2]
P('   the middle value %.4f; rows more than 0.004 from it: %s' % (med, '; '.join('%d-%02d-%02d b %+.3f c %+.3f root %.4f' % (r['y'], r['m'], r['d'], r['b'], r['c'], v) for r, v in zip(eg, rr) if abs(v - med) > 0.004) or 'none'))
# ---- 4. 7 September 1726
J = kew.places(kew.join(T1, EQ)); base = kew.modern(J)
JJ = [dict(r) for r in J]; n7 = 0
for r in JJ:
    if r['star'] == 'G' and (r['y'], r['m'], r['d']) == (1726, 9, 7): assert abs(r['S'] + 16.77) < 1e-9; r['S'] = -16.67; n7 += 1
assert n7 == 1; v = kew.modern(JJ)
P('4. 7 SEPTEMBER 1726 with the observed -16.67 for the printed -16.77: the constant %.4f (%+.4f)' % (v['K'], v['K'] - base['K']))
# ---- 5. his final figure, the range, the distances
P('5. HIS FINAL FIGURE: 20.4451 - 0.0163 = %.4f; times 0.99786 = %.4f (his 20.3851; from his printed 20.4283 it would be %.4f); his 0.0725 probable is %.4f as a mean error' % (20.4451 - 0.0163, (20.4451 - 0.0163) * 0.99786, 20.4283 * 0.99786, 0.0725 / kew.PE))
sc = kew.screw(); f = sc['screw'] / kew.SCREW0; K3 = base['K'] * f
for nm, cat in (('the Hipparcos motions\' own ranges (the sealed run)', None), ('his own range for the catalogues\' difference, 0.378', 0.378)):
    sd = sc['sd'] if cat is None else math.hypot(kew.HIS['pe_meas'] / kew.PE, cat); rng = math.hypot(base['sK'] * f, K3 * sd / kew.HIS['arc'])
    P('   the range with %-52s on the arc %.3f, on the screw %.4f, on the constant %.4f; in all %.4f' % (nm + ':', sd, sc['screw'] * sd / kew.HIS['arc'], K3 * sd / kew.HIS['arc'], rng))
P('   the constant %.4f, his %.4f: today\'s reckoning of his table and a screw from today\'s places give his figure again to %+.4f' % (K3, 20.3851, K3 - 20.3851))
for nm, Kk in (('the screw from the Hipparcos places and motions', K3), ('the screw from his 286.35', base['K'] * (1.0 + (286.35 - 287.04) / 323.0)), ('the screw from the FK5\'s or the Bright Star Catalogue\'s motions', base['K'] * sc['screw_bsc'] / kew.SCREW0)):
    line = '   %-64s %.3f: today\'s %.4f is %.2f ranges above' % (nm + ':', Kk, kew.TODAY, (kew.TODAY - Kk) / rng)
    for wn, wk, ws in (('the six', 20.172, 0.069), ('all 23', 20.165, 0.043), ('the six, the stretch given a level', 20.240, 0.067)):
        line += '; Wanstead %s %.3f +- %.3f is %.2f ranges below (%.2f joint)' % (wn, wk, ws, (Kk - wk) / rng, (Kk - wk) / math.hypot(rng, ws))
    P(line)
# ---- 6. the days
P('6. THE DAYS: the weighted sum of squares of today\'s reckoning (98 rows) and the constant:')
for r in J: r['back'] = int(round(stars.jd_of(*r['ty']) - stars.jd_of(r['y'], r['m'], r['d'])))
def with_shift(fn):
    Q = [dict(r) for r in J]
    for r in Q: r['jd'] = r['jd'] + fn(r)
    return kew.modern(Q)
for nm, fn in (('his setting', lambda r: 0.0), ('the rows he set back, put on the table\'s day again', lambda r: 1.0 if r['back'] else 0.0), ('the morning rows he left, set a day earlier', lambda r: -1.0 if (r['hour'] < 12.0 and not r['back']) else 0.0),
               ('every morning row a day earlier', lambda r: -1.0 if r['hour'] < 12.0 else 0.0), ('every morning row a day later', lambda r: 1.0 if r['hour'] < 12.0 else 0.0),
               ('the rows he set back, a second day earlier', lambda r: -1.0 if r['back'] else 0.0), ('the rows he set back, two more days earlier', lambda r: -2.0 if r['back'] else 0.0), ('the rows he set back, three more days earlier', lambda r: -3.0 if r['back'] else 0.0),
               ('the afternoon and evening rows a day earlier', lambda r: -1.0 if r['hour'] >= 12.0 else 0.0), ('the afternoon and evening rows a day later', lambda r: 1.0 if r['hour'] >= 12.0 else 0.0),
               ('every row a day earlier', lambda r: -1.0), ('every row a day later', lambda r: 1.0)):
    v = with_shift(fn); P('   %-52s sum of squares %.2f; constant %.4f (%+.4f)' % (nm + ':', v['ss'], v['K'], v['K'] - base['K']))
P('   the square of the mean error of weight one under his setting: %.3f' % base['m1'] ** 2)
open(kew.HH + 'after/out/checks121.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
