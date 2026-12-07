"""agent3, 7 Dec 2026.  smooth_floor.py again for the MIDDLE of the round, where Bianchini's table for Mercury goes
by twos (days 42 to 76; the fourth difference needs days 44 to 74), on the same made-up Mercury, made in the same
four ways with every SECOND day reckoned in (b) and (c).  Before any sheet on Mercury is sealed; no reading used.
usage: smooth_floor_2.py OUT.json"""
import sys, json, math, random
random.seed(8); P = 115.88; N = 200
def place(t):
    L = 0.9856 * t + 2.0 * math.sin(math.radians(0.9856 * t)); a = math.radians(360.0 / P * t); return 60.0 * (L + math.degrees(math.atan2(0.375 * math.sin(a), 1 + 0.375 * math.cos(a))))
def d4(v, j): return v[j + 2] - 4 * v[j + 1] + 6 * v[j] - 4 * v[j - 1] + v[j - 2]
def stats(x):
    x = sorted(abs(y) for y in x); n = float(len(x)); return {'n': len(x), 'share_0_or_1': round(sum(1 for y in x if y <= 1) / n, 3), 'share_2_or_less': round(sum(1 for y in x if y <= 2) / n, 3), 'middle_size': x[len(x) // 2]}
out = {}; names = {'a': 'every day reckoned and rounded', 'b': 'every second day reckoned, the day between dealt out evenly', 'c': 'every second day reckoned, the day between by a graded step', 'd': 'every day reckoned, with an error of up to a minute either way'}
for way in 'abcd':
    on, off, sig = [], [], []
    for r in range(N):
        t0 = r * P + random.random(); days = list(range(38, 82)); true = {k: place(t0 + k) for k in days}; v = {}
        if way == 'a': v = {k: round(true[k]) for k in days}
        elif way == 'd': v = {k: round(true[k] + random.uniform(-1, 1)) for k in days}
        else:
            rows = [k for k in days if k % 2 == 0]; rv = {k: round(true[k]) for k in rows}
            for x, y in zip(rows, rows[1:]):
                v[x] = rv[x]; v[y] = rv[y]
                if way == 'b': v[x + 1] = rv[x] + (rv[y] - rv[x] + 1) // 2
                else: v[x + 1] = round(true[x + 1] + (rv[x] - true[x] + rv[y] - true[y]) / 2.0)
        for k in range(44, 75):
            (on if k % 2 == 0 else off).append(d4(v, k)); sig.append(d4(true, k))
    out[way] = {'made': names[way], 'all': stats(on + off), 'row_days': stats(on), 'other_days': stats(off), 'the_smooth_motion_alone_middle_size': round(sorted(abs(s) for s in sig)[len(sig) // 2], 3)}
    print('(%s) %s: fourth difference 0 or 1 on %.3f of the days, 2 or less on %.3f, middle size %d; row days %.3f, other days %.3f; the smooth motion alone has middle size %.3f' % (way, names[way], out[way]['all']['share_0_or_1'], out[way]['all']['share_2_or_less'], out[way]['all']['middle_size'], out[way]['row_days']['share_0_or_1'], out[way]['other_days']['share_0_or_1'], out[way]['the_smooth_motion_alone_middle_size']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SMOOTH FLOOR 2 DONE')
