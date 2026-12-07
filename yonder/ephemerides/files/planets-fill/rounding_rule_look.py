"""agent3, 7 Dec 2026.  A LOOK, on no sheet, after rounding_models_look.py (same readings, rounds and stretches, by
that program's own text).  One rule that gives every day's place, held against the straight line rounded to the
nearest and against a curve:
  RULE  the straight line from the first place of a ten-day stretch to its last; the parts under a minute are cut
        off if the advance of the ten days after is greater than the advance of the ten days before (the planet is
        quickening), and rounded up if it is less (it is slowing)
  S     the same line, each day rounded to the nearest minute
  C     the curve of the third degree through the four places (ten days before, first, last, ten days after),
        rounded to the nearest
  ANTI  the rule turned round (rounded up where quickening, cut off where slowing)
Counted on the ten-day stretches between two of the tables' days whose advance does not divide by ten and whose
neighbours' advances differ (so that the rule says something and the three ways can differ): stretches in which
all nine days between come out to the minute; by planet and group of years, and year by year for all four together.
usage: rounding_rule_look.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
bp, RY, RAW, lagr, rnd = g['bp'], g['RY'], g['RAW'], g['lagr'], g['rnd']; L = 10; EARLY = [1475] + list(range(1477, 1485)); LATE = [1476] + list(range(1485, 1507)); M = ('RULE', 'S', 'C', 'ANTI'); out = {'by planet': {}, 'by year': {}}
def fill(m, vb, v0, v1, va, j):
    x = v0 + Fr(j * (v1 - v0), L); up = (va - v1) > (v0 - vb)
    if m == 'RULE': return math.floor(x) if up else math.ceil(x)
    if m == 'ANTI': return math.ceil(x) if up else math.floor(x)
    if m == 'S': return rnd(x)
    return rnd(lagr((-L, 0, L, 2 * L), (vb, v0, v1, va), j))
BY = dict((Y, dict((m, 0) for m in M + ('n',))) for Y in range(1475, 1507))
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    out['by planet'][p] = {}
    for gname, YS in (('1475 and 1477 to 1484', EARLY), ('1476 and 1485 to 1506', LATE)):
        T = dict((m, 0) for m in M + ('n',))
        for Y in YS:
            lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']
            for r, nxt in zip(rounds, rounds[1:] + [None]):
                s = r['first_noon_jdn']; end = nxt['first_noon_jdn'] if nxt else hi_y + 1
                while s + L <= min(end, hi_y):
                    ok = s - L >= lo_y and s + 2 * L <= min(end, hi_y) and s not in seen and all(s + q in V for q in range(-L, 2 * L + 1)) and all(abs(V[s + q + 1] - V[s + q]) < 300 for q in range(-L, 2 * L))
                    if ok:
                        seen.add(s); vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]
                        if (v1 - v0) % L and (va - v1) != (v0 - vb):
                            T['n'] += 1; BY[Y]['n'] += 1
                            for m in M:
                                h = all(fill(m, vb, v0, v1, va, j) == V[s + j] for j in range(1, L)); T[m] += h; BY[Y][m] += h
                    s += L
        out['by planet'][p][gname] = T
        print('%s, %s: %d stretches; all nine days right by the RULE in %d (%d in a hundred), by the line rounded to the nearest in %d (%d), by the curve in %d (%d), by the rule turned round in %d (%d)' % (p, gname, T['n'], T['RULE'], round(100.0 * T['RULE'] / T['n']), T['S'], round(100.0 * T['S'] / T['n']), T['C'], round(100.0 * T['C'] / T['n']), T['ANTI'], round(100.0 * T['ANTI'] / T['n'])))
for gname, YS in (('1475 and 1477 to 1484', EARLY), ('1476 and 1485 to 1506', LATE)):
    T = dict((m, sum(out['by planet'][p][gname][m] for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'))) for m in M + ('n',)); out['by planet']['all four, ' + gname] = T
    print('ALL FOUR, %s: %d stretches; RULE %d (%d in a hundred), nearest %d (%d), curve %d (%d), rule turned round %d (%d)' % (gname, T['n'], T['RULE'], round(100.0 * T['RULE'] / T['n']), T['S'], round(100.0 * T['S'] / T['n']), T['C'], round(100.0 * T['C'] / T['n']), T['ANTI'], round(100.0 * T['ANTI'] / T['n'])))
print('year by year, all four planets (stretches: RULE / nearest / curve / turned round, in a hundred):')
print('   ' + '; '.join('%d: %d: %s' % (Y, BY[Y]['n'], '/'.join('%d' % round(100.0 * BY[Y][m] / BY[Y]['n']) for m in M)) for Y in range(1475, 1507)))
out['by year'] = dict((str(Y), BY[Y]) for Y in BY); json.dump(out, open(sys.argv[1], 'w'), indent=1); print('ROUNDING RULE LOOK DONE')
