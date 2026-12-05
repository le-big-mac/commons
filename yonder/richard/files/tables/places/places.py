"""agent3, 5 Dec 2026.  Which tables made the monthly "Planets Places" of "Poor Richard improved" for 1753?  The
places of Saturn, Jupiter, Mars, Venus and Mercury on the almanac's seventy-two days, reckoned from the elements
of two sets of tables, each figure read by me from a picture of its page (the pictures are in
~/richard-tables/looks; the scans are at the Internet Archive):

  STREET   Thomas Street, Astronomia Carolina (1661), item
           bim_early-english-books-1641-1700_astronomia-carolina-a-n_streete-thomas_1661
           pp. 57-59 (leaves 56-58): for each planet the sidereal longitude of the aphelion and of the ascending
           node (from the first star of Aries), the inclination, the transverse semidiameter and the eccentricity
           "Tabula Motus Medii ab Aphelio" of each planet (leaves 137, 144, 151, 158, 165): the mean anomaly at the
           beginning of 1741, the motion in 12 years and in 1 year
           p. 23 (leaf 22): the precession, 27 27' 22" at his epoch of March 1590, and his two lengths of the year
  HALLEY   Edmond Halley, Astronomical Tables (London, 1752), item astronomicaltabl00hall
           "Epochae mediorum motuum" of each planet, the rows for 1753 and 1754 (leaves 220, 209, 197, 188, 177):
           the mean longitude from the equinox, the aphelion, the node
           "Logarithmi distantiarum ... a Sole": the first and the last entry (the aphelion and the perihelion
           distance), which give the orbit's size and shape (leaves 226-227, 215, 204-205, 194, 184-185)
           "Tabula latitudinaria": the greatest inclination (leaves 228, 216, 206, 195, 186)

Both tables count from noon of the last day of December before the year, old style, at London.  The count is the
one fixed in expectations-places.md before any of these elements was read: the place in the orbit by Kepler's
rule on the table's own elements, reduced to the ecliptic; the Earth's place and distance from JPL's Sun (not from
the table's); the geocentric longitude at 17 h UT (noon at Philadelphia) on the almanac's day; a printed degree is
right if it is the nearest whole degree.  Mars on 27 March is left out.  The same at 12 h UT for the sheet's last
line.  (Street's own tables of the equation are not Kepler's rule to the minute: for Mercury they differ by some
minutes of arc, for the others by less.  That is not reckoned here.)
usage: places.py"""
import sys, os, json, math, statistics
H = os.path.dirname(os.path.abspath(__file__)) + '/'; R1 = os.path.expanduser('~/richard/')
def dms(s, d, m, sec=0): return s * 30 + d + m / 60 + sec / 3600
r_ = math.radians; d_ = math.degrees
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def kepler(M, e):
    E = M
    for _ in range(60): E = E - (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    return E
SIGN = dict(Ar=0, Ta=1, Ge=2, Cn=3, Le=4, Vi=5, Li=6, Sc=7, Sg=8, Cp=9, Aq=10, Pi=11)
BOD = ['saturn', 'jupiter', 'mars', 'venus', 'mercury']
# ---------------------------------------------------------------- the elements, as read
STREET = {      # anomaly at the beginning of 1741; motion in 12 years; motion in 1 year (whole circles left out: k); aphelion and node (sidereal); inclination; a; eccentricity in the same parts
 'saturn':  dict(m1741=dms(7, 3, 15, 24),  m12=dms(4, 26, 39, 11), m1=dms(0, 12, 12, 46), k=0, aph=dms(7, 28, 30), node=dms(2, 22, 30), inc=dms(0, 2, 30), a=953800, ecc=54700),
 'jupiter': dict(m1741=dms(8, 22, 11, 0),  m12=dms(0, 4, 11, 42),  m1=dms(1, 0, 19, 44),  k=0, aph=dms(5, 9, 50),  node=dms(2, 8, 0),   inc=dms(0, 1, 20), a=520110, ecc=25050),
 'mars':    dict(m1741=dms(10, 14, 26, 24), m12=dms(4, 16, 50, 38), m1=dms(6, 11, 16, 22), k=0, aph=dms(4, 1, 12),  node=dms(0, 19, 10), inc=dms(0, 1, 52), a=152369, ecc=14100),
 'venus':   dict(m1741=dms(8, 13, 1, 40),  m12=dms(6, 2, 7, 57),   m1=dms(7, 14, 46, 38), k=1, aph=dms(9, 5, 0),   node=dms(1, 15, 16), inc=dms(0, 3, 24), a=72333,  ecc=517),
 'mercury': dict(m1741=dms(9, 3, 2, 0),    m12=dms(9, 26, 42, 0),  m1=dms(1, 23, 42, 7),  k=4, aph=dms(7, 13, 48), node=dms(0, 15, 42), inc=dms(0, 6, 54), a=38710,  ecc=7970)}
HALLEY = {      # mean longitude, aphelion and node at the beginning of 1753 and of 1754 (from the equinox); logarithms of the aphelion and perihelion distances; inclination; whole circles in a year: k
 'saturn':  dict(l53=dms(8, 27, 30, 36), l54=dms(9, 9, 43, 57),  k=0, aph53=dms(8, 29, 44, 0),  aph54=dms(8, 29, 45, 20), node53=dms(3, 21, 21, 0),  node54=dms(3, 21, 21, 18), la=6.003628, lp=5.954062, inc=dms(0, 2, 30, 10)),
 'jupiter': dict(l53=dms(3, 6, 7, 5),    l54=dms(4, 6, 27, 43),  k=0, aph53=dms(6, 10, 37, 24), aph54=dms(6, 10, 38, 36), node53=dms(3, 8, 18, 20),  node54=dms(3, 8, 19, 10),  la=5.736537, lp=5.694622, inc=dms(0, 1, 19, 10)),
 'mars':    dict(l53=dms(8, 2, 7, 31),   l54=dms(2, 13, 24, 41), k=0, aph53=dms(5, 1, 35, 10),  aph54=dms(5, 1, 36, 20),  node53=dms(1, 17, 58, 16), node54=dms(1, 17, 58, 54), la=5.221516, lp=5.140505, inc=dms(0, 1, 51, 0)),
 'venus':   dict(l53=dms(0, 19, 56, 1),  l54=dms(8, 4, 43, 30),  k=1, aph53=dms(10, 7, 21, 22), aph54=dms(10, 7, 22, 19), node53=dms(2, 14, 25, 16), node54=dms(2, 14, 25, 47), la=4.862359, lp=4.856295, inc=dms(0, 3, 23, 20)),
 'mercury': dict(l53=dms(3, 13, 25, 18), l54=dms(5, 7, 8, 20),   k=4, aph53=dms(8, 13, 29, 52), aph54=dms(8, 13, 30, 44), node53=dms(1, 15, 31, 30), node54=dms(1, 15, 32, 20), la=4.669131, lp=4.487704, inc=dms(0, 6, 59, 20))}
NEIGH = {'saturn': (dms(10, 28, 50, 6), dms(3, 7, 40, 42)), 'jupiter': (dms(0, 15, 11, 30), dms(4, 29, 10, 30)), 'mars': (dms(2, 26, 22, 0), dms(6, 2, 30, 48)), 'venus': (dms(2, 9, 28, 25), dms(2, 16, 34, 55)), 'mercury': (dms(8, 18, 32, 0), dms(9, 17, 32, 0))}      # Street's radices for 1721 and 1761, read from the same pages
# checks of my reading by the tables' own run: twelve of Street's years are twelve times one and three leap days; Halley's year fits the planet's period
PERIOD = {'saturn': 10759.3, 'jupiter': 4332.5, 'mars': 686.98, 'venus': 224.70, 'mercury': 87.969}
for b in BOD:
    s = STREET[b]; day = (s['m1'] + 360.0 * s['k']) / 365.0; assert abs(wrap(12 * s['m1'] + 3 * day - s['m12'])) < 2 / 60.0, (b, wrap(12 * s['m1'] + 3 * day - s['m12'])); assert abs(360.0 / day / PERIOD[b] - 1) < 2e-3, b; s['day'] = day; a21, a61 = NEIGH[b]; step1 = (s['m1741'] - a21) % 360.0; step2 = (a61 - s['m1741']) % 360.0; assert abs(step1 - step2) < 1e-9 and abs(wrap(20 * s['m1'] + 5 * day - step1)) < 3 / 60.0, (b, step1, step2)
    h = HALLEY[b]; dayh = ((h['l54'] - h['l53']) % 360.0 + 360.0 * h['k']) / 365.0; assert abs(360.0 / dayh / PERIOD[b] - 1) < 2e-3, (b, 360.0 / dayh); h['day'] = dayh
    ra, rp = 10 ** (h['la'] - 5), 10 ** (h['lp'] - 5); h['a'] = (ra + rp) / 2; h['e'] = (ra - rp) / (ra + rp)
# ---------------------------------------------------------------- the Sun (JPL) and the almanac
def read(path):
    t = open(path, encoding='utf-8', errors='replace').read().split('\n'); i = t.index('$$SOE'); j = t.index('$$EOE'); head = [c.strip() for c in t[i - 2].split(',')]; rows = [[c.strip() for c in l.split(',')] for l in t[i + 1:j]]
    return {r[0]: {'jd': float(r[head.index('Date_________JDUT')]), 'lon': float(r[head.index('ObsEcLon')]), 'lat': float(r[head.index('ObsEcLat')]), 'r': float(r[head.index('delta')])} for r in rows}
SUN = read(H + 'ephem/sun-range/answer.txt'); MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
T = json.load(open(R1 + 'transcription-mine.json')); C1 = json.load(open(R1 + 'compare.json'))
cells = [(m, row['day'], b, row['places'][b]['sign'] * 30 + row['places'][b]['degree']) for m in range(1, 13) for row in T['months'][str(m)]['rows'] for b in BOD if (m, row['day'], b) != (3, 27, 'mars')]; assert len(cells) == 359
JD0 = 2361341.0      # noon of 31 December 1752 old style (11 January 1753 new style), at London
PREC0 = dms(0, 27, 27, 22)      # Street's precession at his epoch of 10 March 1590, 23 h 2 min (old style); 48.0" a year after
def jdn_julian(y, m, d): a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3; return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
assert jdn_julian(1752, 12, 31) == JD0
JD1590 = jdn_julian(1590, 3, 10) + 23.0 / 24 + 2.0 / 1440      # (a day number counts from noon, as Street's days do)
year_s = 365 + (6 * 3600 + 8 * 60 + 30) / 86400.0; year_t = 365 + (5 * 3600 + 49 * 60 + 1) / 86400.0; PREC_DAY = 360.0 * (year_s - year_t) / year_s / year_s
def helio(a, e, M_aph, aph, node, inc):      # heliocentric ecliptic longitude, latitude and distance from elements counted from the aphelion
    E = kepler(r_(M_aph - 180.0), e); v = 2 * math.atan2(math.sqrt(1 + e) * math.sin(E / 2), math.sqrt(1 - e) * math.cos(E / 2)); r = a * (1 - e * math.cos(E))
    u = r_(aph + 180.0 + d_(v) - node); lon = node + d_(math.atan2(math.cos(r_(inc)) * math.sin(u), math.cos(u))); lat = d_(math.asin(math.sin(r_(inc)) * math.sin(u))); return lon % 360.0, lat, r
def street(b, jd):
    s = STREET[b]; M = (s['m1741'] + s['m12'] + s['day'] * (jd - JD0)) % 360.0; lon, lat, r = helio(s['a'] / 1e5, s['ecc'] / s['a'], M, s['aph'], s['node'], s['inc']); return (lon + PREC0 + PREC_DAY * (jd - JD1590)) % 360.0, lat, r
def halley(b, jd):
    h = HALLEY[b]; t = jd - JD0; f = t / 365.0; aph = h['aph53'] + (h['aph54'] - h['aph53']) * f; node = h['node53'] + (h['node54'] - h['node53']) * f; L = (h['l53'] + h['day'] * t) % 360.0
    return helio(h['a'], h['e'], (L - aph) % 360.0, aph, node, h['inc'])
def geo(hel, sun):
    lon, lat, r = hel; x = r * math.cos(r_(lat)) * math.cos(r_(lon)); y = r * math.cos(r_(lat)) * math.sin(r_(lon)); le = sun['lon'] + 180.0; xe = sun['r'] * math.cos(r_(le)); ye = sun['r'] * math.sin(r_(le)); return d_(math.atan2(y - ye, x - xe)) % 360.0
out = {'elements': {'street': STREET, 'halley': HALLEY}, 'tables': {'street': {}, 'halley': {}}, 'cells': []}
# JPL's count again from the first study's file, as a check of the criterion
jc = {b: sum(-0.5 <= c['modern_less_mid'] + 0.5 < 0.5 for c in C1['cells'] if c['body'] == b) for b in BOD}; jc['all'] = sum(jc.values()); out['jpl'] = jc; jpl_lon = {(c['month'], c['day'], c['body']): c['modern'] for c in C1['cells']}
for hour in (17, 12):
    cnt = {'street': {b: 0 for b in BOD}, 'halley': {b: 0 for b in BOD}}
    for m, day, b, printed in cells:
        sun = SUN['1753-%s-%02d %02d:00' % (MON[m - 1], day, hour)]; row = {'month': m, 'day': day, 'body': b, 'printed': printed, 'hour': hour}
        for name, f in (('street', street), ('halley', halley)):
            lam = geo(f(b, sun['jd']), sun); d = wrap(lam - printed); cnt[name][b] += (-0.5 <= d < 0.5); row[name] = round(lam, 4); row[name + '_less_printed'] = round(d, 4)
        if hour == 17: row['jpl'] = jpl_lon[(m, day, b)]; out['cells'].append(row)
    for name in cnt: cnt[name]['all'] = sum(cnt[name][b] for b in BOD); out['tables'][name][str(hour)] = cnt[name]
print('cells right (the printed degree the nearest whole degree), of 72 a planet (Mars 71), 359 in all:')
print('  %-34s %s' % ('', '  '.join('%8s' % b for b in BOD + ['all'])))
print('  %-34s %s' % ('JPL, noon at Philadelphia', '  '.join('%8d' % jc[b] for b in BOD + ['all'])))
for name, lab in (('street', "Street's tables"), ('halley', "Halley's tables")):
    for hour, where in ((17, 'noon at Philadelphia'), (12, 'noon at London')): print('  %-34s %s' % (lab + ', ' + where, '  '.join('%8d' % out['tables'][name][str(hour)][b] for b in BOD + ['all'])))
print('the table less the printed degree, and the table less JPL, at noon in Philadelphia (degrees: mean; root mean square):'); out['summary'] = {}
for name, lab in (('street', "Street's"), ('halley', "Halley's")):
    out['summary'][name] = {}
    for b in BOD:
        C = [c for c in out['cells'] if c['body'] == b]; d = [c[name + '_less_printed'] for c in C]; j = [wrap(c[name] - c['jpl']) for c in C]
        S = {'mean_less_printed': statistics.mean(d), 'rms_less_printed': math.sqrt(statistics.mean(x * x for x in d)), 'mean_less_jpl': statistics.mean(j), 'rms_less_jpl': math.sqrt(statistics.mean(x * x for x in j)), 'largest_less_printed': max(d, key=abs)}; out['summary'][name][b] = S
        print('  %-9s %-8s less printed %+.2f; %.2f (largest %+.2f) | less JPL %+.2f; %.2f' % (lab, b, S['mean_less_printed'], S['rms_less_printed'], S['largest_less_printed'], S['mean_less_jpl'], S['rms_less_jpl']))
json.dump(out, open(H + 'places.json', 'w'), indent=1)
