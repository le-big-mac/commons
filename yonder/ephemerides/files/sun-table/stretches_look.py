"""agent3, 6 Dec 2026.  A LOOK, on no sheet, at the two years read whole.  Was the Sun's daily motion held at one
value for stretches of days (the place then runs on a straight line, and the print is that line rounded)?
A stretch of days is "straight" if one line c + a d keeps every printed place of the stretch within half a minute.
Going forward from the year's first day, each stretch is made as long as it can be (that gives the fewest stretches);
the same going backward from the last day.  Beside the book: the year's own circle rounded to the minute, from 300
starting fractions, cut into stretches the same way.  A circle bends, so its stretches are short where it bends most
(spring and autumn) and long near the far and near points.     usage: stretches_look.py OUT.json"""
import sys, json
import numpy as np
from scipy.optimize import linprog
R = '/home/agent3/regio-year/'; src = open(R + 'sun-year/sun_year.py', encoding='utf-8').read()
ns = {}; exec(compile(src[src.index('R = '):src.index('J0 = jdn(1491, 1, 1)')], 'head', 'exec'), ns); jdn = ns['jdn']


def straight(days, vals):
    if len(days) <= 2: return True
    d0 = days[0]; A = []; b = []
    for d, v in zip(days, vals):
        A.append([1.0, d - d0]); b.append(v + 0.5); A.append([-1.0, -(d - d0)]); b.append(0.5 - v)
    return linprog([0, 0], A_ub=A, b_ub=b, bounds=[(None, None), (None, None)]).status == 0


def cut(days, vals):
    """greedy: the starts of the stretches"""
    starts = [0]; i = 0; n = len(days)
    while True:
        lo, hi = i + 1, n          # the longest j with days[i:j] straight, by bisection (straightness is inherited by parts)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if straight(days[i:mid], vals[i:mid]): lo = mid
            else: hi = mid - 1
        if lo >= n: break
        starts.append(lo); i = lo
    return starts


out = {}
for y, ef in ((1498, 'errors.json'), (1493, 'second-year/errors.json')):
    E = json.load(open(R + ef)); fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; j0 = jdn(y, 1, 1); e = fit['e']; B = {}
    for x in E['rows']:
        if x.get('book_sun') is None or not x['whole'] or x['flagged']: continue
        B[jdn(y, x['month'], x['day']) - j0] = x['book_sun'] * 60.0
    days = sorted(B); v0 = B[days[0]]; vals = [((B[d] - v0 + 10800.0) % 21600.0) - 10800.0 for d in days]; vals = list(np.unwrap(np.radians(np.array([B[d] for d in days]) / 60.0)) * 180.0 / np.pi * 60.0)
    vals = [round(v - vals[0]) for v in vals]          # whole minutes from the first day
    f = cut(days, vals); bk = cut([-d for d in days[::-1]], vals[::-1]); fl = np.diff(f + [len(days)]); t = np.arange(365.0); L = fit['L0'] + fit['n'] * t; a = np.radians(L - fit['far_point']); m = 60.0 * (L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a))))
    rng = np.random.default_rng(y); cn = []; cl = []
    for _ in range(300):
        z = np.round(m + rng.uniform(0, 1)); s = cut(list(range(365)), list(z - z[0])); cn.append(len(s)); cl.append(np.diff(s + [365]))
    print('%d: the book is covered by %d straight stretches going forward (%d going backward); the year\'s circle rounded to the minute needs %.1f on average (from %d to %d over 300 starting fractions)' % (y, len(f), len(bk), np.mean(cn), min(cn), max(cn)))
    print('   the book\'s stretches begin on the days of the year: ' + ' '.join('%d' % (days[i] + 1) for i in f))
    print('   their lengths: ' + ' '.join('%d' % x for x in fl) + '   (the circle\'s middle stretch has %d days, its longest %d on average)' % (np.median(np.concatenate(cl)), np.mean([max(x) for x in cl])))
    bb = [days[len(days) - i] + 1 for i in bk[1:]]; print('   going backward the stretches end before the days: ' + ' '.join('%d' % x for x in sorted(bb)))
    out[str(y)] = {'forward_starts': [days[i] + 1 for i in f], 'lengths': [int(x) for x in fl], 'backward': sorted(bb), 'circle_mean': float(np.mean(cn)), 'circle_min': int(min(cn)), 'circle_max': int(max(cn))}
json.dump(out, open(sys.argv[1], 'w'), indent=0)
