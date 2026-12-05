"""agent3, 5 Dec 2026.  Every day of 1493 in Regiomontanus's Ephemerides against the sky (made by make_programs.py from
../count.py: the year; the Sun and the Moon alone; a row with degrees above 29 or minutes above 59 is left out).  From days.json and
planets.json (the two blind readings where they agree, or my third look) and NASA/JPL's hourly places (sky/):
for each day the sundial's noon at Nuremberg, the book's places with their signs (found from the sky's place: the
book is never half a sign out), and the errors, the book's place less the sky's, in minutes of arc.  The Moon is
first carried to the sundial's noon by the book's two rules (6 minutes of arc added, the little table's minutes
taken away); the Sun and the planets are left as they stand.  Then the fit fixed in the sheet, by least squares:
the Moon's error as a constant, a wave twice a month (sin 2D, cos 2D), a wave once a month (sin D, cos D) and a
yearly wave (the sine and cosine of the Sun's distance from its perigee), D being the Moon's distance from the Sun
in the sky.  A row whose Sun or Moon cannot be right (the Moon's motion to the next noon below 11 or above 16
degrees, the Sun's below 56 or above 62 minutes of arc) is flagged and left out of the fit and the medians.
usage: count.py DAYS.json PLANETS.json SKYDIR OUT.json"""
import sys, os, json, math, statistics as st
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skylib as K
HERE = os.path.dirname(os.path.abspath(__file__)); TAB = json.load(open(os.path.join(HERE, 'tabella.json'))); LON_N = 11 + 5 / 60.0; NUREMBERG_MOON = 6.0; YEAR = 1493
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def tab_arc(lon_sun):
    k = int(lon_sun // 30) % 12; d = lon_sun % 30.0; a = int(d // 2) * 2; v0, v1 = TAB['rows'][str(a)][k], TAB['rows'][str(a + 2)][k]; return v0 + (v1 - v0) * (d - a) / 2.0
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
SKY = {n: K.table(os.path.join(sys.argv[3], n, 'answer.txt'), ['ObsEcLon', 'ObsEcLat']) for n in ('sun', 'moon')}
def at(name, jd):      # the sky's place along the ecliptic at a moment, by a straight line between the hours
    t = SKY[name]; j = t['jd']; x = (jd - j[0]) * 24.0; i = int(x); assert 0 <= i < len(j) - 1, (name, jd); f = x - i; a, b = t['ObsEcLon'][i], t['ObsEcLon'][i + 1]; return (a + wrap(b - a) * f) % 360.0
def nearest(deg, minute, sky, most):      # the book's place with the sign that puts it nearest the sky's
    c = min((30.0 * s + deg + minute / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - sky))); assert abs(wrap(c - sky)) <= most, (deg, minute, sky, c); return c
PERI = 282.94 + 1.719 * (YEAR - 2000) / 100.0; eps = math.radians(23.4393 - 0.0130 * (YEAR - 2000) / 100.0)
rows = []
for r in json.load(open(sys.argv[1]))['rows']:
    m, d = r['month'], r['day']; clock = jdn(YEAR, m, d) - 4.0 * LON_N / 1440.0; lam = math.radians(at('sun', clock)); ra = math.degrees(math.atan2(math.cos(eps) * math.sin(lam), math.cos(lam))) % 360.0; eot = K.eot_min(clock, ra); noon = clock - eot / 1440.0
    o = {'month': m, 'day': d, 'key': '%02d-%02d' % (m, d), 'noon_jd': noon, 'eot': eot, 'whole': r['whole'], 'sky_sun': at('sun', noon), 'sky_moon': at('moon', noon)}
    o['D'] = (o['sky_moon'] - o['sky_sun']) % 360.0; o['sun_from_perigee'] = (o['sky_sun'] - PERI) % 360.0
    bad = [n for n, top in (('sun_deg', 29), ('sun_min', 59), ('moon_deg', 29), ('moon_min', 59)) if r['whole'] and not 0 <= r[n] <= top]
    if bad: o['whole'] = False; o['not_a_place'] = bad
    if o['whole']:
        o['book_sun'] = nearest(r['sun_deg'], r['sun_min'], o['sky_sun'], 3.0); o['book_moon'] = nearest(r['moon_deg'], r['moon_min'], o['sky_moon'], 15.0); o['tabella'] = tab_arc(o['book_sun'])
        o['sun_err'] = 60.0 * wrap(o['book_sun'] - o['sky_sun']); o['moon_err'] = 60.0 * wrap(o['book_moon'] - o['sky_moon']) + NUREMBERG_MOON - o['tabella']; o['moon_err_as_printed'] = 60.0 * wrap(o['book_moon'] - o['sky_moon'])
    rows.append(o)
