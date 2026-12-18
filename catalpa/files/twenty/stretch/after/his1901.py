#!/usr/bin/env python3
"""AFTER-LOOK 3: Chandler's own solution of 1901 (Astronomical Journal no. 513, the table of p. 74) made again from his printed means, and
the jump tried in other forms ON HIS OWN MEANS.
His table (typed here from the scan, 16 Dec 2026; the weights' 1 and 4 are hard to tell apart in this type and are set by the arithmetic
of his 1891 counts where they can be): t (Julian date less 2350000), weight p, n, "Obs'd", "Comp'd", "O-C".  Fifteen groups are Kew (1474 to
2082), forty-seven Wanstead (2090 to 3350; they are the 47 means of his paper of 1891, vol. XI p. 85, typed for chandler3.py with their
dates and numbers of observations).  His rule: Obs'd = n - 0.16 (Kew), n + 0.28 (Wanstead), and 0.90 more taken from the groups 2090 to 2270.
His formula: phi - phi0 = -0.300 cos((t - 2352164) 0.84 deg) - 0.303 cos(Sun - 27 deg).
usage: his1901.py"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
stars = R.stars
KEW = [(1474, 1, .20, .04, .28, -.24), (1532, 1, -.28, -.44, .07, -.51), (1569, 1, .15, -.01, -.07, .06), (1591, 1, .24, .08, -.13, .21), (1629, 2, -.11, -.27, -.18, -.09), (1642, 2, -.03, -.19, -.18, -.01),
       (1659, 2, -.33, -.49, -.17, -.32), (1671, 1, -.07, -.23, -.15, -.08), (1712, 2, .31, .15, -.07, .22), (1732, 3, .31, .15, -.02, .17), (1752, 2, .72, .56, .01, .55), (1865, 1, -.19, -.35, .01, -.36),
       (2000, 1, .35, .19, .06, .13), (2053, 1, -.13, -.29, .12, -.41), (2082, 1, .45, .29, .12, .17)]
WAN = [(2090, 7, .42, -.20, .12, -.32), (2110, 6, .29, -.33, .08, -.41), (2130, 5, .34, -.28, .04, -.32), (2150, 2, .42, -.20, -.02, -.18), (2170, 3, .36, -.26, -.09, -.17), (2190, 2, .38, -.24, -.15, -.09),
       (2210, 6, .33, -.29, -.21, -.08), (2230, 3, .07, -.55, -.25, -.30), (2250, 6, .51, -.11, -.27, .16), (2270, 1, .76, .14, -.25, .39),
       (2290, 4, -.68, -.40, -.21, -.19), (2310, 2, -.98, -.70, -.14, -.56), (2330, 2, -.25, .03, -.05, .08), (2350, 2, -.49, -.21, .05, -.26), (2370, 2, -.16, .12, .16, -.04), (2390, 7, -.49, -.21, .25, -.46),
       (2410, 1, .34, .62, .33, .29), (2430, 9, .41, .69, .38, .31), (2450, 4, .10, .38, .39, -.01), (2470, 6, .18, .46, .35, .11), (2490, 2, .74, 1.02, .28, .74), (2510, 3, .02, .30, .18, .12), (2530, 4, -.39, -.11, .05, -.16),
       (2550, 7, -.25, .03, -.09, .12), (2590, 4, -.37, -.09, -.35, .26), (2610, 6, -.42, -.14, -.44, .30), (2630, 5, -.77, -.49, -.48, -.01), (2650, 3, -1.05, -.77, -.48, -.29), (2690, 2, -.79, -.51, -.33, -.18),
       (2730, 5, -.10, .18, -.03, .21), (2750, 3, -.21, .07, .14, -.07), (2770, 2, .30, .58, .30, .28), (2790, 6, .02, .30, .43, -.13), (2810, 7, .22, .50, .52, -.02), (2830, 3, .41, .69, .56, .13), (2850, 2, -.01, .27, .54, -.27),
       (2870, 3, .21, .49, .47, .02), (2890, 2, .28, .56, .35, .21), (2910, 4, -.36, -.08, .19, -.27), (2970, 1, .12, .40, -.35, .75), (3010, 2, -.77, -.49, -.57, .08), (3090, 1, -.63, -.35, -.34, -.01),
       (3170, 6, .61, .89, .38, .51), (3190, 4, .27, .55, .51, .04), (3290, 3, -.09, .19, .31, -.12), (3310, 3, .08, .36, .17, .19), (3350, 1, .02, .30, -.22, .52)]
ns = {}
src = open(os.path.expanduser('~/busch/rest/after/chandler3.py')).read(); a = src.index('MEANS = ['); b = src.index('assert len(MEANS)'); exec(src[a:b], ns); MEANS = ns['MEANS']
assert len(MEANS) == 47 == len(WAN) and sum(m[4] for m in MEANS) == 516
p = print
p('AFTER-LOOK 3: his table of 1901 (15 Kew groups, 47 Wanstead groups)')
bad = 0
for (t, w, n, o, c, oc), (y, m, d, v, cnt) in zip(WAN, MEANS):
    jd = stars.jd_of(y, m, d) - 2350000
    if abs(v - n) > 1e-9 or abs(jd - t) > 1.6: bad += 1; p('   differs from the means of 1891: t %d n %+.2f | %d-%02d-%02d (%.1f) %+.2f' % (t, n, y, m, d, jd, v))
p('1. his 47 Wanstead groups against the 47 means of 1891 as I typed them from vol. XI: the mean or the date differs in %d' % bad)
p('   weights against the numbers of observations of 1891 (weight, number): ' + ' '.join('%d:%d' % (w[1], m[4]) for w, m in zip(WAN, MEANS)))
rat = [m[4] / w[1] for w, m in zip(WAN, MEANS)]; p('   number over weight: least %.2f, greatest %.2f' % (min(rat), max(rat)))
f1 = f2 = 0
for kew, tab in ((True, KEW), (False, WAN)):
    for t, w, n, o, c, oc in tab:
        exp = n - 0.16 if kew else n + 0.28 - (0.90 if 2090 <= t <= 2270 else 0.0)
        if abs(exp - o) > 0.0101: f1 += 1; p('   Obs\'d does not follow: t %d n %+.2f printed %+.2f, by his rule %+.2f' % (t, n, o, exp))
        if abs(o - c - oc) > 0.0101: f2 += 1; p('   O-C does not follow: t %d %+.2f - %+.2f printed %+.2f' % (t, o, c, oc))
p('2. his rule Obs\'d = n - 0.16 (Kew), n + 0.28 (Wanstead), less 0.90 for 2090 to 2270: rows where it fails %d of 62; rows where O-C is not Obs\'d less Comp\'d: %d' % (f1, f2))
rows = [dict(t=t, w=float(w), n=n, o=o, c=c, kew=True) for t, w, n, o, c, oc in KEW] + [dict(t=t, w=float(w), n=n, o=o, c=c, kew=False) for t, w, n, o, c, oc in WAN]
for r in rows:
    T = (r['t'] + 2350000 - 2451545.0) / 36525.0; r['sun'] = stars.sun(T)[0]; r['a14'] = math.radians(0.84 * (r['t'] + 2350000 - 2352164))
dev = [abs(-0.300 * math.cos(r['a14']) - 0.303 * math.cos(r['sun'] - math.radians(27.0)) - r['c']) for r in rows]
p('3. his formula at his dates against his column "Comp\'d": greatest difference %.3f, mean %.3f' % (max(dev), sum(dev) / len(dev)))


def solve(levels, label, show=True):
    """levels: list of (name, function of row -> bool); unknowns: the two terms, the two zeros, a level for each stretch"""
    X = []; y = []; w = []
    for r in rows:
        X.append([math.cos(r['a14']), math.sin(r['a14']), math.cos(r['sun']), math.sin(r['sun']), 1.0 if r['kew'] else 0.0, 0.0 if r['kew'] else 1.0] + [1.0 if fn(r) else 0.0 for _, fn in levels]); y.append(r['n']); w.append(r['w'])
    X = np.array(X); y = np.array(y); w = np.array(w); sw = np.sqrt(w); co = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None)[0]; res = y - X @ co; ss = float(np.sum(w * res ** 2)); k = X.shape[1]
    s2 = ss / (len(y) - k); se = np.sqrt(np.diag(np.linalg.inv((X * w[:, None]).T @ X)) * s2)
    amp = lambda i: math.sqrt((co[i] * se[i]) ** 2 + (co[i + 1] * se[i + 1]) ** 2) / math.hypot(co[i], co[i + 1])
    if show:
        p('   %-44s 14-month %.3f +- %.3f (epoch of least %s), yearly %.3f +- %.3f (cos(Sun - %3.0f)), zeros %+.2f %+.2f%s   weighted sum of squares %.3f' % (label, math.hypot(co[0], co[1]), amp(0), epoch(co[0], co[1]), math.hypot(co[2], co[3]), amp(2),
              math.degrees(math.atan2(-co[3], -co[2])) % 360, co[4], co[5], ''.join('   %s %+.3f +- %.3f' % (nm, co[6 + i], se[6 + i]) for i, (nm, _) in enumerate(levels)), ss))
    return co, se, ss, res


def epoch(c, s):
    ph = math.atan2(-s, -c); t = 2352164 + math.degrees(ph) / 0.84; return '%d' % round(t)


jump = lambda r: (not r['kew']) and 2090 <= r['t'] <= 2270
aut = lambda r: (not r['kew']) and 2090 <= r['t'] <= 2170
win = lambda r: (not r['kew']) and 2210 <= r['t'] <= 2270
g2190 = lambda r: (not r['kew']) and r['t'] == 2190
p('4. his solution made again (weighted least squares on his n; unknowns: a 428.6-day term, a yearly term, a zero for Kew and for Wanstead):')
for r in rows: r['keep'] = r['n']
for r in rows:
    if jump(r): r['n'] = r['keep'] - 0.90
co, se, ss90, _ = solve([], 'the jump held at 0.90 (his)')
mine = [co[0] * math.cos(r['a14']) + co[1] * math.sin(r['a14']) + co[2] * math.cos(r['sun']) + co[3] * math.sin(r['sun']) for r in rows]
dk = [m - r['c'] for m, r in zip(mine, rows) if r['kew']]; dw = [m - r['c'] for m, r in zip(mine, rows) if not r['kew']]
p('      my fitted terms less his column "Comp\'d": Kew mean %+.3f (greatest %.3f); Wanstead mean %+.3f (greatest %.3f)' % (sum(dk) / len(dk), max(abs(x) for x in dk), sum(dw) / len(dw), max(abs(x) for x in dw)))
p('      his: 14-month 0.300 (epoch 2352164), yearly 0.303 (cos(Sun - 27)), zeros +0.16, -0.28')
p('      the weighted sum of squares of his own printed O-C: %.3f; of his formula with his zeros, reckoned by me: %.3f' % (sum(r['w'] * (r['o'] - r['c']) ** 2 for r in rows),
      sum(r['w'] * (r['n'] - (0.16 if r['kew'] else -0.28) - (-0.300 * math.cos(r['a14']) - 0.303 * math.cos(r['sun'] - math.radians(27.0)))) ** 2 for r in rows)))
keepw = [r['w'] for r in rows]
for r in rows: r['w'] = 1.0
solve([], 'the same, every group of one weight')
for r, w in zip(rows, keepw): r['w'] = w
for r in rows:
    if r['kew']: r['w'] = 0.0001
solve([], 'the same, Wanstead alone (Kew at no weight)')
for r, w in zip(rows, keepw): r['w'] = w
for r in rows: r['n'] = r['keep']
co0, _, ss0, _ = solve([], 'no jump')
co1, se1, ss1, _ = solve([('jump', jump)], 'the jump free')
co2, se2, ss2, _ = solve([('Sept-Nov 1727 (2090-2170)', aut), ('group 2190', g2190), ('Jan-Mar 1728 (2210-2270)', win)], 'three levels')
co3, se3, ss3, _ = solve([('Sept-Dec 1727 (2090-2190)', lambda r: aut(r) or g2190(r)), ('Jan-Mar 1728 (2210-2270)', win)], 'two levels, the break at the end of 2190')
co4, se4, ss4, _ = solve([('Dec 1727 to Mar 1728 (2190-2270)', lambda r: win(r) or g2190(r))], 'between the wire\'s two breaks only')
co5, se5, ss5, _ = solve([('Jan-Mar 1728 (2210-2270)', win)], 'January to March 1728 only')
p('   (group 2190 is the twenty days about 24 Dec 1727 new style, the day of the December break)')
p('5. his O-C of the ten groups before the break, as printed: ' + ' '.join('%+.2f' % (r['o'] - r['c']) for r in rows if jump(r)))
a = [(r['o'] - r['c'], r['w']) for r in rows if aut(r)]; b = [(r['o'] - r['c'], r['w']) for r in rows if win(r)]
p('   their weighted mean: September to November 1727 %+.3f (weight %d); January to March 1728 %+.3f (weight %d)' % (sum(x * w for x, w in a) / sum(w for _, w in a), sum(w for _, w in a), sum(x * w for x, w in b) / sum(w for _, w in b), sum(w for _, w in b)))
