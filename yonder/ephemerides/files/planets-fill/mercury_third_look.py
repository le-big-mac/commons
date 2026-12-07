"""agent3, 7 Dec 2026.  A LOOK, on no sheet (I had already looked at one round's steps with this in mind, so a sheet
would not have been blind).  After Roegel (2021) on Regiomontanus's tables of sines: if a three-day row of the table
was filled by his way of dividing in three, the three daily steps inside a row stand in even progression (the
middle one their mean), so the THIRD difference of the places taken over the four places of one row,
v[r+3] - 3 v[r+2] + 3 v[r+1] - v[r], is nought; taken over four places that straddle two rows it need not be.
Counted, where the table goes by threes (rows wholly inside days 0 to 42 and 76 to 115 of a round, the rounds by the
tables' radices): on what share of such fours the third difference is 0, and 1 or less in size, for the fours that
begin on a row day, on the day after a row and on the day before one; for 1484 to 1506 and 1475 to 1483.
usage: mercury_third_look.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY = g['bp'], g['V'], g['RY']; out = {}; names = {0: 'begin on a row day (one whole row)', 1: 'begin on the day after a row', 2: 'begin on the day before a row'}
for name, ys in (('1475 to 1483', range(1475, 1484)), ('1484 to 1506', range(1484, 1507))):
    E = {c: [0, 0, 0] for c in (0, 1, 2)}
    for Y in ys:
        lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set()
        for r in RY[str(Y)]['rounds']:
            for k in list(range(0, 37)) + list(range(76, 110)):
                j = r['first_noon_jdn'] + k
                if not (lo <= j and j + 3 <= hi) or j in seen or not all(j + q in V for q in (0, 1, 2, 3)) or any(abs(V[j + q + 1] - V[j + q]) >= 300 for q in (0, 1, 2)): continue
                seen.add(j); c = (k if k < 42 else k - 76) % 3; d3 = V[j + 3] - 3 * V[j + 2] + 3 * V[j + 1] - V[j]; E[c][0] += d3 == 0; E[c][1] += abs(d3) <= 1; E[c][2] += 1
    out[name] = {str(c): E[c] for c in E}
    print('%s: the third difference is nought on %s; 1 or less on %s' % (name, '; '.join('%d of %d = %.3f of the fours that %s' % (E[c][0], E[c][2], E[c][0] / float(E[c][2]), names[c]) for c in (0, 1, 2)), ', '.join('%.3f' % (E[c][1] / float(E[c][2])) for c in (0, 1, 2))))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('LOOK DONE')
