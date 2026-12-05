"""agent3, 5 Dec 2026.  Nunes's four days at Lisbon's own meridian, for the four years 1540 to 1543 (one turn of
the leap years; he wrote "nostra aetate", in our age, and named no year).  The page gave the moments at which the
Sun of 1542 reaches his two declinations in Greenwich time; he wrote of Lisbon ("in ipso horizonte
Olyssipponensi"), which is 9 deg 08 min west, 36.5 minutes of time.  From the Sun's apparent place at 12 h UT on
every day (JPL Horizons) the moments are found by a curve through three noons and turned to Lisbon's mean time
and to its sundial time (the equation of time from the Sun's right ascension); for each, the civil day (from
midnight) and, for the question whether his day ran from noon, the day counted from noon to noon and named by
the day on which it begins: from the sundial's noon and from the mean noon.  (After its reader, 5 December: the
mean-noon count, the margins of the agreements, the time the Sun takes over the thirteen seconds of arc between
his declination and the rule's, and the place in the zodiac that his declination gives with his obliquity.  Lisbon's
9 deg 08 min is from my memory, for the middle of the city.)     usage: nunes_lisbon.py EPHEMERIS_1540_1543.txt EPHEMERIS_1542.txt OUT.json"""
import sys, json
def rows(path):
    txt = open(path, encoding='utf-8', errors='replace').read(); return [(x[0].strip().split()[0], float(x[1]), float(x[4]), float(x[5])) for x in (l.split(',') for l in txt[txt.index('$$SOE') + 5:txt.index('$$EOE')].strip().split('\n'))]
D = rows(sys.argv[1]); one = rows(sys.argv[2]); assert len(D) == 1461 and D[0][0] == '1540-Jan-01' and D[-1][0] == '1543-Dec-31' and len(one) == 365
assert [d for d in D if d[0].startswith('1542')] == one, 'the rows of 1542 are not those of the earlier answer'; print('the 365 rows of 1542 are, figure for figure, those of the answer fetched on 4 December')
assert sum(1 for d in D if d[0] == '1540-Feb-29') == 1      # Julian calendar: 1540 is a leap year
LISBON_H = (9 + 8 / 60.0) / 15.0      # hours of time west of Greenwich
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def gmst_deg(jd): Tc = (jd - 2451545.0) / 36525.0; return (280.46061837 + 360.98564736629 * (jd - 2451545.0) + 0.000387933 * Tc * Tc - Tc ** 3 / 38710000.0) % 360.0
def eot_h(i): jd, ra = D[i][1], D[i][2]; ut_h = ((jd + 0.5) % 1.0) * 24.0; return wrap((wrap(gmst_deg(jd) - ra) / 15.0 + 12.0 - ut_h) * 15.0) / 15.0      # apparent less mean solar time, hours, at the noon of row i
def reach(target, year, months):      # row i and the hours after its 12 h UT at which the declination passes the target (a parabola through the noons i-1, i, i+1)
    for i in range(1, len(D) - 1):
        a, b, c = D[i - 1][3], D[i][3], D[i + 1][3]; y, m, _ = D[i][0].split('-')
        if y == year and m in months and (b - target) * (c - target) <= 0 and b != c:
            f = (target - b) / (c - b); p2 = (a - 2 * b + c) / 2.0; p1 = (c - a) / 2.0
            for _ in range(30): f = f - (b + p1 * f + p2 * f * f - target) / (p1 + 2 * p2 * f)
            assert 0 <= f <= 1; return i, 24.0 * f
    raise SystemExit('no crossing found')
