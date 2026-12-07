"""agent3, 7 Dec 2026.  A LOOK, on no sheet, made before the text on two ways of rounding went to its referee.
rounding_look.py counts only stretches that lie on a straight line cut at ONE height; where the height is not 1/2
they lie 'with the pace'.  What made them so?  Tried here on EVERY ten-day stretch between two of the tables' days
(evenly filled or not), for Saturn, Jupiter, Mars and Venus, in the two groups of years, six ways of filling the
nine days between from the printed places of the tables' days:
  S   the straight line from the first place to the last, each day rounded to the nearest minute
  S0  the same, the parts under a minute cut off;   S1  the same, rounded up
  Pb  the curve of the second degree through the row before, the first place and the last, rounded to the nearest
  Pa  the same through the first place, the last and the row after
  C   the curve of the third degree through the four rows (before, first, last, after), rounded to the nearest
Counted: stretches in which all nine days come out to the minute, and days that come out, by group of years; and
the same with the stretches parted by how much the advance changes from the stretch before to the stretch after
(under 4 minutes: a curve and a straight line hardly differ; 4 or more).
usage: rounding_models_look.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_look.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {}; L = 10"); g = {}; exec(src[a:b], g)
bp, RY, RAW = g['bp'], g['RY'], g['RAW']; L = 10; out = {}; EARLY = [1475] + list(range(1477, 1485)); LATE = [1476] + list(range(1485, 1507))
def rnd(x): return math.floor(x + Fr(1, 2))
def lagr(xs, ys, x):
    t = Fr(0)
    for i in range(len(xs)):
        w = Fr(ys[i])
        for k in range(len(xs)):
            if k != i: w *= Fr(x - xs[k], xs[i] - xs[k])
        t += w
    return t
MODELS = ('S', 'S0', 'S1', 'Pb', 'Pa', 'C')
def fill(m, vb, v0, v1, va, j):
    if m == 'S': return rnd(v0 + Fr(j * (v1 - v0), L))
    if m == 'S0': return math.floor(v0 + Fr(j * (v1 - v0), L))
    if m == 'S1': return math.ceil(v0 + Fr(j * (v1 - v0), L))
    if m == 'Pb': return rnd(lagr((-L, 0, L), (vb, v0, v1), j))
    if m == 'Pa': return rnd(lagr((0, L, 2 * L), (v0, v1, va), j))
    return rnd(lagr((-L, 0, L, 2 * L), (vb, v0, v1, va), j))
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    out[p] = {}
    for gname, YS in (('1475 and 1477 to 1484', EARLY), ('1476 and 1485 to 1506', LATE)):
        T = {}
        for Y in YS:
            lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']
            for r, nxt in zip(rounds, rounds[1:] + [None]):
                s = r['first_noon_jdn']; end = nxt['first_noon_jdn'] if nxt else hi_y + 1
                while s + L <= min(end, hi_y):
                    ok = s - L >= lo_y and s + 2 * L <= min(end, hi_y) and s not in seen and all(s + q in V for q in range(-L, 2 * L + 1)) and all(abs(V[s + q + 1] - V[s + q]) < 300 for q in range(-L, 2 * L))
                    if ok:
                        seen.add(s); vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]; ch = abs((va - v1) - (v0 - vb)); cls = 'under 4' if ch < 4 else '4 or more'
                        t = T.setdefault(cls, {'stretches': 0, 'days': 0, 'whole': dict((m, 0) for m in MODELS), 'hit': dict((m, 0) for m in MODELS)}); t['stretches'] += 1; t['days'] += L - 1
                        for m in MODELS:
                            h = sum(fill(m, vb, v0, v1, va, j) == V[s + j] for j in range(1, L)); t['hit'][m] += h; t['whole'][m] += h == L - 1
                    s += L
        out[p][gname] = T
        for cls in ('under 4', '4 or more'):
            t = T.get(cls)
            if not t: continue
            print('%s, %s, the advance changing by %s minutes from the stretch before to the stretch after: %d stretches' % (p, gname, cls, t['stretches']))
            print('   all nine days right:  ' + ';  '.join('%s %d (%d in a hundred)' % (m, t['whole'][m], round(100.0 * t['whole'][m] / t['stretches'])) for m in MODELS))
            print('   days right, of %d:  ' % t['days'] + ';  '.join('%s %d (%d)' % (m, t['hit'][m], round(100.0 * t['hit'][m] / t['days'])) for m in MODELS))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('ROUNDING MODELS LOOK DONE')
