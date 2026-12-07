"""agent3, 7 Dec 2026.  For the sheet expectations-mercury-twos.md (sealed before this program is run).  The middle
of Mercury's round, where Bianchini's table goes by twos (rows at days 42, 44, ... 76 of a round): which days were
reckoned?  The measure of twos_floor.py: a day's own place less the curve through its four neighbours at one and
three days either side, (-v[j-3] + 9 v[j-1] + 9 v[j+1] - v[j+3]) / 16; S is the share of days that lie within half a
minute of that curve.  Counted for the days 46 to 72 of each round (the rounds by the tables' radices, each year for
itself; the readings and rounds by mercury_rows.py's own text), for the table's row days and for the days between,
for 1485 to 1505, for 1475 to 1484, for 1506, and year by year.  A day is left out when one of the seven places from
three days before to three days after is missing or a step among them is 300 minutes or more.
usage: mercury_twos.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY = g['bp'], g['V'], g['RY']; out = {'years': {}}
for Y in range(1475, 1507):
    lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); E = {0: [0, 0], 1: [0, 0]}
    for r in RY[str(Y)]['rounds']:
        for k in range(46, 73):
            j = r['first_noon_jdn'] + k
            if not (lo <= j <= hi) or j in seen or not all(j + q in V for q in range(-3, 4)) or any(abs(V[j + q + 1] - V[j + q]) >= 300 for q in range(-3, 3)): continue
            seen.add(j); res = V[j] - (-V[j - 3] + 9 * V[j - 1] + 9 * V[j + 1] - V[j + 3]) / 16.0; c = 0 if (k - 42) % 2 == 0 else 1; E[c][0] += abs(res) <= 0.5; E[c][1] += 1
    out['years'][str(Y)] = {'row_days': E[0], 'between_days': E[1]}
tot = lambda ys, key: [sum(out['years'][str(y)][key][i] for y in ys) for i in (0, 1)]; out['stretches'] = {}
for name, ys in (('1475 to 1484', range(1475, 1485)), ('1485 to 1505', range(1485, 1506)), ('1506', (1506,))):
    r_, b_ = tot(ys, 'row_days'), tot(ys, 'between_days'); out['stretches'][name] = {'row_days': r_, 'between_days': b_}
    print('%s: within half a minute of the curve through their neighbours: %d of %d row days = %.3f; %d of %d days between = %.3f' % (name, r_[0], r_[1], r_[0] / float(r_[1]), b_[0], b_[1], b_[0] / float(b_[1])))
print('year by year (row days, days between): ' + '; '.join('%d %.2f %.2f' % (Y, out['years'][str(Y)]['row_days'][0] / float(out['years'][str(Y)]['row_days'][1]), out['years'][str(Y)]['between_days'][0] / float(out['years'][str(Y)]['between_days'][1])) for Y in range(1475, 1507)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MERCURY TWOS DONE')
