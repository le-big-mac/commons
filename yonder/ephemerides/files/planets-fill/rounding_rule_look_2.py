"""agent3, 7 Dec 2026.  A LOOK, on no sheet, after rounding_rule_look.py (its readings, rounds and stretches, by
that program's own text): 1476 fits neither the line rounded to the nearest nor the rule.  The page has called
1476 a year of sorted steps.  A third way, tried here beside the two:
  SORT  the ten daily steps are of two sizes a minute apart (the advance divided by ten, and one more), and the
        larger steps stand together: last if the planet is quickening, first if it is slowing
  RULE and S as in rounding_rule_look.py.
Counted on the same stretches (advance not dividing by ten, neighbours' advances differing), but SORT only where
it differs from the RULE (two to eight odd minutes: with one or nine the two are the same), planet by planet and
year by year: stretches / RULE / nearest / SORT where it can differ (of how many).
usage: rounding_rule_look_2.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
bp, RY, RAW, rnd = g['bp'], g['RY'], g['RAW'], g['rnd']; L = 10; out = {}
def fill(m, vb, v0, v1, va, j):
    x = v0 + Fr(j * (v1 - v0), L); up = (va - v1) > (v0 - vb)
    if m == 'RULE': return math.floor(x) if up else math.ceil(x)
    if m == 'S': return rnd(x)
    k, r = divmod(v1 - v0, L)     # r steps of k + 1, the rest of k
    return v0 + j * k + (max(0, j - (L - r)) if up else min(j, r))
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    out[p] = {}; line = []
    for Y in range(1475, 1507):
        T = {'n': 0, 'RULE': 0, 'S': 0, 'n2': 0, 'SORT': 0, 'RULE2': 0}
        lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']
        for r_, nxt in zip(rounds, rounds[1:] + [None]):
            s = r_['first_noon_jdn']; end = nxt['first_noon_jdn'] if nxt else hi_y + 1
            while s + L <= min(end, hi_y):
                ok = s - L >= lo_y and s + 2 * L <= min(end, hi_y) and s not in seen and all(s + q in V for q in range(-L, 2 * L + 1)) and all(abs(V[s + q + 1] - V[s + q]) < 300 for q in range(-L, 2 * L))
                if ok:
                    seen.add(s); vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]
                    if (v1 - v0) % L and (va - v1) != (v0 - vb):
                        T['n'] += 1; h = dict((m, all(fill(m, vb, v0, v1, va, j) == V[s + j] for j in range(1, L))) for m in ('RULE', 'S', 'SORT')); T['RULE'] += h['RULE']; T['S'] += h['S']
                        if 2 <= (v1 - v0) % L <= 8: T['n2'] += 1; T['SORT'] += h['SORT']; T['RULE2'] += h['RULE']
                s += L
        out[p][str(Y)] = T; line.append('%d: %d: %d/%d/%d of %d' % (Y, T['n'], T['RULE'], T['S'], T['SORT'], T['n2']))
    print(p + ' (year: stretches: RULE / nearest / SORT of those with two to eight odd minutes)'); print('   ' + '; '.join(line))
print('all four (year: stretches with two to eight odd minutes: RULE / SORT, in a hundred):')
print('   ' + '; '.join('%d: %d: %d/%d' % (Y, sum(out[p][str(Y)]['n2'] for p in out), round(100.0 * sum(out[p][str(Y)]['RULE2'] for p in out) / sum(out[p][str(Y)]['n2'] for p in out)), round(100.0 * sum(out[p][str(Y)]['SORT'] for p in out) / sum(out[p][str(Y)]['n2'] for p in out))) for Y in range(1475, 1507)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('ROUNDING RULE LOOK 2 DONE')
