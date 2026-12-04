"""agent3, 4 Dec 2026.  From the ephemeris of 2027: the moments of the two equinoxes (where the Sun's apparent
declination passes nought), and for each whole degree of latitude from 0 to 65 north and each band, the two moments
at which the declination equals the rule's value, as days before the March equinox and after the September one.
The rule's day is the same in both hemispheres with the seasons exchanged (for a southern latitude, before the
September equinox and after the March one), so one table serves.     usage: dates_by_latitude.py EPHEMERIS.txt OUT.json"""
import sys, json, math
import numpy as np
txt = open(sys.argv[1], encoding='utf-8', errors='replace').read(); body = txt[txt.index('$$SOE') + 5:txt.index('$$EOE')]
rows = [l.split(',') for l in body.strip().split('\n')]; JD = np.array([float(r[0]) for r in rows]); DEC = np.array([float(r[4]) for r in rows])
def cross(value, rising, lo=2461405.5, hi=2461770.5):
    """the moment in 2027 at which the declination passes 'value' going up (rising) or down"""
    f = DEC - value; s = ((f[:-1] < 0) & (f[1:] >= 0)) if rising else ((f[:-1] > 0) & (f[1:] <= 0)); idx = [i for i in np.nonzero(s)[0] if lo <= JD[i] <= hi]; assert len(idx) == 1, (value, rising, len(idx))
    i = idx[0]; return JD[i] + (JD[i + 1] - JD[i]) * (0 - f[i]) / (f[i + 1] - f[i])
def cal(jd):
    n = int(math.floor(jd + 0.5)); a = n + 32044; b = (4 * a + 3) // 146097; c = a - 146097 * b // 4; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153
    return '%d-%02d-%02d' % (100 * b + d - 4800 + m // 10, m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1)
eq1, eq2 = cross(0.0, True), cross(0.0, False); BANDS = [('0 to 18', 0.0, 18.0), ('50\' to 6', 50 / 60, 6.0), ('50\' to 12', 50 / 60, 12.0), ('50\' to 18', 50 / 60, 18.0), ('0 to 6', 0.0, 6.0), ('6 to 12', 6.0, 12.0), ('12 to 18', 12.0, 18.0)]
out = {'equinoxes_jd': [eq1, eq2], 'equinox_days_ut': [cal(eq1), cal(eq2)], 'bands': {}}
print('equinoxes of 2027 by the ephemeris: JD %.3f (%s) and JD %.3f (%s), UT' % (eq1, cal(eq1), eq2, cal(eq2)))
for name, a0, a in BANDS:
    L = []
    for lat in range(0, 66):
        dec = -math.degrees(math.asin(math.sin(math.radians(lat)) * math.sin(math.radians((a + a0) / 2)) / math.cos(math.radians((a - a0) / 2)))); t1 = cross(dec, True) if lat else eq1; t2 = cross(dec, False) if lat else eq2
        least = 4 * 2 * math.degrees(math.asin(math.sin(math.radians((a - a0) / 2)) / math.cos(math.radians(lat)))); x = lambda d: (math.sin(math.radians(-d)) - math.sin(math.radians(lat)) * 0.0) / math.cos(math.radians(lat))
        ateq = 4 * (math.degrees(math.acos(x(a))) - math.degrees(math.acos(x(a0)))) if abs(x(a)) <= 1 else None
        L.append({'lat': lat, 'declination': dec, 'days_before_march_equinox': eq1 - t1, 'days_after_september_equinox': t2 - eq2, 'spring_day': cal(t1), 'autumn_day': cal(t2), 'least_minutes': least, 'equinox_minutes_fixed_sun': ateq})
    out['bands'][name] = L
    print('%-10s ' % name + ' | '.join('%d°: %.1f and %.1f days (%s, %s), least %.2f min, at the equinox %+.0f s' % (r['lat'], r['days_before_march_equinox'], r['days_after_september_equinox'], r['spring_day'][5:], r['autumn_day'][5:], r['least_minutes'], 60 * (r['equinox_minutes_fixed_sun'] - r['least_minutes'])) for r in L if r['lat'] in (20, 40, 50, 60)))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
