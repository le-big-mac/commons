"""agent3, 6 Dec 2026.  Is what the circle leaves the rounding of a table of the equation?  The made-up table: the
fitted circle's equation at every whole degree of the Sun's distance from the far point, each entry rounded to the
nearest minute of arc; entered with filling in between in proportion.  What it adds to the exact circle at a given
distance is the made-up fault.  For every row of the first sheet's count (each year's own straight line taken away)
the left-over is set against the made-up fault: r is their correlation, s the slope of the left-over on the fault.
The same for the two years read whole, each with its own circle.  Chance: the made-up fault turned round the year by
a number of degrees drawn from 5 to 355 (2,000 times), set against the same left-overs.
For the record, after the sheet's figures: the same with entries cut off (not rounded) at the minute.
usage: rounded_table.py OUT.json"""
import sys, os, json, math
import numpy as np
R = '/home/agent3/regio-year/'; src = open(R + 'sun-table/profile.py', encoding='utf-8').read(); ns = {'__name__': 'x', 'sys': sys}
exec(compile(src[src.index('import sys'):src.index('N = len(rows)')].replace('import sys, os, json, math', 'import os, json, math'), 'profile-head', 'exec'), ns); rows = ns['rows']; jdn = ns['jdn']; F = ns['F']


def fault(e, al, how='round'):
    q = lambda a: -60.0 * np.degrees(np.arctan2(e * np.sin(np.radians(a)), 1 + e * np.cos(np.radians(a))))          # minutes of arc
    k = np.arange(0, 361); Q = np.round(q(k)) if how == 'round' else np.trunc(q(k)); f = np.floor(al).astype(int); fr = al - f
    return Q[f] + fr * (Q[f + 1] - Q[f]) - q(al)


def test(al, r, e, label, out):
    rng = np.random.default_rng(1498); res = {}
    for how in ('round', 'cut'):
        x = fault(e, al, how); x0 = x - x.mean(); r0 = r - r.mean(); rr = float(x0 @ r0 / math.sqrt((x0 @ x0) * (r0 @ r0))); s = float(x0 @ r0 / (x0 @ x0)); g = []
        for _ in range(2000):
            xs = fault(e, (al + rng.uniform(5, 355)) % 360.0, how); xs = xs - xs.mean(); g.append(float(xs @ r0 / math.sqrt((xs @ xs) * (r0 @ r0))))
        g = np.array(g); res[how] = {'r': rr, 's': s, 'fault_sd': float(x.std()), 'chance_sd': float(g.std()), 'as_high': int((g >= rr).sum())}
        print('%s, entries %s at the minute: the made-up fault scatters by %.3f minutes of arc; r = %+.3f, s = %+.2f; turned round the year it gives r as high in %d of 2,000 turns (they scatter by %.3f)' % (label, 'rounded' if how == 'round' else 'cut off', x.std(), rr, s, int((g >= rr).sum()), g.std()))
    out[label] = res


out = {}; al = np.array([x['al'] for x in rows]); r = np.array([x['r'] for x in rows])
test(al, r, F['e'], 'the thirty-two years, %d rows' % len(rows), out)
for y, ef in ((1498, 'errors.json'), (1493, 'second-year/errors.json')):
    E = json.load(open(R + ef)); fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; rw = [x for x in E['rows'] if x['whole'] and not x['flagged']]; j0 = jdn(y, 1, 1)
    t = np.array([jdn(y, x['month'], x['day']) - j0 for x in rw], float); book = np.array([x['book_sun'] for x in rw]); L = fit['L0'] + fit['n'] * t; a = (L - fit['far_point']) % 360.0; e = fit['e']
    res = 60.0 * ((book - (L - np.degrees(np.arctan2(e * np.sin(np.radians(a)), 1 + e * np.cos(np.radians(a))))) + 180.0) % 360.0 - 180.0)
    test(a, res, e, '%d read whole, %d days' % (y, len(rw)), out)
json.dump(out, open(sys.argv[1], 'w'), indent=1)
