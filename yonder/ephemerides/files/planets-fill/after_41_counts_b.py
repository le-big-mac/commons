"""agent3, 7 Dec 2026.  Two of the referee's figures of its forty-first look counted its way, where my first
recount (after_41_counts.py) had counted otherwise or not at all:
 (A) the fours a day off, taken within the same 136 stretches that the rows mark out (my first recount took only
     the stretches with five such fours or more, and so had 80 of 135 and 81 of 134);
 (I) the look with the last row of each part (the fours that begin on days 39 and 112 of a round), which
     mercury_third_look.py leaves out: the rows of 1484 to 1506 at the tables' own days.
usage: after_41_counts_b.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'after_41_counts.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math, random'); b = src.index('# (A)'); g = {}; exec(src[a:b], g)
ALL, right, bp, V, RY, four = g['ALL'], g['right'], g['bp'], g['V'], g['RY'], g['four']; out = {}
S = {}
for Y in range(1485, 1506):
    for x in ALL[Y]: S.setdefault((Y, x['round'], x['part']), {0: [], 1: [], 2: []})[x['phase']].append(right(x))
big = {k: v for k, v in S.items() if len(v[0]) >= 5}; out['A'] = {'stretches': len(big), 'all_or_all_but_one': [sum(1 for v in big.values() if len(v[ph]) - sum(v[ph]) <= 1) for ph in (0, 1, 2)]}
print('(A) the %d stretches of five rows or more, 1485 to 1505: all right or all but one among the rows in %d, among the fours a day after a row in %d, a day before in %d' % (len(big), *out['A']['all_or_all_but_one']))
n = [0, 0]
for Y in range(1484, 1507):
    lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set()
    for r in RY[str(Y)]['rounds']:
        for k in list(range(0, 40, 3)) + list(range(76, 113, 3)):
            j = r['first_noon_jdn'] + k
            if not (lo <= j and j + 3 <= hi) or j in seen: continue
            x = four(j)
            if x is None: continue
            seen.add(j); n[0] += abs(x[0]) <= 1; n[1] += 1
out['I'] = n; print('(I) with the last row of each part, 1484 to 1506: %d of %d rows = %.3f' % (n[0], n[1], n[0] / float(n[1])))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 41 COUNTS B DONE')
