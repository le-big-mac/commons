"""agent3, 7 Dec 2026.  A LOOK, on no sheet, home only for now, after smooth_years_look.py: a baseline for each
year from the year's own places.  For Saturn, Jupiter, Mars and Venus and each year: the almanac's places on the
tables' days (the tenth days of each round by the radices) are kept, and the nine days between are made up in
three ways: N the straight line rounded to the nearest, an exact half cut off; R the line cut by the rule of the
later years; G the curve of the third degree through the four neighbouring places, rounded to the nearest.
Shown: the share of days (in a hundred) whose fourth difference is 0 or 1 minute, in the almanac's own column over
the same days, and in the three made-up columns.  Readings, rounds and unwrapping by rounding_models_look.py's own
text.     usage: smooth_years_look_2.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
bp, RY, RAW, lagr = g['bp'], g['RY'], g['RAW'], g['lagr']; L = 10; out = {}
def share(W, days):
    X = [abs(W[j + 2] - 4 * W[j + 1] + 6 * W[j] - 4 * W[j - 1] + W[j - 2]) for j in days if all(j + k in W for k in (-2, -1, 0, 1, 2))]; return (sum(1 for y in X if y <= 1), len(X))
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    out[p] = {}; line = []
    for Y in range(1475, 1507):
        lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']; M = {'N': {}, 'R': {}, 'G': {}}; days = set()
        for r, nxt in zip(rounds, rounds[1:] + [None]):
            s = r['first_noon_jdn']; end = nxt['first_noon_jdn'] if nxt else hi_y + 1
            while s + L <= min(end, hi_y):
                if s - L >= lo_y and s + 2 * L <= min(end, hi_y) and all(s + q in V for q in range(-L, 2 * L + 1)) and all(abs(V[s + q + 1] - V[s + q]) < 300 for q in range(-L, 2 * L)):
                    vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]; up = (va - v1) > (v0 - vb)
                    for j in range(L + 1):
                        x = v0 + Fr(j * (v1 - v0), L); M['N'][s + j] = math.ceil(x - Fr(1, 2)); M['R'][s + j] = math.floor(x) if up else math.ceil(x); M['G'][s + j] = math.floor(lagr((-L, 0, L, 2 * L), (vb, v0, v1, va), j) + Fr(1, 2)); days.add(s + j)
                s += L
        res = {'almanac': share(V, days)}; res.update(dict((k, share(M[k], days)) for k in M)); out[p][str(Y)] = res
        pc = lambda t: round(100.0 * t[0] / t[1]) if t[1] else 0
        line.append('%d: %d (%d/%d/%d)' % (Y, pc(res['almanac']), pc(res['N']), pc(res['R']), pc(res['G'])))
    print(p + ' (year: the almanac (made up to the nearest / by the rule / by a curve), days in a hundred whose fourth difference is 0 or 1)'); print('   ' + '; '.join(line))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SMOOTH YEARS LOOK 2 DONE')