def name(i, h):      # h: hours after Lisbon's midnight beginning the civil day of row i (may run past 24 or below 0)
    k = i + int(h // 24); hh = h % 24; return D[k][0], hh, (D[k][0] if hh >= 12 else D[k - 1][0])
S, E = -(5 + 2 / 60.0 + 40 / 3600.0), -(10 + 8 / 60.0 + 30 / 3600.0)
WHAT = (('shortest, spring', S, ('Feb', 'Mar'), 'Feb-25'), ('shortest, autumn', S, ('Sep', 'Oct'), 'Sep-26'), ('as the equinox, spring', E, ('Feb',), 'Feb-12'), ('as the equinox, autumn', E, ('Oct',), 'Oct-10'))
out = {'lisbon_west_minutes': 60 * LISBON_H, 'years': {}, 'right': {}}
for label, target, months, his in WHAT:
    out['right'][his] = {'civil_mean': 0, 'civil_sundial': 0, 'from_noon': 0, 'from_mean_noon': 0, 'years_civil': [], 'years_from_noon': [], 'margins_civil_min': []}
    for year in ('1540', '1541', '1542', '1543'):
        i, h = reach(target, year, months); ut = 12.0 + h; mean = ut - LISBON_H; sun = mean + eot_h(i if h < 12 else i + 1)
        cm, hm, am = name(i, mean); cs, hs, as_ = name(i, sun); hd = year + '-' + his
        r = {'what': label, 'his_day': hd, 'greenwich': [D[i + int(ut // 24)][0], ut % 24], 'lisbon_mean': [cm, hm], 'lisbon_sundial': [cs, hs], 'day_from_noon': as_, 'civil_his': cm == hd, 'sundial_his': cs == hd, 'from_noon_his': as_ == hd, 'from_mean_noon_his': am == hd, 'margin_min': 60 * min(hm, 24 - hm),
             'short_arcmin_at_end_of_his_day': None}
        out['years'].setdefault(year, []).append(r); o = out['right'][his]; o['civil_mean'] += cm == hd; o['civil_sundial'] += cs == hd; o['from_noon'] += as_ == hd; o['from_mean_noon'] += am == hd; o['years_civil'] += [year] if cm == hd else []; o['years_from_noon'] += [year] if as_ == hd else []; o['margins_civil_min'] += [60 * min(hm, 24 - hm)] if cm == hd else []
        print('%s  %-23s his %s | Greenwich %s %5.2f h | Lisbon mean time %s %5.2f h, sundial %s %5.2f h | civil day: %-7s | day from the sundial\'s noon (%s): %s' % (year, label, his, r['greenwich'][0][5:], r['greenwich'][1], cm[5:], hm, cs[5:], hs, 'his' if cm == hd else 'not his', as_[5:], 'his' if as_ == hd else 'not his'))
# how far the Sun still was from his declination when his 25 February ended at Lisbon (midnight, mean time), each year: degrees a day there, from the two noons
for year in ('1540', '1541', '1542', '1543'):
    i, h = reach(S, year, ('Feb', 'Mar')); mean = 12.0 + h - LISBON_H; cm, hm, _ = name(i, mean); assert cm == year + '-Feb-26'; rate = (D[i + 1][3] - D[i][3]) / 24.0; short = rate * hm * 60.0
    out['years'][year][0]['short_arcmin_at_end_of_his_day'] = short; out['years'][year][0]['hours_after_his_day'] = hm; print('%s: his 25 February ended %.1f h before the Sun reached 5 deg 2 min 40 s south; the Sun was then %.1f minutes of arc short of it' % (year, hm, short))
for his, o in out['right'].items(): print('%s: his day by the civil day at Lisbon in %d of the 4 years (%s), by the sundial\'s civil day in %d, by a day from the sundial\'s noon in %d (%s), by a day from the mean noon in %d' % (his, o['civil_mean'], ', '.join(o['years_civil']) or 'none', o['civil_sundial'], o['from_noon'], ', '.join(o['years_from_noon']) or 'none', o['from_mean_noon']))
for year in out['years']: print('%s: %d of his four days by the civil day, %d by a day from the sundial\'s noon' % (year, sum(r['civil_his'] for r in out['years'][year]), sum(r['from_noon_his'] for r in out['years'][year])))
import math
out['agreements'] = {'civil': sum(o['civil_mean'] for o in out['right'].values()), 'from_sundial_noon': sum(o['from_noon'] for o in out['right'].values()), 'from_mean_noon': sum(o['from_mean_noon'] for o in out['right'].values())}
close = sorted(m for o in out['right'].values() for m in o['margins_civil_min'] if m < 45); out['civil_agreements_within_45_min_of_midnight'] = close
print('agreements of sixteen: %d by the civil day, %d by a day from the sundial\'s noon, %d by a day from the mean noon; of the civil ones, %d hold by less than three quarters of an hour (%s minutes from a midnight)' % (out['agreements']['civil'], out['agreements']['from_sundial_noon'], out['agreements']['from_mean_noon'], len(close), ', '.join('%.0f' % m for m in close)))
i, h = reach(S, '1542', ('Feb', 'Mar')); rate = abs(D[i + 1][3] - D[i][3]) * 3600 / 24.0; out['arcsec_an_hour_at_shortest'] = rate; out['minutes_for_13_arcsec'] = 60 * 13.0 / rate
lon = math.degrees(math.asin(math.sin(math.radians(-S)) / math.sin(math.radians(23.5)))); pis = 30.0 - lon; out['from_equinox_deg_with_obliquity_23_30'] = lon; out['pisces'] = [int(pis), round((pis - int(pis)) * 60)]
print('there the Sun changes its declination by %.0f seconds of arc an hour: 13 seconds take %.0f minutes; 5 deg 2 min 40 s with an obliquity of 23 deg 30 min is %.2f deg from the equinox: %d deg %d min of Pisces in spring, %d deg %d min of Libra in autumn' % (rate, out['minutes_for_13_arcsec'], lon, out['pisces'][0], out['pisces'][1], int(lon), round((lon - int(lon)) * 60)))
json.dump(out, open(sys.argv[3], 'w'), indent=1)
