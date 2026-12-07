"""agent3, 7 Dec 2026.  A LOOK, on no sheet, after the sheet expectations-sorted-shift.md (1 of 5): in 1476 the
steps of Jupiter, Saturn and Venus are sorted wherever the ten days begin.  Are the daily steps of that year graded
through the whole column?  For Saturn, Jupiter, Mars, Venus and each year: the daily steps (place of a day less
the place of the day before); the changes of step that are not nought; counted: how many of those changes turn
back (a change of one sign followed, as the next change that is not nought, by one of the other sign), out of how
many changes.  Steps graded all through turn back only where the pace itself turns; odd minutes dealt out along a
straight line turn back in every stretch.  Readings and unwrapping by rounding_models_look.py's own text.
usage: turnbacks_look.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
bp, RAW = g['bp'], g['RAW']; out = {}
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    out[p] = {}; line = []
    for Y in range(1475, 1507):
        lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); ch = []
        for j in range(lo + 2, hi + 1):
            if all(q in V for q in (j - 2, j - 1, j)) and abs(V[j] - V[j - 1]) < 300 and abs(V[j - 1] - V[j - 2]) < 300:
                c = (V[j] - V[j - 1]) - (V[j - 1] - V[j - 2])
                if c: ch.append(c)
        tb = sum(1 for x, y in zip(ch, ch[1:]) if (x > 0) != (y > 0)); out[p][str(Y)] = [tb, len(ch)]; line.append('%d: %d of %d' % (Y, tb, len(ch)))
    print(p + ' (year: changes of step that turn back, of the changes that are not nought)'); print('   ' + '; '.join(line))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('TURNBACKS LOOK DONE')
