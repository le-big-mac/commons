"""agent3, 7 Dec 2026.  The measure of mercury_third_look.py tried on made-up columns (after that look, which was
on no sheet, and before any sheet is sealed on it).  For four places three days apart end to end, the third
difference v[j+3] - 3 v[j+2] + 3 v[j+1] - v[j] is the whole advance of the three days less three times the middle
day's step; so it is 0 or 1 minute in size exactly when the middle day's step is a third of the three days' advance
to the nearest minute.  Counted for the fours that begin on a row day of the table (one whole row), on the day
after a row and on the day before one, where the table goes by threes (rows at days 0, 3, ... 39 and 76, 79, ...
112 of a round), on a made-up Mercury of 2,000 rounds made in six ways:
 (a) every day reckoned and rounded;                 (g) each day's motion, to the whole minute, added to the day before;
 (b) rows reckoned and rounded, the two days between dealt out evenly (the odd minutes at either end);
 (t) rows reckoned and rounded, the middle day's step a third of the row's advance to the nearest minute, the two
     outer steps parted by the change of pace (taken from the rows on either side) and made to fit;
 (c) rows reckoned and rounded, the days between by the unrounded curve bent through the rows (smooth_floor.py's way);
 (e) rows reckoned and rounded, the days between by a curve through the four nearest rows.
usage: third_floor.py OUT.json"""
import sys, json, math, random
random.seed(13); P = 115.88; N = 2000
def place(t):
    L = 0.9856 * t + 2.0 * math.sin(math.radians(0.9856 * t)); a = math.radians(360.0 / P * t); return 60.0 * (L + math.degrees(math.atan2(0.375 * math.sin(a), 1 + 0.375 * math.cos(a))))
def lagr(xs, ys, x):
    s = 0.0
    for i in range(4):
        w = 1.0
        for j in range(4):
            if i != j: w *= (x - xs[j]) / float(xs[i] - xs[j])
        s += w * ys[i]
    return s
names = {'a': 'every day reckoned and rounded', 'g': 'each day\'s motion to the whole minute added to the day before', 'b': 'rows reckoned, the days between dealt out evenly', 't': 'rows reckoned, the middle step a third of the row\'s advance, the outer steps parted by the change of pace', 'c': 'rows reckoned, the days between by the curve bent through the rows', 'e': 'rows reckoned, the days between by a curve through four rows'}
ROWS1 = list(range(-6, 46, 3)); ROWS2 = list(range(70, 122, 3)); out = {}
def make(way, t0):
    days = list(range(-8, 124)); true = {k: place(t0 + k) for k in days}
    if way == 'a': return {k: round(true[k]) for k in days}
    if way == 'g':
        v = {days[0]: round(true[days[0]])}
        for k in days[1:]: v[k] = v[k - 1] + round(true[k] - true[k - 1])
        return v
    v = {}
    for rows in (ROWS1, ROWS2):
        rv = {k: round(true[k]) for k in rows}
        for i in range(1, len(rows) - 2):
            x, y = rows[i], rows[i + 1]; v[x] = rv[x]; v[y] = rv[y]; D = rv[y] - rv[x]
            if way == 'b':
                q, rem = divmod(D, 3); st = [q, q, q]
                if rem == 1: st[random.choice((0, 2))] += 1
                elif rem == 2: st[0] += 1; st[2] += 1
                v[x + 1] = rv[x] + st[0]; v[x + 2] = v[x + 1] + st[1]
            elif way == 't':
                s2 = int(math.floor(D / 3.0 + 0.5)); d = ((rv[rows[i + 2]] - rv[y]) - (rv[x] - rv[rows[i - 1]])) / 18.0; s1 = int(math.floor(s2 - d + 0.5)); v[x + 1] = rv[x] + s1; v[x + 2] = v[x + 1] + s2
            elif way == 'c':
                ex, ey = rv[x] - true[x], rv[y] - true[y]; v[x + 1] = round(true[x + 1] + (2 * ex + ey) / 3.0); v[x + 2] = round(true[x + 2] + (ex + 2 * ey) / 3.0)
            else:
                xs = [rows[i - 1], x, y, rows[i + 2]]; ys = [rv[q] for q in xs]; v[x + 1] = round(lagr(xs, ys, x + 1)); v[x + 2] = round(lagr(xs, ys, x + 2))
    return v
for way in ('a', 'g', 'b', 't', 'c', 'e'):
    E = {c: [0, 0, 0] for c in (0, 1, 2)}
    for r in range(N):
        v = make(way, r * P + random.random())
        for k in list(range(0, 37)) + list(range(76, 110)):
            if not all(k + q in v for q in (0, 1, 2, 3)): continue
            c = (k if k < 42 else k - 76) % 3; d3 = v[k + 3] - 3 * v[k + 2] + 3 * v[k + 1] - v[k]; E[c][0] += d3 == 0; E[c][1] += abs(d3) <= 1; E[c][2] += 1
    out[way] = {'made': names[way], 'nought': {str(c): round(E[c][0] / float(E[c][2]), 3) for c in E}, 'one_or_less': {str(c): round(E[c][1] / float(E[c][2]), 3) for c in E}}
    print('(%s) %s: 1 or less on %.3f of the whole rows, %.3f and %.3f of the fours that begin a day after and a day before a row; nought on %.3f, %.3f, %.3f' % (way, names[way], *[out[way]['one_or_less'][c] for c in '012'], *[out[way]['nought'][c] for c in '012']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('THIRD FLOOR DONE')
