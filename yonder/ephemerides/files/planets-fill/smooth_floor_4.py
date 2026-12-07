"""agent3, 7 Dec 2026.  After the referee's thirty-ninth look (reader-32/report-reader-39.md): its made-up cases made
again with a program of my own, on the made-up Mercury of smooth_floor.py, where the table goes by threes (days 3 to
36 and 79 to 112 of the round), 1,000 rounds each.  M is the share of days on which the fourth difference of the
daily places is 0 or 1 minute in size.
 (a) every day reckoned and rounded to the nearest minute;     (a2) every day reckoned and cut (the seconds dropped);
 (a3) every day's place made of three parts, each rounded to the minute apart, and added;
 (e) every third day reckoned and rounded, the days between by a curve through the four nearest rows, rounded;
 (c) every third day reckoned and rounded, the days between by graded steps (smooth_floor.py's way);
 (g) each place made from the place of the day before by adding that day's motion, taken to the whole minute.
usage: smooth_floor_4.py OUT.json"""
import sys, json, math, random
random.seed(11); P = 115.88; N = 1000
def parts(t):
    L = 60.0 * 0.9856 * t; e = 60.0 * 2.0 * math.sin(math.radians(0.9856 * t)); a = math.radians(360.0 / P * t); return L, e, 60.0 * math.degrees(math.atan2(0.375 * math.sin(a), 1 + 0.375 * math.cos(a)))
def place(t): return sum(parts(t))
def d4(v, j): return abs(v[j + 2] - 4 * v[j + 1] + 6 * v[j] - 4 * v[j - 1] + v[j - 2])
def lagr(xs, ys, x):
    s = 0.0
    for i in range(4):
        w = 1.0
        for j in range(4):
            if i != j: w *= (x - xs[j]) / float(xs[i] - xs[j])
        s += w * ys[i]
    return s
names = {'a': 'every day reckoned and rounded', 'a2': 'every day reckoned and cut', 'a3': 'every day made of three parts, each rounded apart', 'e': 'every third day reckoned, the days between by a curve through four rows', 'c': 'every third day reckoned, the days between by graded steps', 'g': 'each place the place of the day before with that day\'s motion to the whole minute'}; out = {}
for way in ('a', 'a2', 'a3', 'e', 'c', 'g'):
    X = []
    for r in range(N):
        t0 = r * P + random.random(); days = list(range(-9, 126)); true = {k: place(t0 + k) for k in days}; v = {}
        if way == 'a': v = {k: round(true[k]) for k in days}
        elif way == 'a2': v = {k: math.floor(true[k]) for k in days}
        elif way == 'a3': v = {k: sum(round(p) for p in parts(t0 + k)) for k in days}
        elif way == 'g':
            v[days[0]] = round(true[days[0]])
            for k in days[1:]: v[k] = v[k - 1] + round(true[k] - true[k - 1])
        else:
            rows = [k for k in days if k % 3 == 0]; rv = {k: round(true[k]) for k in rows}
            for i in range(1, len(rows) - 2):
                x, y = rows[i], rows[i + 1]; v[x] = rv[x]; v[y] = rv[y]
                if way == 'e':
                    xs = [rows[i - 1], x, y, rows[i + 2]]; ys = [rv[q] for q in xs]; v[x + 1] = round(lagr(xs, ys, x + 1)); v[x + 2] = round(lagr(xs, ys, x + 2))
                else:
                    ex, ey = rv[x] - true[x], rv[y] - true[y]; v[x + 1] = round(true[x + 1] + (2 * ex + ey) / 3.0); v[x + 2] = round(true[x + 2] + (ex + 2 * ey) / 3.0)
        for k in list(range(3, 37)) + list(range(79, 113)): X.append(d4(v, k))
    n = float(len(X)); out[way] = {'made': names[way], 'days': len(X), 'share_0_or_1': round(sum(1 for y in X if y <= 1) / n, 3), 'share_2_or_less': round(sum(1 for y in X if y <= 2) / n, 3)}
    print('(%s) %s: fourth difference 0 or 1 on %.3f of the days, 2 or less on %.3f' % (way, names[way], out[way]['share_0_or_1'], out[way]['share_2_or_less']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SMOOTH FLOOR 4 DONE')
