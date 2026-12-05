"""agent3, 5 Dec 2026.  Every new and full Moon of one year of Regiomontanus's Ephemerides: the left-over between
the book's daily places and its printed hour, counted from four noons of the book alone (no place of the sky), as
../syzygies/four.py counts it.  For each Moon: the printed day, hour and minute, and the Sun's and the Moon's
degrees and minutes at four noons (the day before the printed day, the printed day, and the two days after).
Signs are not read: the Sun's sign is the one that puts its place within a degree and a half of the Sun's place by
a short modern formula for that noon; the Moon's at the printed day's noon is the one that puts it nearest to
seven and a half degrees short of the Sun (or of the point opposite), and at the other noons the one that gives it
eleven to sixteen degrees a day.  At each noon 6 minutes of arc are added to the Moon and the little table's
minutes taken away (the book's two rules), and the Sun is left as it stands; the one curve of the third degree
through the Moon's distance from the Sun (or from the point opposite) at the four noons; the moment at which it
passes nought between the two inner noons, less the printed hour, is the left-over.  A Moon whose outer noon is
missing (None) or cannot be right is counted from the three noons that stand.
usage: year.py MOONS.json OUT.json"""
import sys, os, json, math, statistics as st
UP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAB = json.load(open(os.path.join(UP, 'tabella.json'))); NUREMBERG_MOON = 6.0
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def tab_arc(lon_sun):
    k = int(lon_sun // 30) % 12; d = lon_sun % 30.0; a = int(d // 2) * 2; v0, v1 = TAB['rows'][str(a)][k], TAB['rows'][str(a + 2)][k]; return v0 + (v1 - v0) * (d - a) / 2.0
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777      # Julian calendar, the day number at noon
def sun_modern(jd):      # the Sun's place by a short formula, from the equinox of the date (good to a few hundredths of a degree near 2000, to a tenth or two in 1500): only to find the sign
    n = jd - 2451545.0; L = (280.460 + 0.9856474 * n) % 360.0; g = math.radians((357.528 + 0.9856003 * n) % 360.0); T = n / 36525.0
    return (L + (1.9146 - 0.004817 * T) * math.sin(g) + 0.019993 * math.sin(2 * g)) % 360.0
def with_sign(deg, minute, near, lo, hi):      # the place with the one sign that puts it between lo and hi degrees from 'near'
    fits = [30.0 * s + deg + minute / 60.0 for s in range(12) if lo <= wrap(30.0 * s + deg + minute / 60.0 - near) <= hi]; assert len(fits) == 1, (deg, minute, near, lo, hi, fits); return fits[0]
def cubic(E, f):
    x = [-1.0, 0.0, 1.0, 2.0]; s = 0.0
    for i in range(4):
        t = E[i]
        for j in range(4):
            if j != i: t *= (f - x[j]) / (x[i] - x[j])
        s += t
    return s
def root(fun):
    a, b = 0.0, 1.0; assert fun(a) <= 0 <= fun(b), (fun(a), fun(b))
    for _ in range(60):
        m = 0.5 * (a + b)
        if fun(m) < 0: a = m
        else: b = m
    return 0.5 * (a + b)
MOONS = json.load(open(sys.argv[1]))['rows']; out = []; flagged_rows = 0
for mo in MOONS:
    y, m, d = [int(v) for v in mo['key'].split('-')]; target = 180.0 if mo['kind'] == 'opposition' else 0.0; printed = 60 * mo['hour'] + mo['minute']; R = mo['noons']; assert len(R) == 4 and R[1] is not None and R[2] is not None, mo['key']
    j1 = jdn(y, m, d) - 44.0 / 1440.0      # about Nuremberg's noon; the Sun moves a twenty-fourth of a degree an hour, so nothing hangs on it
    S = [None] * 4; M = [None] * 4
    for k in range(4):
        if R[k] is not None: S[k] = with_sign(R[k]['sun_deg'], R[k]['sun_min'], sun_modern(j1 + k - 1), -1.5, 1.5)
    M[1] = with_sign(R[1]['moon_deg'], R[1]['moon_min'], S[1] + target - 7.5, -15.0, 15.0); M[2] = with_sign(R[2]['moon_deg'], R[2]['moon_min'], M[1], 11.0, 16.0)
    if R[0] is not None:
        fits = [30.0 * s + R[0]['moon_deg'] + R[0]['moon_min'] / 60.0 for s in range(12) if 11.0 <= wrap(M[1] - (30.0 * s + R[0]['moon_deg'] + R[0]['moon_min'] / 60.0)) <= 16.0]; M[0] = fits[0] if len(fits) == 1 else None
    if R[3] is not None:
        fits = [30.0 * s + R[3]['moon_deg'] + R[3]['moon_min'] / 60.0 for s in range(12) if 11.0 <= wrap(30.0 * s + R[3]['moon_deg'] + R[3]['moon_min'] / 60.0 - M[2]) <= 16.0]; M[3] = fits[0] if len(fits) == 1 else None
    sun_ok = lambda a, b: a is not None and b is not None and 55.999 <= 60.0 * wrap(b - a) <= 62.001
    inner_ok = sun_ok(S[1], S[2]); before_ok = R[0] is not None and M[0] is not None and sun_ok(S[0], S[1]); after_ok = R[3] is not None and M[3] is not None and sun_ok(S[2], S[3])
    flagged_rows += (R[0] is not None and not before_ok) + (R[3] is not None and not after_ok) + (not inner_ok)
    def E(k): return wrap(M[k] + (NUREMBERG_MOON - tab_arc(S[k])) / 60.0 - S[k] - target)
    o = {'key': mo['key'], 'kind': mo['kind'], 'printed': printed, 'from_nearer_noon_h': min(printed, 1440 - printed) / 60.0, 'inner_ok': bool(inner_ok), 'before_ok': bool(before_ok), 'after_ok': bool(after_ok), 'moon_motion_deg': wrap(M[2] - M[1])}
    if inner_ok:
        E1, E2 = E(1), E(2); assert E1 <= 0 <= E2, (mo['key'], E1, E2); o['left_line'] = 1440.0 * (-E1 / (E2 - E1)) - printed
        if before_ok and after_ok: o['noons_counted'] = 4; o['left'] = 1440.0 * root(lambda f: cubic([E(0), E1, E2, E(3)], f)) - printed
        elif before_ok: E0 = E(0); o['noons_counted'] = 3; o['left'] = 1440.0 * root(lambda f: E1 + f * (E2 - E0) / 2.0 + f * f * (E2 - 2 * E1 + E0) / 2.0) - printed
        elif after_ok: E3 = E(3); o['noons_counted'] = 3; o['left'] = 1440.0 * root(lambda f: cubic([3 * E1 - 3 * E2 + E3, E1, E2, E3], f)) - printed
        else: o['noons_counted'] = 2; o['left'] = o['left_line']
    else: o['noons_counted'] = 0; o['left'] = None
    out.append(o)
C = [o for o in out if o['left'] is not None and o['noons_counted'] >= 3]
def summ(rows):
    L = [o['left'] for o in rows]; return {'n': len(L), 'mean': st.mean(L), 'se': st.stdev(L) / math.sqrt(len(L)), 'sd': st.stdev(L), 'median': st.median(L), 'least': min(L), 'most': max(L), 'above_nought': sum(x > 0 for x in L)}
def line(x, y):
    mx, my = st.mean(x), st.mean(y); sxx = sum((a - mx) ** 2 for a in x); b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx; a0 = my - b * mx; res = [c - a0 - b * a for a, c in zip(x, y)]; s = math.sqrt(sum(r * r for r in res) / (len(x) - 2)); return {'slope': b, 'slope_se': s / math.sqrt(sxx), 'at_a_noon': a0, 'midway': a0 + 12 * b}
F = [o for o in C if o['kind'] == 'opposition']; N = [o for o in C if o['kind'] == 'conjunction']
res = {'rows': out, 'printed_in_the_year': len(out), 'counted': len(C), 'left_out': [o['key'] for o in out if o not in C], 'from_three_noons': [o['key'] for o in C if o['noons_counted'] == 3], 'rows_that_cannot_be_right': int(flagged_rows),
       'all': summ(C), 'full': summ(F), 'new': summ(N), 'full_less_new': st.mean(o['left'] for o in F) - st.mean(o['left'] for o in N), 'against_distance_from_noon': line([o['from_nearer_noon_h'] for o in C], [o['left'] for o in C]),
       'against_time_of_year': line([(int(o['key'][5:7]) - 1) * 30.5 + int(o['key'][8:10]) for o in C], [o['left'] for o in C])}
json.dump(res, open(sys.argv[2], 'w'), indent=1)
hm = lambda x: '%d:%02d' % (int(round(x)) // 60, int(round(x)) % 60)
print('Left-overs in minutes of time: the book\'s daily places (by its two rules) make the new or full Moon so much later than the printed hour; from four noons of the book alone')
print('  day         kind         printed | left over | noons | by a line through the two inner noons')
for o in out: print('  %s  %-11s  %6s  |  %s   |   %d   |  %s%s' % (o['key'], o['kind'], hm(o['printed']), ('%+6.1f' % o['left']) if o['left'] is not None else '   -- ', o['noons_counted'], ('%+6.1f' % o['left_line']) if 'left_line' in o else '   -- ', '' if (o['inner_ok'] and o['before_ok'] and o['after_ok']) else '   (inner rows right: %s; row before: %s; row after: %s)' % (o['inner_ok'], o['before_ok'], o['after_ok'])))
for k, t in (('all', 'all that are counted'), ('full', 'the full Moons'), ('new', 'the new Moons')):
    s = res[k]; print('%s: %d; mean %+.1f (%.1f), median %+.1f, spread %.1f, from %+.1f to %+.1f, above nought in %d of %d' % (t, s['n'], s['mean'], s['se'], s['median'], s['sd'], s['least'], s['most'], s['above_nought'], s['n']))
print('printed in the year: %d; counted: %d; left out: %s; from three noons: %s; rows that cannot be right: %d; full less new: %+.1f' % (res['printed_in_the_year'], res['counted'], ', '.join(res['left_out']) or 'none', ', '.join(res['from_three_noons']) or 'none', res['rows_that_cannot_be_right'], res['full_less_new']))
s = res['against_distance_from_noon']; print('a line against the printed hour\'s distance from the nearer noon: slope %+.2f a hour (%.2f), that is %+.1f standard errors; %.1f at a noon, %.1f midway' % (s['slope'], s['slope_se'], s['slope'] / s['slope_se'], s['at_a_noon'], s['midway']))
s = res['against_time_of_year']; print('a line against the day of the year: slope %+.3f a day (%.3f)' % (s['slope'], s['slope_se']))
