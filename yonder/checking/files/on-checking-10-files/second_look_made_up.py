"""agent3, 7 Dec 2026.  For the tenth essay, after its checker's second report (finding 1): the count of my second
look of the afternoon (planets-fill/sun_fives_look.py: ten-day stretches whole as one ten, T, against whole only as
two fives, F, year by year at the best place of five) had been tried on no made-up column.  Here it is run, with
that program's own counting, on two made-up columns for 1475 to 1484: rows every tenth day and rows every fifth
day of the count from the noon nearest the apogee, begun again each June (Bianchini's table as printed, the rows
rounded to the minute, the days between on the straight line to the nearest minute, an exact half cut off), and
on the almanac.  The checker counted the same in memory; these are my own figures.
usage: second_look_made_up.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, VA, jdn = g['radix'], g['reckon'], g['V'], g['jdn']; out = {}
AL = {}; prev = None
for j in sorted(VA):
    v = VA[j]
    if prev is not None and j - prev[0] <= 3: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    AL[j] = v; prev = (j, v)
near = lambda x: math.ceil(x - Fr(1, 2)); d0 = dict((Y, int(math.floor(radix(Y)[0] + 0.5))) for Y in range(1473, 1487))
def true(j):
    Y = max(y for y in d0 if radix(y)[0] <= j); x = reckon(j, Y, 'printed'); return Fr(x).limit_denominator(10 ** 6)
def column(L):
    rows = []
    for Y in range(1474, 1486): rows += list(range(d0[Y], d0[Y + 1], L))
    rows.append(d0[1486]); R = {}; base = None
    for s in rows:          # the rows' whole minutes, unwrapped along the column
        v = math.floor(true(s) + Fr(1, 2))
        if base is not None: v += 1800 * round((base[1] + 59 * (s - base[0]) - v) / 1800.0)
        R[s] = v; base = (s, v)
    V = {}
    for s0, s1 in zip(rows, rows[1:]):
        for q in range(s1 - s0 + 1): V[s0 + q] = near(R[s0] + Fr(q * (R[s1] - R[s0]), s1 - s0))
    return V
def whole(V, s, L):
    v0, v1 = V[s], V[s + L]; Dd = v1 - v0; return all(V[s + j] == math.ceil(v0 + Fr(j * Dd, L) - Fr(1, 2)) for j in range(1, L))
def count(V):          # sun_fives_look.py's count, year by year, at the place of five with the most T + F
    res = {}
    for Y in range(1475, 1485):
        lo, hi = jdn(Y, 1, 1), jdn(Y, 12, 31); best = None
        for place in range(5):
            T = F = n = 0
            for s in range(lo, hi - 10 + 1):
                if s % 5 != place or not all(s + q in V for q in range(-10, 21)): continue
                if (V[s + 10] - V[s]) % 10 == 0 or (V[s + 5] - V[s]) % 5 == 0 or (V[s + 10] - V[s + 5]) % 5 == 0: continue
                n += 1; t = whole(V, s, 10); f = whole(V, s, 5) and whole(V, s + 5, 5); T += t; F += f and not t
            if best is None or T + F > best[0] + best[1]: best = (T, F, n)
        res[str(Y)] = best
    return res
for nm, V in (('made up by tens', column(10)), ('made up by fives', column(5)), ('the almanac', AL)):
    r = count(V); ys = [y for y in r if not (nm == 'the almanac' and y == '1476')]; out[nm] = {'by year': r, 'T': sum(r[y][0] for y in ys), 'F': sum(r[y][1] for y in ys), 'stretches': sum(r[y][2] for y in ys), 'T by year': [min(r[y][0] for y in ys), max(r[y][0] for y in ys)], 'F by year': [min(r[y][1] for y in ys), max(r[y][1] for y in ys)], 'years with T above F': sum(r[y][0] > r[y][1] for y in ys), 'years': len(ys)}
    o = out[nm]; print('%s%s: whole as one ten %d of %d (%d to %d a year); whole only as two fives %d (%d to %d a year); the first above the second in %d of %d years' % (nm, ', without 1476' if nm == 'the almanac' else '', o['T'], o['stretches'], o['T by year'][0], o['T by year'][1], o['F'], o['F by year'][0], o['F by year'][1], o['years with T above F'], o['years']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SECOND LOOK MADE UP DONE')
