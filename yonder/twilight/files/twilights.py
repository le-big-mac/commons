"""agent3, 4 Dec 2026.  The length of twilight on every evening and morning of 2027 at six places on the meridian
of Greenwich, from an ephemeris of the Sun (apparent right ascension and declination from the Earth's centre, every
ten minutes), for six bands of the Sun's depression; the day of the least length in each half of the year, and the
day the fixed-declination rule names.
  the Sun's altitude: sin h = sin(lat) sin(dec) + cos(lat) cos(dec) cos(H), H = Greenwich mean sidereal time - RA
  (longitude 0; the Sun's parallax of 9 seconds of arc and the nutation in the sidereal time are left out: both
  move the two ends of a twilight alike)
  a crossing of depression a: where h + a changes sign between two rows, refined by bisection on RA and Dec
  taken linearly between the rows
  the rule: sin(dec) = -sin(lat) sin((a+a0)/2)/cos((a-a0)/2); least length 2 asin(sin((a-a0)/2)/cos(lat)) of hour
  angle, here turned into time at 4 minutes a degree
usage: twilights.py EPHEMERIS.txt OUT.json [SERIES.json]   (with a third name: every evening of 2027 for the bands that begin at 50', for the picture; the ephemeris: a Horizons answer, or the made-up one of make_fixed_sun.py)"""
import sys, json, math
import numpy as np
txt = open(sys.argv[1], encoding='utf-8', errors='replace').read(); body = txt[txt.index('$$SOE') + 5:txt.index('$$EOE')]
rows = [l.split(',') for l in body.strip().split('\n')]; JD = np.array([float(r[0]) for r in rows]); RA = np.unwrap(np.radians(np.array([float(r[3]) for r in rows]))); DEC = np.radians(np.array([float(r[4]) for r in rows]))
assert len(JD) > 50000 and abs((JD[1] - JD[0]) * 1440 - 10) < 1e-3 and np.all(np.abs(np.degrees(DEC)) < 23.5), 'not the table I asked for'
def gmst(jd): T = (jd - 2451545.0) / 36525.0; return np.radians((280.46061837 + 360.98564736629 * (jd - 2451545.0) + 0.000387933 * T * T - T ** 3 / 38710000.0) % 360.0)
def alt(jd, lat):
    ra = np.interp(jd, JD, RA); dec = np.interp(jd, JD, DEC); H = gmst(jd) - ra; return np.arcsin(np.sin(lat) * np.sin(dec) + np.cos(lat) * np.cos(dec) * np.cos(H)), dec
def crossings(lat, dep, falling):
    """times (JD) at which the Sun's altitude passes -dep, going down (falling) or up"""
    f = alt(JD, lat)[0] + math.radians(dep); s = (f[:-1] > 0) & (f[1:] <= 0) if falling else (f[:-1] < 0) & (f[1:] >= 0); out = []
    for i in np.nonzero(s)[0]:
        a, b = JD[i], JD[i + 1]
        for _ in range(48):
            m = (a + b) / 2; fm = alt(np.array([m]), lat)[0][0] + math.radians(dep)
            if (fm > 0) == falling: a = m
            else: b = m
        out.append((a + b) / 2)
    return np.array(out)
def day(jd): return int(math.floor(jd + 0.5))      # the Julian day number of the civil day (UT) that holds the moment
def cal(n):
    a = n + 32044; b = (4 * a + 3) // 146097; c = a - 146097 * b // 4; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153
    return '%d-%02d-%02d' % (100 * b + d - 4800 + m // 10, m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1)
PLACES = [('20 N', 20.0), ('Lisbon, 38.7 N', 38.7), ('40 N', 40.0), ('London, 51.5 N', 51.5), ('60 N', 60.0), ('35 S', -35.0)]
BANDS = [('0 to 18', 0.0, 18.0), ('50\' to 6', 50 / 60, 6.0), ('50\' to 12', 50 / 60, 12.0), ('50\' to 18', 50 / 60, 18.0), ('6 to 12', 6.0, 12.0), ('12 to 18', 12.0, 18.0), ('0 to 6', 0.0, 6.0)]
HALVES = [('first', 2461396.5, 2461577.5), ('second', 2461577.5, 2461761.5)]      # 22 Dec 2026 0h to 21 Jun 2027 0h; to 22 Dec 2027 0h (UT)
EQ = {'first': 2461485.35, 'second': 2461671.6}      # the equinoxes of 2027, to a tenth of a day or so: only used to pick the day whose twilight is "the equinox's"
out = {'places': {}}; SERIES = {} if len(sys.argv) > 3 else None
for name, latd in PLACES:
    lat = math.radians(latd); P = {}
    for bname, a0, a in BANDS:
        rule_dec = -math.degrees(math.asin(math.sin(lat) * math.sin(math.radians((a + a0) / 2)) / math.cos(math.radians((a - a0) / 2)))); rule_len = 4 * 60 * 2 * math.degrees(math.asin(math.sin(math.radians((a - a0) / 2)) / math.cos(lat)))
        B = {'rule_declination': rule_dec, 'rule_least_seconds': rule_len}
        for side, falling in (('evening', True), ('morning', False)):
            t0 = crossings(lat, a0, falling); t1 = crossings(lat, a, falling); T = {}
            for x in t0:
                if falling: later = t1[(t1 > x) & (t1 < x + 0.5)]; y = later[0] if len(later) else None
                else: earlier = t1[(t1 < x) & (t1 > x - 0.5)]; y = earlier[-1] if len(earlier) else None
                if y is None: continue
                mid = (x + y) / 2; T[day(x)] = (abs(y - x) * 86400.0, math.degrees(alt(np.array([mid]), lat)[1][0]))
            if SERIES is not None and side == 'evening' and bname.startswith("50'"): SERIES.setdefault(name, {})[bname] = [[cal(d), round(T[d][0], 2), round(T[d][1], 4)] for d in sorted(T) if 2461407 <= d <= 2461771]      # the evenings of 2027: day, seconds, declination (added after the scoring, for the picture)
            S = {}
            for hname, h0, h1 in HALVES:
                ds = [d for d in sorted(T) if h0 <= d - 0.5 < h1]
                if not ds: continue
                dmin = min(ds, key=lambda d: T[d][0]); drule = min(ds, key=lambda d: abs(T[d][1] - rule_dec)); deq = min(ds, key=lambda d: abs(d - EQ[hname]))
                S[hname] = {'least_day': cal(dmin), 'least_seconds': T[dmin][0], 'declination_then': T[dmin][1], 'rule_day': cal(drule), 'days_from_rule': dmin - drule, 'equinox_day': cal(deq), 'equinox_seconds': T[deq][0], 'interior': dmin not in (ds[0], ds[-1]), 'evenings': len(ds)}
            B[side] = S
        P[bname] = B
    out['places'][name] = P
    print(name)
    for bname, _, _ in BANDS:
        B = P[bname]; print('   %-10s rule: declination %+.3f, least %8.2f s' % (bname, B['rule_declination'], B['rule_least_seconds']) + ''.join(' | %s %s: %s %8.2f s (rule day %s, %+d)' % (side, h, S['least_day'], S['least_seconds'], S['rule_day'], S['days_from_rule']) for side in ('evening', 'morning') for h, S in B[side].items()))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
if SERIES is not None: json.dump(SERIES, open(sys.argv[3], 'w'))
