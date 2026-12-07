"""agent3, 7 Dec 2026.  A LOOK, on no sheet, made while the referee read the point (its forty-fourth look): of the
ten-day stretches of 1485 to 1506 that rounding_rule_look.py counts (its readings, rounds and stretches, by
rounding_models_look.py's own text), how many come out by the RULE in all nine days, in eight of nine, and how does
that go with the size of the change of pace (the advance of the ten days after less that of the ten days before,
without its sign)?  And the same for the straight line rounded to the nearest in 1475 and 1477 to 1484.
usage: rounding_rest_look.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
bp, RY, RAW, rnd = g['bp'], g['RY'], g['RAW'], g['rnd']; L = 10; EARLY = [1475] + list(range(1477, 1485)); LATE = list(range(1485, 1507)); out = {}
BINS = ((1, 3), (4, 9), (10, 19), (20, 39), (40, 10 ** 6))
def fill(m, vb, v0, v1, va, j):
    x = v0 + Fr(j * (v1 - v0), L); up = (va - v1) > (v0 - vb)
    if m == 'RULE': return math.floor(x) if up else math.ceil(x)
    return rnd(x)
for gname, YS, m in (('1475 and 1477 to 1484, the nearest minute', EARLY, 'S'), ('1485 to 1506, the rule', LATE, 'RULE')):
    for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
        V = {}; prev = None; pj = None
        for j in sorted(RAW[p]):
            v = RAW[p][j]
            if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
            V[j] = v; prev = v; pj = j
        T = dict((bn, [0, 0, 0]) for bn in BINS)
        for Y in YS:
            lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']
            for r, nxt in zip(rounds, rounds[1:] + [None]):
                s = r['first_noon_jdn']; end = nxt['first_noon_jdn'] if nxt else hi_y + 1
                while s + L <= min(end, hi_y):
                    ok = s - L >= lo_y and s + 2 * L <= min(end, hi_y) and s not in seen and all(s + q in V for q in range(-L, 2 * L + 1)) and all(abs(V[s + q + 1] - V[s + q]) < 300 for q in range(-L, 2 * L))
                    if ok:
                        seen.add(s); vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]; ch = abs((va - v1) - (v0 - vb))
                        if (v1 - v0) % L and ch:
                            bn = [x for x in BINS if x[0] <= ch <= x[1]][0]; h = sum(fill(m, vb, v0, v1, va, j) == V[s + j] for j in range(1, L)); T[bn][0] += 1; T[bn][1] += h == 9; T[bn][2] += h >= 8
                    s += L
        out[gname + ', ' + p] = dict(('%d to %d' % bn if bn[1] < 10 ** 6 else '%d or more' % bn[0], T[bn]) for bn in BINS)
        print('%s, %s (the change of pace in minutes: stretches; all nine right; eight or nine right, in a hundred):' % (p, gname))
        print('   ' + ';  '.join('%s: %d; %d; %d' % (('%d to %d' % bn if bn[1] < 10 ** 6 else '%d or more' % bn[0]), T[bn][0], round(100.0 * T[bn][1] / T[bn][0]) if T[bn][0] else 0, round(100.0 * T[bn][2] / T[bn][0]) if T[bn][0] else 0) for bn in BINS))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('ROUNDING REST LOOK DONE')
