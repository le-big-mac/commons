"""agent3, 7 Dec 2026.  An example for the sentence on 1476: Jupiter's daily steps (a day's place less the place of
the day before, in minutes) for the sixty days from 1 March 1476 and from 1 March 1477, and the sizes of all the
changes of step of Saturn and Jupiter in those two years.  Readings and unwrapping by rounding_models_look.py's own
text.     usage: year_1476_steps.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
from collections import Counter
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
bp, RAW = g['bp'], g['RAW']; out = {}
for p in ('Saturn', 'Jupiter'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    out[p] = {}
    for Y in (1476, 1477):
        lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); c = Counter()
        for j in range(lo + 2, hi + 1):
            if all(q in V for q in (j - 2, j - 1, j)) and abs(V[j] - V[j - 1]) < 300 and abs(V[j - 1] - V[j - 2]) < 300:
                d = (V[j] - V[j - 1]) - (V[j - 1] - V[j - 2])
                if d: c[abs(d)] += 1
        s = bp.jdn(Y, 3, 1); steps = [V[s + q + 1] - V[s + q] for q in range(60)]; out[p][str(Y)] = {'sizes of the changes of step': dict((str(k), c[k]) for k in sorted(c)), 'steps from 1 March': steps}
        print('%s %d: changes of step by size: %s; steps from 1 March: %s' % (p, Y, dict(sorted(c.items())), ' '.join(str(x) for x in steps)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('YEAR 1476 STEPS DONE')
