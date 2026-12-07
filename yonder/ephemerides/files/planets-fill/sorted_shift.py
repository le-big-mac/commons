"""agent3, 7 Dec 2026.  For the sheet expectations-sorted-shift.md (sealed before this program is run on the years
it names).  The point on three ways says that in 1476 the larger steps of a ten-day stretch stand together (the
SORT way of rounding_rule_look_2.py).  But steps that are graded smoothly through a whole column are sorted in any
ten days, wherever they begin.  Do the sorted stretches of a year stand between the TABLES' days?
For the planet and year named: the ten-day stretches begun at the tables' days by the radices (shift 0) and at
each of the nine other places (shifts -4 to +5 days); a stretch counts if its advance leaves two to eight odd
minutes and the advances of the ten days before and after differ; counted for each shift: stretches, those that the
SORT way gives in all nine days, and beside them those that the RULE gives and those that the straight line
rounded to the nearest gives (a straight filling seen a day off can pass for the rule: see the test run).  Readings, rounds and unwrapping by rounding_models_look.py's own text.
usage: sorted_shift.py OUT.json PLANET:YEAR [PLANET:YEAR ...]"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
bp, RY, RAW = g['bp'], g['RY'], g['RAW']; L = 10; out = {}
def fill(m, vb, v0, v1, va, j):
    x = v0 + Fr(j * (v1 - v0), L); up = (va - v1) > (v0 - vb)
    if m == 'RULE': return math.floor(x) if up else math.ceil(x)
    if m == 'S': return math.floor(x + Fr(1, 2))
    k, r = divmod(v1 - v0, L)
    return v0 + j * k + (max(0, j - (L - r)) if up else min(j, r))
for arg in sys.argv[2:]:
    p, Y = arg.split(':'); Y = int(Y); V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']; res = {}
    for sh in range(-4, 6):
        T = {'n': 0, 'SORT': 0, 'RULE': 0, 'S': 0}; seen = set()
        for r_, nxt in zip(rounds, rounds[1:] + [None]):
            s = r_['first_noon_jdn'] + sh; end = (nxt['first_noon_jdn'] if nxt else hi_y + 1) + sh
            while s + L <= min(end, hi_y):
                ok = s - L >= lo_y and s + 2 * L <= hi_y and s not in seen and all(s + q in V for q in range(-L, 2 * L + 1)) and all(abs(V[s + q + 1] - V[s + q]) < 300 for q in range(-L, 2 * L))
                if ok:
                    seen.add(s); vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]
                    if 2 <= (v1 - v0) % L <= 8 and (va - v1) != (v0 - vb):
                        T['n'] += 1
                        for m in ('SORT', 'RULE', 'S'): T[m] += all(fill(m, vb, v0, v1, va, j) == V[s + j] for j in range(1, L))
                s += L
        res[str(sh)] = T
    out[arg] = res
    print('%s %d (shift in days: stretches; SORT; RULE; nearest):  ' % (p, Y) + ';  '.join('%+d: %d; %d; %d; %d' % (sh, res[str(sh)]['n'], res[str(sh)]['SORT'], res[str(sh)]['RULE'], res[str(sh)]['S']) for sh in range(-4, 6)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SORTED SHIFT DONE')
