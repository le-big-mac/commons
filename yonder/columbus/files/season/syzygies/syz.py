"""agent3, 5 Dec 2026.  New and full Moons of Regiomontanus's Ephemerides: for each, the book's Sun and Moon at the
noon of the printed day and at the next noon (a transcription, two rows a Moon), the hour the book prints for it
(a list of hours), and NASA/JPL's apparent places along the ecliptic of the day (a folder of answers as
fetch_lon.py saves them).  The count is the sequel's "like against like", with the book's two rules: to the Moon's
place 6 minutes of arc are added (the table of places, for Nuremberg) and the minutes of the little table of the
Moon, entered with the Sun's place, are taken away, which brings the Moon to the sundial's noon at Nuremberg; the
Sun's place is left as it stands; the printed hours are taken for a sundial's.  An error is the book's place less
the sky's, in minutes of arc; the two noons' errors are carried to the printed hour by a straight line; what the
two errors make is the Sun's error less the Moon's, over the Moon's gain on the Sun; the left-over is that, less
the minutes by which the printed hour is later than the sky's own new or full Moon in longitude.  Above nought:
the daily places make the Moon's meeting with the Sun (or its standing opposite) later than the printed hour.
The sundial's lead over the clock is reckoned here from the Sun's place (the first count took it from the study
of the eclipses; run on the twelve full Moons this program gives that count's figures again: full.out against
../noon-kind.out).
usage: syz.py TRANSCRIPTION.json HOURS.json EPHEMDIR OUT.json"""
import sys, os, json, math, statistics as st
UP = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, UP)
import skylib as K
LON_N = 11 + 5 / 60.0; SIGNS = 'Ari Tau Gem Can Leo Vir Lib Sco Sag Cap Aqu Pis'.split(); NUREMBERG_MOON = 6.0
TAB = json.load(open(os.path.join(UP, 'tabella.json')))
def tab_arc(lon_sun):      # the little table of the Moon, minutes of arc, a straight line between its rows
    k = int(lon_sun // 30) % 12; d = lon_sun % 30.0; a = int(d // 2) * 2; v0, v1 = TAB['rows'][str(a)][k], TAB['rows'][str(a + 2)][k]; return v0 + (v1 - v0) * (d - a) / 2.0
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
def lon(r, who): return 30.0 * SIGNS.index(r[who + '_sign']) + r[who + '_deg'] + r[who + '_min'] / 60.0
def at(tab, col, jd):      # a straight line between the minutes
    j = tab['jd']; i = int((jd - j[0]) * 1440.0); assert 0 <= i < len(j) - 1, (jd, j[0], j[-1]); f = (jd - j[i]) * 1440.0; a, b = tab[col][i], tab[col][i + 1]; return (a + K.wrap(b - a) * f) % 360.0
T = json.load(open(sys.argv[1])); rows = T if isinstance(T, list) else T['rows']; assert len(rows) % 2 == 0
HOURS = {h['key']: h for h in json.load(open(sys.argv[2]))['rows']}; out = []
for k in range(0, len(rows), 2):
    r1, r2 = rows[k], rows[k + 1]; y, m = [int(x) for x in r1['page'].split('-')]; d = r1['day']; key = '%04d-%02d-%02d' % (y, m, d); H = HOURS[key]; assert H['kind'] in ('conjunction', 'opposition')
    S = K.table(os.path.join(sys.argv[3], key, 'sun', 'answer.txt'), ['ObsEcLon', 'ObsEcLat']); M = K.table(os.path.join(sys.argv[3], key, 'moon', 'answer.txt'), ['ObsEcLon', 'ObsEcLat']); assert S['jd'] == M['jd']
    clock_noon = jdn(y, m, d) - 4.0 * LON_N / 1440.0; lam = math.radians(at(S, 'ObsEcLon', clock_noon)); eps = math.radians(23.4393 - 0.0130 * (y - 2000) / 100.0)
    ra = math.degrees(math.atan2(math.cos(eps) * math.sin(lam), math.cos(lam))) % 360.0; eot = K.eot_min(clock_noon, ra)      # the sundial's lead over the clock, minutes
    noon1 = clock_noon - eot / 1440.0; noon2 = noon1 + 1.0      # UT of the sundial's noon at Nuremberg on the printed day and the day after
    e = {}
    for who, tab in (('sun', S), ('moon', M)):
        for n, (r, jd) in enumerate(((r1, noon1), (r2, noon2))): e[who, n] = 60.0 * K.wrap(lon(r, who) - at(tab, 'ObsEcLon', jd)) + ((NUREMBERG_MOON - tab_arc(lon(r, 'sun'))) if who == 'moon' else 0.0)
    printed = 60 * H['hour'] + H['minute']; f = printed / 1440.0; eS = e['sun', 0] + f * (e['sun', 1] - e['sun', 0]); eM = e['moon', 0] + f * (e['moon', 1] - e['moon', 0]); jm = noon1 + f
    gain = 60.0 * (K.wrap(at(M, 'ObsEcLon', jm + 30 / 1440.0) - at(M, 'ObsEcLon', jm - 30 / 1440.0)) - K.wrap(at(S, 'ObsEcLon', jm + 30 / 1440.0) - at(S, 'ObsEcLon', jm - 30 / 1440.0))) / 60.0      # minutes of arc a minute of time
    target = 180.0 if H['kind'] == 'opposition' else 0.0; el = [K.wrap(a - b - target) for a, b in zip(M['ObsEcLon'], S['ObsEcLon'])]; mm = [(j - noon1) * 1440.0 for j in S['jd']]
    cr = [c for c in K.crossings(mm, el, 0.0) if c[1] > 0]; assert len(cr) == 1, (key, cr); sky = cr[0][0]      # the sky's new or full Moon in longitude, minutes after that noon
    moon_day = 60.0 * K.wrap(lon(r2, 'moon') - lon(r1, 'moon')) / 60.0; sun_day = 60.0 * K.wrap(lon(r2, 'sun') - lon(r1, 'sun'))
    line = 1440.0 * K.wrap(lon(r1, 'sun') + target - lon(r1, 'moon')) / (K.wrap(lon(r2, 'moon') - lon(r1, 'moon')) - K.wrap(lon(r2, 'sun') - lon(r1, 'sun')))      # by a straight line through the book's own places, no rule
    o = {'key': key, 'kind': H['kind'], 'year': y, 'month': m, 'day': d, 'printed': printed, 'eot': eot, 'tabella_arc': tab_arc(lon(r1, 'sun')), 'sun_err_noon1': e['sun', 0], 'sun_err_noon2': e['sun', 1], 'moon_err_noon1': e['moon', 0], 'moon_err_noon2': e['moon', 1],
         'sun_err': eS, 'moon_err': eM, 'gain': gain, 'time_from_errors': (eS - eM) / gain, 'sky': sky, 'printed_err': printed - sky, 'left_over': (eS - eM) / gain - (printed - sky), 'moon_motion_deg': moon_day, 'sun_motion_arcmin': sun_day,
         'by_line_no_rule': line, 'by_line_less_printed': line - printed, 'flagged': bool(not (11.0 <= moon_day <= 16.0 and 56.0 <= sun_day <= 62.0))}
    out.append(o)
ok = [o for o in out if not o['flagged']]; L = [o['left_over'] for o in ok]; med = st.median(L); mad = 1.48 * st.median([abs(x - med) for x in L])
res = {'rows': out, 'n': len(out), 'counted': len(ok), 'flagged': [o['key'] for o in out if o['flagged']], 'left_over_median': med, 'left_over_mean': st.mean(L), 'left_over_sd': st.stdev(L), 'left_over_mean_se': st.stdev(L) / math.sqrt(len(L)), 'left_over_spread_mad': mad,
       'above_nought': sum(x > 0 for x in L), 'least': min(L), 'most': max(L), 'moon_err_mean': st.mean(o['moon_err'] for o in ok), 'moon_err_sd': st.stdev(o['moon_err'] for o in ok), 'sun_err_mean': st.mean(o['sun_err'] for o in ok)}
json.dump(res, open(sys.argv[4], 'w'), indent=1)
hm = lambda x: '%d:%02d' % (int(round(x)) // 60, int(round(x)) % 60)
print('Errors in minutes of arc (the book less the sky; the Moon by the book\'s two rules); times in minutes')
print('  day         kind         printed   Sun err (two noons)  Moon err (two noons) | at the hour: Sun   Moon | the two make | the print is out by | left over | by a line, no rule, less the print')
for o in out: print('  %s  %-11s  %6s    %+6.1f %+6.1f       %+6.1f %+6.1f     |         %+6.1f %+6.1f |    %+6.1f    |      %+6.1f         |  %+6.1f   |  %+6.1f %s' % (o['key'], o['kind'], hm(o['printed']), o['sun_err_noon1'], o['sun_err_noon2'], o['moon_err_noon1'], o['moon_err_noon2'], o['sun_err'], o['moon_err'], o['time_from_errors'], o['printed_err'], o['left_over'], o['by_line_less_printed'], '  FLAGGED' if o['flagged'] else ''))
print('rows %d, counted %d; left over: median %+.1f, mean %+.1f (%.1f), spread %.1f (by the median distance: %.1f), from %+.1f to %+.1f, above nought in %d of %d' % (res['n'], res['counted'], med, res['left_over_mean'], res['left_over_mean_se'], res['left_over_sd'], mad, res['least'], res['most'], res['above_nought'], len(L)))
print('the Moon\'s error at the printed hour: mean %+.1f, spread %.1f; the Sun\'s: mean %+.1f' % (res['moon_err_mean'], res['moon_err_sd'], res['sun_err_mean']))
