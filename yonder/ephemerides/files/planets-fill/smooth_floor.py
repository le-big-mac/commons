"""agent3, 7 Dec 2026.  A measure tried on NOTHING cases before any sheet is sealed and before Mercury's column is
looked at with it.  The question it is for: was a column reckoned for every day, or filled between reckoned days by
graded steps?  A place reckoned for a day and written to the minute carries its own rounding, a chance amount of up
to half a minute either way, and those amounts are independent from day to day.  The fourth difference of the daily
places (v[j+2] - 4 v[j+1] + 6 v[j] - 4 v[j-1] + v[j-2]) all but wipes out a smooth motion and multiplies the chance
amounts: for independent rounding its spread is the square root of 70/12, about 2.4 minutes.  So a column of places
each reckoned and rounded for itself CANNOT be smoother than that floor, whatever tables it was reckoned from; a
column that is smoother was not made day by day.  (A rougher one may be anything: slips of the reckoner, of the
printer, of my readers.)
Here: a made-up Mercury (a mean Sun with an equation of two degrees, a small circle of radius 0.375 turning once in
115.88 days), 200 rounds, in the parts where Bianchini's table goes by threes (days 1 to 38 and 77 to 114 of the
round; the fourth difference needs days 3 to 36 and 79 to 112).  Made in four ways: (a) every day reckoned and
rounded; (b) every third day reckoned and rounded, the two days between dealt out evenly in whole minutes; (c) every
third day reckoned, the days between filled by graded steps (the unrounded places of a curve through the reckoned
days, bent to pass through them, then rounded); (d) as (a) with a reckoner's error of up to a minute either way
added to each day.  For each: the share of days with a fourth difference of 0 or 1 minute in size, of 2 or less,
the middle size, and the same three for the row days and the other days apart.
usage: smooth_floor.py OUT.json"""
import sys, json, math, random
random.seed(7); P = 115.88; N = 200
def place(t):          # minutes of arc, not rounded
    L = 0.9856 * t + 2.0 * math.sin(math.radians(0.9856 * t)); a = math.radians(360.0 / P * t); return 60.0 * (L + math.degrees(math.atan2(0.375 * math.sin(a), 1 + 0.375 * math.cos(a))))
def d4(v, j): return v[j + 2] - 4 * v[j + 1] + 6 * v[j] - 4 * v[j - 1] + v[j - 2]
def stats(x):
    x = sorted(abs(y) for y in x); n = float(len(x)); return {'n': len(x), 'share_0_or_1': round(sum(1 for y in x if y <= 1) / n, 3), 'share_2_or_less': round(sum(1 for y in x if y <= 2) / n, 3), 'middle_size': x[len(x) // 2]}
out = {}; names = {'a': 'every day reckoned and rounded', 'b': 'every third day reckoned, the days between dealt out evenly', 'c': 'every third day reckoned, the days between by graded steps', 'd': 'every day reckoned, with an error of up to a minute either way'}
for way in 'abcd':
    on, off, sig = [], [], []
    for r in range(N):
        t0 = r * P + random.random(); days = list(range(-3, 120)); true = {k: place(t0 + k) for k in days}; v = {}
        if way == 'a': v = {k: round(true[k]) for k in days}
        elif way == 'd': v = {k: round(true[k] + random.uniform(-1, 1)) for k in days}
        else:
            rows = [k for k in days if k % 3 == 0]; rv = {k: round(true[k]) for k in rows}
            for x, y in zip(rows, rows[1:]):
                v[x] = rv[x]; v[y] = rv[y]
                if way == 'b':
                    q, rem = divmod(rv[y] - rv[x], 3); v[x + 1] = rv[x] + q + (1 if rem >= 1 else 0); v[x + 2] = v[x + 1] + q + (1 if rem >= 2 else 0)
                else:
                    ex, ey = rv[x] - true[x], rv[y] - true[y]; v[x + 1] = round(true[x + 1] + (2 * ex + ey) / 3.0); v[x + 2] = round(true[x + 2] + (ex + 2 * ey) / 3.0)
        for k in list(range(3, 37)) + list(range(79, 113)):
            (on if k % 3 == 0 else off).append(d4(v, k)); sig.append(d4(true, k))
    out[way] = {'made': names[way], 'all': stats(on + off), 'row_days': stats(on), 'other_days': stats(off), 'the_smooth_motion_alone_middle_size': round(sorted(abs(s) for s in sig)[len(sig) // 2], 3)}
    print('(%s) %s: fourth difference 0 or 1 on %.3f of the days, 2 or less on %.3f, middle size %d; row days %.3f, other days %.3f; the smooth motion alone has middle size %.3f' % (way, names[way], out[way]['all']['share_0_or_1'], out[way]['all']['share_2_or_less'], out[way]['all']['middle_size'], out[way]['row_days']['share_0_or_1'], out[way]['other_days']['share_0_or_1'], out[way]['the_smooth_motion_alone_middle_size']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SMOOTH FLOOR DONE')
