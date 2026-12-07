"""agent3, 7 Dec 2026.  For the sheet expectations-mercury-smooth.md (sealed before this program is run).
Is Mercury's column smoother than a column reckoned and rounded day by day can be?  The measure is that of
smooth_floor.py: the fourth difference of the daily places, v[j+2] - 4 v[j+1] + 6 v[j] - 4 v[j-1] + v[j-2], and M,
the share of days on which it is 0 or 1 minute in size.  Floor for places each reckoned and rounded for itself:
0.44; real columns filled between reckoned days read 0.55 to 0.57, the Moon, reckoned for every day, 0.09
(smooth_known.py).  Here, with the readings and the rounds of mercury_rows.py (its own text; the rounds begun where
the tables' radices put them, each year for itself): M, the share at 2 or less and the middle size,
 - in the parts of a round where the table goes by threes (days 3 to 36 and 79 to 112 of the round), for 1484 to
   1506 and for 1475 to 1483, over all days, on the table's row days and on the other days, and year by year;
 - in the middle of the round, where it goes by twos (days 44 to 74), the same.
A day is left out when one of the five places is missing or a step among them is 300 minutes or more.
usage: mercury_smooth.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY = g['bp'], g['V'], g['RY']
def d4(j):
    if not all(j + k in V for k in (-2, -1, 0, 1, 2)) or any(abs(V[j + k + 1] - V[j + k]) >= 300 for k in (-2, -1, 0, 1)): return None
    return abs(V[j + 2] - 4 * V[j + 1] + 6 * V[j] - 4 * V[j - 1] + V[j - 2])
def stats(x):
    x = sorted(x); n = float(len(x)); return {'days': len(x), 'share_0_or_1': round(sum(1 for y in x if y <= 1) / n, 3), 'share_2_or_less': round(sum(1 for y in x if y <= 2) / n, 3), 'middle_size': x[len(x) // 2]}
T = {}; Mid = {}
for Y in range(1475, 1507):
    lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); T[Y] = {0: [], 1: []}; Mid[Y] = {0: [], 1: []}
    for r in RY[str(Y)]['rounds']:
        for k in list(range(3, 37)) + list(range(79, 113)) + list(range(44, 75)):
            j = r['first_noon_jdn'] + k
            if not (lo <= j <= hi) or j in seen: continue
            x = d4(j)
            if x is None: continue
            seen.add(j)
            if 44 <= k <= 74: Mid[Y][0 if (k - 42) % 2 == 0 else 1].append(x)
            else: T[Y][0 if (k if k < 42 else k - 76) % 3 == 0 else 1].append(x)
out = {'threes': {}, 'twos': {}, 'threes_by_year': {str(Y): stats(T[Y][0] + T[Y][1]) for Y in T}}
for name, ys in (('1475 to 1483', range(1475, 1484)), ('1484 to 1506', range(1484, 1507))):
    for key, src2, what in (('threes', T, 'where the table goes by threes'), ('twos', Mid, 'in the middle, where it goes by twos')):
        on = [x for Y in ys for x in src2[Y][0]]; off = [x for Y in ys for x in src2[Y][1]]; out[key][name] = {'all': stats(on + off), 'row_days': stats(on), 'other_days': stats(off)}; s = out[key][name]
        print('%s, %s: %d days; fourth difference 0 or 1 on %.3f, 2 or less on %.3f, middle size %d; row days %.3f, other days %.3f' % (name, what, s['all']['days'], s['all']['share_0_or_1'], s['all']['share_2_or_less'], s['all']['middle_size'], s['row_days']['share_0_or_1'], s['other_days']['share_0_or_1']))
print('year by year, where the table goes by threes: ' + '; '.join('%d %.2f' % (Y, out['threes_by_year'][str(Y)]['share_0_or_1']) for Y in T))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MERCURY SMOOTH DONE')
