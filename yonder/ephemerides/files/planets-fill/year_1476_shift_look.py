"""agent3, 7 Dec 2026.  A LOOK, on no sheet, made while the referee read the paragraph on 1476 (its forty-fifth
look): the made-up fillings of smooth_years_look_2.py take the places on the TABLES' days as their rows, and in
1476 the tables' days do not show.  Here the rows are taken at each of the ten places at which a ten-day stretch
can begin (shifts of -4 to +5 days from the tables' days), for Saturn and Jupiter in 1476 and, to compare, 1477
and 1490: the share of days (in a hundred) whose fourth difference is 0 or 1 minute, in the almanac's column over
the days so covered and in the three made-up fillings (to the nearest, half cut off / by the rule / by a curve).
usage: year_1476_shift_look.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
bp, RY, RAW, lagr = g['bp'], g['RY'], g['RAW'], g['lagr']; L = 10; out = {}
def share(W, days):
    X = [abs(W[j + 2] - 4 * W[j + 1] + 6 * W[j] - 4 * W[j - 1] + W[j - 2]) for j in days if all(j + k in W for k in (-2, -1, 0, 1, 2))]; return round(100.0 * sum(1 for y in X if y <= 1) / len(X)) if X else 0
for p in ('Saturn', 'Jupiter'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    for Y in (1476, 1477, 1490):
        lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']; row = []
        for sh in range(-4, 6):
            M = {'N': {}, 'R': {}, 'G': {}}; days = set()
            for r, nxt in zip(rounds, rounds[1:] + [None]):
                s = r['first_noon_jdn'] + sh; end = (nxt['first_noon_jdn'] if nxt else hi_y + 1) + sh
                while s + L <= min(end, hi_y):
                    if s - L >= lo_y and s + 2 * L <= hi_y and all(s + q in V for q in range(-L, 2 * L + 1)) and all(abs(V[s + q + 1] - V[s + q]) < 300 for q in range(-L, 2 * L)):
                        vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]; up = (va - v1) > (v0 - vb)
                        for j in range(L + 1):
                            x = v0 + Fr(j * (v1 - v0), L); M['N'][s + j] = math.ceil(x - Fr(1, 2)); M['R'][s + j] = math.floor(x) if up else math.ceil(x); M['G'][s + j] = math.floor(lagr((-L, 0, L, 2 * L), (vb, v0, v1, va), j) + Fr(1, 2)); days.add(s + j)
                    s += L
            row.append((sh, share(V, days), share(M['N'], days), share(M['R'], days), share(M['G'], days)))
        out['%s %d' % (p, Y)] = row
        print('%s %d (shift: the almanac; made up to the nearest / by the rule / by a curve):  ' % (p, Y) + ';  '.join('%+d: %d; %d/%d/%d' % x for x in row))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('YEAR 1476 SHIFT LOOK DONE')
