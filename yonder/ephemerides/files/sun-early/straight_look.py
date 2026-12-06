"""agent3, 6 Dec 2026.  A LOOK, on no sheet.  A stretch of ten days is "straight" if its nine days between are the
first day's place plus the whole part of (j D / 10 + t) for ONE t between 0 and 1 (D the ten days' motion in whole
minutes): a straight line between its two ends, rounded in one way.  For every year read whole and each of the ten
endings of the Julian day number at which stretches can begin: how many stretches are straight.  If places were
reckoned on every tenth day and the days between filled in on a straight line, the stretches that begin on the
reckoned days are all straight and those that begin elsewhere are not (they have a bend at a reckoned day).
For the ending with the most straight stretches also: how many of them have t at an end (below 0.1 or 0.9 and more).
usage: straight_look.py OUT.json YEAR ..."""
import sys, io, json
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; jdn = bp.jdn; out = {}
for Y in [int(a) for a in sys.argv[2:]]:
    D = load(Y); V = {jdn(Y, m, d): v[0] for (m, d), v in D.items()}; res = []
    for e in range(10):
        n = lin = ends = 0
        for a0 in sorted(j for j in V if j % 10 == e):
            if not all(a0 + k in V for k in range(11)): continue
            Dd = V[a0 + 10] - V[a0]; n += 1; lo, hi = 0.0, 1.0
            for j in range(1, 10): c = V[a0 + j] - V[a0]; lo = max(lo, c - j * Dd / 10.0); hi = min(hi, c + 1 - j * Dd / 10.0)
            if lo <= hi + 1e-9:
                lin += 1
                if Dd % 10 and ((lo + hi) / 2 < 0.1 or (lo + hi) / 2 >= 0.9): ends += 1
        res.append((lin, n, ends))
    best = max(range(10), key=lambda e: res[e][0] / max(1, res[e][1])); out[str(Y)] = {'by_ending': res, 'best': best}
    print('%d: straight stretches by ending 0 to 9: %s   most at %d (%d of %d; t at an end in %d)' % (Y, ' '.join('%2d' % r[0] for r in res), best, res[best][0], res[best][1], res[best][2]))
json.dump(out, open(sys.argv[1], 'w'))
