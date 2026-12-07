"""agent3, 7 Dec 2026.  A LOOK on made-up columns, made while the referee read the paragraph on the Sun's first ten
years (its forty-sixth look): would rows TEN days apart give the picture that I read as rows FIVE days apart?
The Sun of the four rounds from June 1477 is reckoned from Bianchini's tables (sun_bianchini.py's own text), not
rounded; from it two columns are made up: FIVES (the place of every fifth day of the table's count rounded to the
nearest minute, the four days between on the straight line rounded to the nearest, an exact half cut off) and TENS
(the same with every tenth day and nine days between).  Counted on each, as sun_fives_count.py and
sun_fives_look.py count on the almanac: the five-day stretches at the rows' place of five that are whole to the
nearest (N5); the ten-day stretches whole as one ten at the rows' own figure of ten (T at the rows) and at the
figure five days off (T five off).  Beside them the almanac's own counts for the same rounds.
usage: sun_fives_made_up.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, VA = g['radix'], g['reckon'], g['V']; out = {}
def near(x): return math.ceil(x - Fr(1, 2))
def whole(V, s, L): return all(s + q in V for q in range(L + 1)) and (V[s + L] - V[s]) % L != 0 and all(V[s + j] == near(V[s] + Fr(j * (V[s + L] - V[s]), L)) for j in range(1, L))
def odd(V, s, L): return all(s + q in V for q in range(L + 1)) and (V[s + L] - V[s]) % L != 0
def counts(V, lo, hi, d0):
    n5 = [whole(V, s, 5) for s in range(lo, hi) if (s - d0) % 5 == 0 and odd(V, s, 5)]
    ta = [whole(V, s, 10) for s in range(lo, hi) if (s - d0) % 10 == 0 and odd(V, s, 10)]; tb = [whole(V, s, 10) for s in range(lo, hi) if (s - d0) % 10 == 5 and odd(V, s, 10)]
    return [sum(n5), len(n5)], [sum(ta), len(ta)], [sum(tb), len(tb)]
tot = {'FIVES': [[0, 0], [0, 0], [0, 0]], 'TENS': [[0, 0], [0, 0], [0, 0]], 'the almanac': [[0, 0], [0, 0], [0, 0]]}
for Y in (1477, 1478, 1479, 1480):
    t0 = radix(Y)[0]; t1 = radix(Y + 1)[0]; d0 = int(math.floor(t0 + 0.5)); lo, hi = d0, int(math.floor(t1 + 0.5))
    true = dict((j, Fr(reckon(j, Y, 'printed')).limit_denominator(10 ** 6)) for j in range(lo, hi + 11) if j < t1 + 12 and (j - t0) < 366)
    cols = {}
    for name, L in (('FIVES', 5), ('TENS', 10)):
        V = {}
        for s in range(lo, hi + 1, L):
            if s not in true or s + L not in true: continue
            v0, v1 = math.floor(true[s] + Fr(1, 2)), math.floor(true[s + L] + Fr(1, 2)); V[s] = v0; V[s + L] = v1
            for j in range(1, L): V[s + j] = near(v0 + Fr(j * (v1 - v0), L))
        cols[name] = V
    AL = {}; prev = None
    for j in range(lo - 1, hi + 12):
        if j in VA:
            v = VA[j]
            if prev is not None: v += 1800 * round((prev - v) / 1800.0)
            AL[j] = v; prev = v
    cols['the almanac'] = AL
    for name in cols:
        c = counts(cols[name], lo, hi - 10, d0)
        for k in range(3): tot[name][k][0] += c[k][0]; tot[name][k][1] += c[k][1]
for name in ('FIVES', 'TENS', 'the almanac'):
    t = tot[name]; out[name] = t; print('%s: five-day stretches at the rows\' place whole %d of %d; ten-day stretches whole at the rows\' own figure %d of %d, at the figure five days off %d of %d' % (name, t[0][0], t[0][1], t[1][0], t[1][1], t[2][0], t[2][1]))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN FIVES MADE UP DONE')
