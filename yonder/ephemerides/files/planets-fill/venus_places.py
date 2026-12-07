"""agent3, 7 Dec 2026.  PLACES, not only advances, for the two rounds of Venus held against Bianchini's table.
The idea to be tried: the column Locus is the planet's true place counted from the MEAN SUN'S place at the moment the
round begins (the zero of the mean argument).  (At day 0 the table has 0;0 for the centre 0, 0;12 for 350 degrees and
0;26 for 200: about 0.58 of the Sun's equation of centre there, which is what the old theory gives for Venus at the
top of its small circle.)  Then, for every day g of the table,
    the almanac's place of Venus on day g  -  Locus(g + d)  =  the book's mean Sun at the round's first noon  -  d days of its motion,
modulo a sign of thirty degrees (the almanac's signs were not read), where Locus is the mix of the two sub-tables and
d the shift, both as after_33_counts.py found them with the print's wrong figures set right (1484: 0.60 of the way from
3 20 to 3 30, d = +0.75; 1490: the sub-table 5 50, d = +0.05).  The book's mean Sun at a noon: the printed Sun of that
day (sun-early/sun-first-printing.csv) less the equation of the circle fitted to the book's Sun of 1498
(sun-circle/fit-1498.out: greatest equation 2 degrees 10.25 minutes, far point 91.21 degrees, 0.9856442 degrees a day).
Printed for each round: the left side on each tenth day of the tens (its middle value and its range), the right side,
and the difference D of the two, folded into -15 to +15 degrees.
usage: venus_places.py OUT.json"""
import io, sys, json, math, csv, statistics, contextlib
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'after_33_counts.py', encoding='utf-8').read(); a = src.index('import io, sys, json, math, contextlib'); b = src.index("H = [i / 100.0 for i in range(0, 101)]"); OUT = sys.argv[1]; g0 = {}; sys.argv = ['x', '/dev/null']
exec(src[a:b], g0)
E = math.sin(math.radians(2 + 10.25 / 60.0)); A = 91.21; RATE = 0.9856442
SUN = {int(r['julian_day_number']): int(r['degrees']) * 60 + int(r['minutes']) for r in csv.DictReader(io.open('/home/agent3/regio-year/sun-early/sun-first-printing.csv', encoding='utf-8')) if r['degrees'].isdigit() and r['minutes'].isdigit()}


def mean_sun(j):
    """the book's mean Sun at the noon of day j, in degrees: the printed Sun (its sign from modern mean elements) less the equation"""
    T = (j - 2451545.0) / 36525.0; approx = (280.46646 + 36000.76983 * T) % 360.0          # near enough to fix the sign
    true = SUN[j] / 60.0; true += 30.0 * round((approx - true) / 30.0); L = true
    for _ in range(20):
        x = math.radians(L - A); L = true + math.degrees(math.atan(E * math.sin(x) / (1 + E * math.cos(x))))
    return L % 360.0, true % 360.0


out = {}
for name, n, folder, sa, sb, f, d in (('1484', 0, 'read-bianchini-venus', 'v320', 'v330', 0.60, 0.75), ('1490', 4, 'read-bianchini-venus-2', 'v550', 'v000', 0.00, 0.05)):
    ns, fixed = g0['load'](n, folder, sa, sb); V, s, Lc = ns['V'], ns['s'], ns['Lc']; days = [g for g in list(range(0, 191, 10)) + list(range(390, 561, 10)) if s + g in V]
    left = [(V[s + g] - ((1 - f) * Lc(sa, g + d) + f * Lc(sb, g + d))) % 1800.0 for g in days]; ref = left[0]; left = [ref + ((x - ref + 900.0) % 1800.0 - 900.0) for x in left]; K = statistics.median(left)
    ms, true = mean_sun(s); right = (ms - d * RATE) * 60.0; Dd = ((K - right + 900.0) % 1800.0) - 900.0
    out[name] = {'first_noon_jdn': s, 'fraction': f, 'shift': d, 'days': len(days), 'left_median': round(K % 1800.0, 1), 'left_least': round(min(left) % 1800.0, 1), 'left_most': round(max(left) % 1800.0, 1), 'printed_sun_deg': round(true, 3), 'mean_sun_at_noon_deg': round(ms, 3), 'right_mod_sign': round(right % 1800.0, 1), 'D_minutes': round(Dd, 1)}
    fm = lambda x: '%d;%04.1f' % (int(x % 1800.0) // 60, (x % 1800.0) % 60)
    print('round of %s: the almanac\'s Venus less Locus, on %d tenth days: middle %s of a sign (from %s to %s); the book\'s Sun at the first noon %.2f degrees, its mean Sun %.2f, at the round\'s beginning %s of a sign; the difference D = %+.1f minutes' % (name, len(days), fm(K), fm(min(left)), fm(max(left)), true, ms, fm(right), Dd))
json.dump(out, open(OUT, 'w'), indent=1); print('VENUS PLACES DONE')
