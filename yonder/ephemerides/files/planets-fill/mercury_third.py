"""agent3, 7 Dec 2026.  For the sheet expectations-mercury-third.md (sealed before this program is run): the count of
mercury_third_look.py for each year apart.  Where Bianchini's table for Mercury goes by threes (fours of places that
begin on days 0 to 36 and 76 to 109 of a round, the rounds by the tables' radices, each year for itself; the
readings and the rounds by mercury_rows.py's own text): the share of fours whose third difference
v[j+3] - 3 v[j+2] + 3 v[j+1] - v[j] is 0 or 1 minute in size, and the share where it is nought, for the fours that
are one whole row of the table, for those that begin on the day after a row and for those that begin on the day
before one.     usage: mercury_third.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY = g['bp'], g['V'], g['RY']; out = {'years': {}}
for Y in range(1475, 1507):
    lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); E = {c: [0, 0, 0] for c in (0, 1, 2)}
    for r in RY[str(Y)]['rounds']:
        for k in list(range(0, 37)) + list(range(76, 110)):
            j = r['first_noon_jdn'] + k
            if not (lo <= j and j + 3 <= hi) or j in seen or not all(j + q in V for q in (0, 1, 2, 3)) or any(abs(V[j + q + 1] - V[j + q]) >= 300 for q in (0, 1, 2)): continue
            seen.add(j); c = (k if k < 42 else k - 76) % 3; d3 = V[j + 3] - 3 * V[j + 2] + 3 * V[j + 1] - V[j]; E[c][0] += d3 == 0; E[c][1] += abs(d3) <= 1; E[c][2] += 1
    out['years'][str(Y)] = {str(c): E[c] for c in E}
    print('%d: 0 or 1 on %d of %d whole rows = %.3f; %.3f of the fours that begin a day after a row, %.3f a day before; nought on %.3f, %.3f, %.3f' % (Y, E[0][1], E[0][2], E[0][1] / float(E[0][2]), E[1][1] / float(E[1][2]), E[2][1] / float(E[2][2]), E[0][0] / float(E[0][2]), E[1][0] / float(E[1][2]), E[2][0] / float(E[2][2])))
L = json.load(open(D + 'mercury-third-look.json'))
for name, ys in (('1475 to 1483', range(1475, 1484)), ('1484 to 1506', range(1484, 1507))):
    tot = {c: [sum(out['years'][str(y)][str(c)][i] for y in ys) for i in (0, 1, 2)] for c in (0, 1, 2)}; assert all(tot[c] == L[name][str(c)] for c in (0, 1, 2)), 'the years do not add up to the look'
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MERCURY THIRD DONE (the years add up to the look\'s two stretches)')
