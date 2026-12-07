"""agent3, 7 Dec 2026.  My own count of the figures that the page's referee gave at its forty-second look
(reader-32/report-reader-42.md, findings 2 and 3), with the readings, rounds and measure of mercury_twos.py (its own
text): a day's place less the curve through its neighbours at one and three days either side; S is the share of
days within half a minute of that curve.
 (A) 1485 to 1505, S for the row days and for the days between, by the part of the stretch (days 46 to 50, 51 to 55,
     56 to 60, 61 to 66 and 67 to 72 of the round).
 (B) a made-up Mercury (twos_floor.py's), every day reckoned with an error of up to a minute, and every day rounded
     only: S for each day of the stretch apart, the least and the greatest.
 (C) one of the referee's three other measures, the one I could make again from its words: the fourth difference of
     each kind's own places, two days apart, v[j+4] - 4 v[j+2] + 6 v[j] - 4 v[j-2] + v[j-4], 3 minutes or less in size;
     for the row days and the days between, 1485 to 1505 and 1475 to 1484.
usage: after_42_counts.py OUT.json"""
import sys, io, json, math, random
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY = g['bp'], g['V'], g['RY']; out = {}; parts = [(46, 50), (51, 55), (56, 60), (61, 66), (67, 72)]; pct = lambda x: round(100.0 * x[0] / x[1])
A = {p: {0: [0, 0], 1: [0, 0]} for p in parts}; C = {nm: {0: [0, 0], 1: [0, 0]} for nm in ('1475 to 1484', '1485 to 1505')}
for Y in range(1475, 1506):
    lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); seen2 = set(); nm = '1475 to 1484' if Y < 1485 else '1485 to 1505'
    for r in RY[str(Y)]['rounds']:
        for k in range(46, 73):
            j = r['first_noon_jdn'] + k; c = 0 if (k - 42) % 2 == 0 else 1
            if lo <= j <= hi and j not in seen and all(j + q in V for q in range(-3, 4)) and all(abs(V[j + q + 1] - V[j + q]) < 300 for q in range(-3, 3)):
                seen.add(j)
                if Y >= 1485:
                    res = V[j] - (-V[j - 3] + 9 * V[j - 1] + 9 * V[j + 1] - V[j + 3]) / 16.0; p = [q for q in parts if q[0] <= k <= q[1]][0]; A[p][c][0] += abs(res) <= 0.5; A[p][c][1] += 1
            if lo <= j <= hi and j not in seen2 and all(j + q in V for q in range(-4, 5)) and all(abs(V[j + q + 1] - V[j + q]) < 300 for q in range(-4, 4)):
                seen2.add(j); d = V[j + 4] - 4 * V[j + 2] + 6 * V[j] - 4 * V[j - 2] + V[j - 4]; C[nm][c][0] += abs(d) <= 3; C[nm][c][1] += 1
out['A'] = {'%d to %d' % p: {'row_days': A[p][0], 'between_days': A[p][1]} for p in parts}
print('(A) 1485 to 1505, by the part of the stretch (row days, days between, in a hundred): ' + '; '.join('days %d to %d: %d, %d' % (p[0], p[1], pct(A[p][0]), pct(A[p][1])) for p in parts))
random.seed(42); P = 115.88
def place(t):
    L = 0.9856 * t + 2.0 * math.sin(math.radians(0.9856 * t)); a_ = math.radians(360.0 / P * t); return 60.0 * (L + math.degrees(math.atan2(0.375 * math.sin(a_), 1 + 0.375 * math.cos(a_))))
Bd = {'error': {k: [0, 0] for k in range(46, 73)}, 'rounded': {k: [0, 0] for k in range(46, 73)}}
for n in range(3000):
    t0 = n * P + random.random(); tr = {k: place(t0 + k) for k in range(40, 80)}
    for way in ('error', 'rounded'):
        v = {k: round(tr[k] + (random.uniform(-1, 1) if way == 'error' else 0.0)) for k in tr}
        for k in range(46, 73):
            res = v[k] - (-v[k - 3] + 9 * v[k - 1] + 9 * v[k + 1] - v[k + 3]) / 16.0; Bd[way][k][0] += abs(res) <= 0.5; Bd[way][k][1] += 1
out['B'] = {w: [min(pct(Bd[w][k]) for k in Bd[w]), max(pct(Bd[w][k]) for k in Bd[w])] for w in Bd}
print('(B) a made-up Mercury, day by day of the stretch: with an error of up to a minute on each day %d to %d in a hundred; rounded only %d to %d' % (*out['B']['error'], *out['B']['rounded']))
out['C'] = {nm: {'row_days': C[nm][0], 'between_days': C[nm][1]} for nm in C}
print('(C) the fourth difference of each kind\'s own places, two days apart, 3 or less in size: 1485 to 1505: %d and %d in a hundred; 1475 to 1484: %d and %d' % (pct(C['1485 to 1505'][0]), pct(C['1485 to 1505'][1]), pct(C['1475 to 1484'][0]), pct(C['1475 to 1484'][1])))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 42 COUNTS DONE')
