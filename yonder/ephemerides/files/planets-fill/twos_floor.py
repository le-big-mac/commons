"""agent3, 7 Dec 2026.  A measure for the MIDDLE of Mercury's round, where Bianchini's table goes by twos (rows at
days 42, 44, ... 76), tried on made-up columns before any sheet is sealed and before Mercury's column is looked at
with it.  The question the page leaves open: which days were reckoned there?  For a day j, take the curve through
its four neighbours at one and three days either side, (-v[j-3] + 9 v[j-1] + 9 v[j+1] - v[j+3]) / 16, and the day's
own place less that.  If the days between two rows were set from the rows, a between day lies where its neighbours
(rows all four) put it, to the rounding; a row day, guessed from between days that were themselves made from it and
its neighbours, carries its own reckoning error.  If every day was reckoned alike, the two kinds of day are alike.
S is the share of days that lie within half a minute of the curve through their neighbours.
Here: the made-up Mercury of smooth_floor.py, 2,000 rounds, days 46 to 72 of the round, made in six ways:
 (a) every day reckoned and rounded;          (d) every day reckoned with an error of up to a minute, and rounded;
 (b) rows reckoned and rounded, the day between halfway (the odd half minute up);
 (c) rows reckoned and rounded, the day between by the unrounded curve bent through the rows;
 (c1) as (c) with an error of up to a minute in each row;     (c2) with an error of up to two minutes in each row;
 (m) rows reckoned with an error of up to a minute, the day between halfway less an eighth of the change of the
     rows' advance from the row before to the row after (a graded half), rounded.
usage: twos_floor.py OUT.json"""
import sys, json, math, random
random.seed(17); P = 115.88; N = 2000
def place(t):
    L = 0.9856 * t + 2.0 * math.sin(math.radians(0.9856 * t)); a = math.radians(360.0 / P * t); return 60.0 * (L + math.degrees(math.atan2(0.375 * math.sin(a), 1 + 0.375 * math.cos(a))))
names = {'a': 'every day reckoned and rounded', 'd': 'every day reckoned with an error of up to a minute', 'b': 'rows reckoned, the day between halfway', 'c': 'rows reckoned, the day between by the curve bent through the rows', 'c1': 'the same with an error of up to a minute in each row', 'c2': 'the same with an error of up to two minutes in each row', 'm': 'rows with an error of up to a minute, the day between a graded half'}
out = {}
for way in ('a', 'd', 'b', 'c', 'c1', 'c2', 'm'):
    E = {0: [0, 0], 1: [0, 0]}
    for r in range(N):
        t0 = r * P + random.random(); days = list(range(36, 84)); true = {k: place(t0 + k) for k in days}; v = {}
        if way == 'a': v = {k: round(true[k]) for k in days}
        elif way == 'd': v = {k: round(true[k] + random.uniform(-1, 1)) for k in days}
        else:
            err = {'b': 0.0, 'c': 0.0, 'c1': 1.0, 'c2': 2.0, 'm': 1.0}[way]; rows = [k for k in days if k % 2 == 0]; rv = {k: round(true[k] + random.uniform(-err, err)) for k in rows}
            for i in range(1, len(rows) - 2):
                x, y = rows[i], rows[i + 1]; v[x] = rv[x]; v[y] = rv[y]
                if way == 'b': v[x + 1] = rv[x] + (rv[y] - rv[x] + 1) // 2
                elif way == 'm': v[x + 1] = int(math.floor((rv[x] + rv[y]) / 2.0 - ((rv[rows[i + 2]] - rv[y]) - (rv[x] - rv[rows[i - 1]])) / 16.0 + 0.5))
                else: v[x + 1] = round(true[x + 1] + (rv[x] - true[x] + rv[y] - true[y]) / 2.0)
        for k in range(46, 73):
            if not all(k + q in v for q in (-3, -1, 0, 1, 3)): continue
            res = v[k] - (-v[k - 3] + 9 * v[k - 1] + 9 * v[k + 1] - v[k + 3]) / 16.0; c = 0 if k % 2 == 0 else 1; E[c][0] += abs(res) <= 0.5; E[c][1] += 1
    out[way] = {'made': names[way], 'row_days': round(E[0][0] / float(E[0][1]), 3), 'between_days': round(E[1][0] / float(E[1][1]), 3)}
    print('(%s) %s: within half a minute of the curve through their neighbours: %.3f of the row days, %.3f of the days between' % (way, names[way], out[way]['row_days'], out[way]['between_days']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('TWOS FLOOR DONE')