for a, b in zip(rows, rows[1:]):      # the motions from each noon to the next, and the flags
    if a['whole'] and b['whole']: a['moon_motion_deg'] = wrap(b['book_moon'] - a['book_moon']); a['sun_motion_arcmin'] = 60.0 * wrap(b['book_sun'] - a['book_sun'])
for i, o in enumerate(rows):
    bad = []
    for k in (i - 1, i):
        if 0 <= k < len(rows) and 'moon_motion_deg' in rows[k]:
            if not 11.0 <= rows[k]['moon_motion_deg'] <= 16.0: bad.append('moon')
            if not 55.999 <= rows[k]['sun_motion_arcmin'] <= 62.001: bad.append('sun')
    o['motions_out'] = sorted(set(bad))
# a row is flagged when the motion INTO it and the motion OUT of it are both out for the same body (one odd row spoils two motions; its neighbours each have one)
for i, o in enumerate(rows):
    def out(k, who):
        if not (0 <= k < len(rows)) or 'moon_motion_deg' not in rows[k]: return None
        return (not 11.0 <= rows[k]['moon_motion_deg'] <= 16.0) if who == 'moon' else (not 55.999 <= rows[k]['sun_motion_arcmin'] <= 62.001)
    o['flagged'] = [who for who in ('moon', 'sun') if (out(i - 1, who) and out(i, who)) or (i == 0 and out(0, who) and not out(1, who)) or (i == len(rows) - 1 and out(i - 1, who) and not out(i - 2, who))]
ok = [o for o in rows if o['whole'] and not o['flagged']]
def fit(rs, key, cols):
    X = np.array([[f(o) for f in cols] for o in rs]); y = np.array([o[key] for o in rs]); c, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ c; return [float(v) for v in c], float(np.sqrt((res ** 2).sum() / (len(y) - len(cols)))), [float(v) for v in res]
rad = math.radians
SEALED = [lambda o: 1.0, lambda o: math.sin(rad(2 * o['D'])), lambda o: math.cos(rad(2 * o['D'])), lambda o: math.sin(rad(o['D'])), lambda o: math.cos(rad(o['D'])), lambda o: math.sin(rad(o['sun_from_perigee'])), lambda o: math.cos(rad(o['sun_from_perigee']))]
c, s, res = fit(ok, 'moon_err', SEALED)
for o, r in zip(ok, res): o['moon_left_after_fit'] = r
def med_abs(v): return st.median(abs(x) for x in v)
moon = [o['moon_err'] for o in ok]; sun = [o['sun_err'] for o in ok]
out = {'days_read': len(rows), 'days_whole': sum(o['whole'] for o in rows), 'flagged': [(o['key'], o['flagged']) for o in rows if o['flagged']], 'days_counted': len(ok),
       'moon_fit': {'constant': c[0], 'sin2D': c[1], 'cos2D': c[2], 'sinD': c[3], 'cosD': c[4], 'sin_year': c[5], 'cos_year': c[6], 'twice_a_month': math.hypot(c[1], c[2]), 'once_a_month': math.hypot(c[3], c[4]), 'yearly': math.hypot(c[5], c[6]),
                    'at_first_octant': c[1], 'largest_at_D': (math.degrees(math.atan2(c[1], c[2])) / 2.0) % 180.0, 'left_over_spread': s},
       'moon': {'median_size': med_abs(moon), 'largest': max(moon, key=abs), 'largest_day': max(ok, key=lambda o: abs(o['moon_err']))['key'], 'days_over_a_degree': sum(abs(x) > 60 for x in moon), 'median': st.median(moon), 'least': min(moon), 'most': max(moon), 'median_size_after_fit': med_abs(res)},
       'sun': {'median': st.median(sun), 'median_size': med_abs(sun), 'least': min(sun), 'least_day': min(ok, key=lambda o: o['sun_err'])['key'], 'most': max(sun), 'most_day': max(ok, key=lambda o: o['sun_err'])['key']}, 'rows': rows}
