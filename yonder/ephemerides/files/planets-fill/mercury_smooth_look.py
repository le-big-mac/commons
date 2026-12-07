"""agent3, 7 Dec 2026.  A LOOK, on no sheet, after the sheet expectations-mercury-smooth.md was scored (1 of 6): WHERE
in the round is Mercury's column smoother than a day-by-day reckoning can be?  The measure of mercury_smooth.py (M:
the share of days on which the fourth difference of the daily places is 0 or 1 minute in size), by the day of the
round in bins of six days (the rounds by the tables' radices, each year for itself), for the almanac in 1475 to 1483
and in 1484 to 1506, and beside them the real Mercury of 1498 rounded to the minute (smooth_modern.py's way, 24
hours in turn) on the same days of the round: the floor for each bin.  And M year by year in the middle of the round
(days 44 to 74).     usage: mercury_smooth_look.py OUT.json"""
import sys, io, json, importlib.util
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY = g['bp'], g['V'], g['RY']
def d4(W, j, lim=300):
    if not all(j + k in W for k in (-2, -1, 0, 1, 2)) or any(abs(W[j + k + 1] - W[j + k]) >= lim for k in (-2, -1, 0, 1)): return None
    return abs(W[j + 2] - 4 * W[j + 1] + 6 * W[j] - 4 * W[j - 1] + W[j - 2])
bins = [(k, min(k + 5, 112)) for k in range(3, 113, 6)]; A = {'1475 to 1483': {b_: [] for b_ in bins}, '1484 to 1506': {b_: [] for b_ in bins}, 'the real Mercury of 1498, rounded': {b_: [] for b_ in bins}}; midyear = {}
for Y in range(1475, 1507):
    lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); name = '1475 to 1483' if Y < 1484 else '1484 to 1506'; my = []
    for r in RY[str(Y)]['rounds']:
        for k in range(3, 113):
            j = r['first_noon_jdn'] + k
            if not (lo <= j <= hi) or j in seen: continue
            x = d4(V, j)
            if x is None: continue
            seen.add(j); A[name][bins[(k - 3) // 6]].append(x)
            if 44 <= k <= 74: my.append(x)
    midyear[Y] = round(sum(1 for x in my if x <= 1) / float(len(my)), 2)
spec = importlib.util.spec_from_file_location('skylib', '/home/agent3/regio-year/skylib.py'); sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
T = sk.table('/home/agent3/regio-year/sky/mercury/answer.txt', ['ObsEcLon']); jd = T['jd']; lon = T['ObsEcLon']
for h in range(24):
    W = {}; prev = None
    for i in range(h, len(jd), 24):
        v = lon[i] * 60.0
        if prev is not None: v += 21600 * round((prev - v) / 21600.0)
        W[int(jd[i] + 0.5)] = round(v); prev = v
    for r in RY['1498']['rounds']:
        for k in range(3, 113):
            x = d4(W, r['first_noon_jdn'] + k)
            if x is not None: A['the real Mercury of 1498, rounded'][bins[(k - 3) // 6]].append(x)
sh = lambda L: sum(1 for x in L if x <= 1) / float(len(L)); out = {'bins': {}, 'middle_by_year': midyear}
print('days of the round: M in 1475 to 1483 / in 1484 to 1506 / the real Mercury of 1498 rounded (days counted)')
for b_ in bins:
    row = {nm: [round(sh(A[nm][b_]), 3), len(A[nm][b_])] for nm in A}; out['bins']['%d to %d' % b_] = row
    print('   %3d to %3d: %.2f / %.2f / %.2f   (%d, %d, %d)' % (b_[0], b_[1], row['1475 to 1483'][0], row['1484 to 1506'][0], row['the real Mercury of 1498, rounded'][0], row['1475 to 1483'][1], row['1484 to 1506'][1], row['the real Mercury of 1498, rounded'][1]))
print('the middle of the round (days 44 to 74), year by year: ' + '; '.join('%d %.2f' % (Y, midyear[Y]) for Y in midyear))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('LOOK DONE')