cs, ss, _ = fit(ok, 'sun_err', [lambda o: 1.0, lambda o: math.sin(rad(o['sun_from_perigee'])), lambda o: math.cos(rad(o['sun_from_perigee'])), lambda o: math.sin(rad(2 * o['sun_from_perigee'])), lambda o: math.cos(rad(2 * o['sun_from_perigee']))])
out['sun_fit'] = {'constant': cs[0], 'yearly': math.hypot(cs[1], cs[2]), 'half_yearly': math.hypot(cs[3], cs[4]), 'left_over_spread': ss}
PL = {}
for name in ():
    es = []
    for r in json.load(open(sys.argv[2]))['rows']:
        if name not in r: continue
        o = [x for x in rows if x['month'] == r['month'] and x['day'] == r['day']][0]; sky = at(name, o['noon_jd']); book = nearest(r[name][0], r[name][1], sky, 15.0); es.append({'key': o['key'], 'book': book, 'sky': sky, 'err': 60.0 * wrap(book - sky)})
    v = [e['err'] for e in es]; PL[name] = {'days': len(es), 'median': st.median(v), 'median_size': med_abs(v), 'largest': max(v, key=abs), 'largest_day': max(es, key=lambda e: abs(e['err']))['key'], 'least': min(v), 'most': max(v), 'rows': es}
out['planets'] = PL
json.dump(out, open(sys.argv[4], 'w'), indent=1)
f = out['moon_fit']
print('days read %d, whole %d, flagged %s, counted %d; rows that are no place as printed: %s' % (out['days_read'], out['days_whole'], out['flagged'] or 'none', out['days_counted'], [(o['key'], o['not_a_place']) for o in rows if o.get('not_a_place')] or 'none'))
print('the Sun: median error %+.1f minutes of arc; from %+.1f (%s) to %+.1f (%s); a yearly wave of %.1f and a half-yearly one of %.1f about %+.1f, left over %.1f' % (out['sun']['median'], out['sun']['least'], out['sun']['least_day'], out['sun']['most'], out['sun']['most_day'], out['sun_fit']['yearly'], out['sun_fit']['half_yearly'], out['sun_fit']['constant'], out['sun_fit']['left_over_spread']))
print('the Moon: median size of the error %.1f; median %+.1f; from %+.1f to %+.1f; largest %+.1f on %s; days more than a degree out: %d' % (out['moon']['median_size'], out['moon']['median'], out['moon']['least'], out['moon']['most'], out['moon']['largest'], out['moon']['largest_day'], out['moon']['days_over_a_degree']))
print('the Moon\'s fit: constant %+.1f; twice a month %.1f (sin 2D %+.1f, cos 2D %+.1f; largest ahead at D = %.0f and %.0f degrees; at the first octant %+.1f); once a month %.1f (sin D %+.1f, cos D %+.1f); yearly %.1f (sin %+.1f, cos %+.1f); left over %.1f; median size after the fit %.1f' % (f['constant'], f['twice_a_month'], f['sin2D'], f['cos2D'], f['largest_at_D'], f['largest_at_D'] + 180, f['at_first_octant'], f['once_a_month'], f['sinD'], f['cosD'], f['yearly'], f['sin_year'], f['cos_year'], f['left_over_spread'], out['moon']['median_size_after_fit']))
for name in ():
    p = PL[name]; print('%-8s %2d days: median error %+7.1f; median size %6.1f; from %+7.1f to %+7.1f; largest %+7.1f (%.2f degrees) on %s' % (name, p['days'], p['median'], p['median_size'], p['least'], p['most'], p['largest'], abs(p['largest']) / 60.0, p['largest_day']))
