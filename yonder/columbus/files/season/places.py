"""agent3, 5 Dec 2026.  Regiomontanus's Ephemerides on the days of twelve eclipses of the Moon: the book's Sun and
Moon at the two noons on either side of each printed middle, against NASA/JPL's apparent places along the ecliptic
of the day (ephem/, fetched by fetch_lon.py).  An error is the book's place less the sky's, in minutes of arc.
The two noons' errors are carried to the printed middle by a straight line; "the time the two errors make" is the
Sun's error less the Moon's, over the Moon's gain on the Sun.  The noon is taken as the sundial's noon at Nuremberg
(apparent: the sealed count), or as the noon of an evenly running clock there with the printed eclipse hours taken
for such a clock's too (mean), or as a clock's noon with the eclipse hours left a sundial's (mixed: what the count
itself points to, tried after seeing).
With `book` the book's own two rules are followed to have the Moon at the sundial's noon at Nuremberg: to the
Moon's place in the almanac 6 minutes of arc are added, as the book's table of places (Tabula regionum) says for
Nuremberg, and the minutes of its little table of the Moon (tabella.json), entered with the Sun's place, are taken
away; the Sun's place is left as it stands, as the book says; the eclipse hours are left a sundial's.
usage: places.py TRANSCRIPTION.json EPHEMDIR COLUMBUS_RECKON.json OUT.json [apparent|mean|mixed|book]"""
import sys, os, json, math, statistics as st
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skylib as K
LON_N = 11 + 5 / 60.0; SIGNS = 'Ari Tau Gem Can Leo Vir Lib Sco Sag Cap Aqu Pis'.split(); MODE = sys.argv[5] if len(sys.argv) > 5 else 'apparent'; assert MODE in ('apparent', 'mean', 'mixed', 'book')
TAB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tabella.json')))
NUREMBERG_MOON = 6.0      # the Tabula regionum of the Ephemerides: Nuremberga, hours 0 0, and for the Moon "a 6": add 6 minutes of arc
def tab_arc(lon_sun):      # the little table of the Moon, minutes of arc, a straight line between its rows
    k = int(lon_sun // 30) % 12; d = lon_sun % 30.0; a = int(d // 2) * 2; v0, v1 = TAB['rows'][str(a)][k], TAB['rows'][str(a + 2)][k]; return v0 + (v1 - v0) * (d - a) / 2.0
def e_book(lon_sun): return tab_arc(lon_sun) / (13.176 * 60.0 / 1440.0)      # the same as minutes of time, by the mean Moon's motion
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
T = json.load(open(sys.argv[1])); RK = {(r['year'], r['month'], r['day']): r for r in json.load(open(sys.argv[3]))['regiomontanus']}
rows = T if isinstance(T, list) else T['rows']; assert len(rows) % 2 == 0
def lon(r, who): return 30.0 * SIGNS.index(r[who + '_sign']) + r[who + '_deg'] + r[who + '_min'] / 60.0
def at(tab, col, jd):      # a straight line between the minutes
    j = tab['jd']; i = int((jd - j[0]) * 1440.0); assert 0 <= i < len(j) - 1, (jd, j[0], j[-1]); f = (jd - j[i]) * 1440.0; a, b = tab[col][i], tab[col][i + 1]; return (a + K.wrap(b - a) * f) % 360.0
out = []
for k in range(0, len(rows), 2):
    r1, r2 = rows[k], rows[k + 1]; y, m = [int(x) for x in r1['page'].split('-')]; d = r1['day']; key = '%04d-%02d-%02d' % (y, m, d); R = RK[(y, m, d)]; assert R['umbral']
    S = K.table(os.path.join(sys.argv[2], key, 'sun', 'answer.txt'), ['ObsEcLon', 'ObsEcLat']); M = K.table(os.path.join(sys.argv[2], key, 'moon', 'answer.txt'), ['ObsEcLon', 'ObsEcLat']); assert S['jd'] == M['jd']
    eot = R['eot'] if MODE in ('apparent', 'book') else 0.0; noon1 = jdn(y, m, d) + (-4.0 * LON_N - eot) / 1440.0; noon2 = noon1 + 1.0      # UT of the noon at Nuremberg
    e = {}
    for who, tab in (('sun', S), ('moon', M)):
        for n, (r, jd) in enumerate(((r1, noon1), (r2, noon2))): e[who, n] = 60.0 * K.wrap(lon(r, who) - at(tab, 'ObsEcLon', jd)) + ((NUREMBERG_MOON - tab_arc(lon(r, 'sun'))) if (MODE == 'book' and who == 'moon') else 0.0)
    f = (R['printed_middle'] - (R['eot'] if MODE == 'mixed' else 0.0)) / 1440.0; eS = e['sun', 0] + f * (e['sun', 1] - e['sun', 0]); eM = e['moon', 0] + f * (e['moon', 1] - e['moon', 0])
    jm = noon1 + f; gain = 60.0 * (K.wrap(at(M, 'ObsEcLon', jm + 30 / 1440.0) - at(M, 'ObsEcLon', jm - 30 / 1440.0)) - K.wrap(at(S, 'ObsEcLon', jm + 30 / 1440.0) - at(S, 'ObsEcLon', jm - 30 / 1440.0))) / 60.0      # minutes of arc a minute of time
    el = [K.wrap(a - b - 180.0) for a, b in zip(M['ObsEcLon'], S['ObsEcLon'])]; mm = [(j - noon1) * 1440.0 for j in S['jd']]; cr = [c for c in K.crossings(mm, el, 0.0) if c[1] > 0]; assert len(cr) == 1, (key, cr); opp = cr[0][0]      # the sky's opposition in longitude, minutes after that noon
    sun_at = at(S, 'ObsEcLon', jm)
    out.append({'key': key, 'tabella_arc': tab_arc(lon(r1, 'sun')), 'tabella_time': e_book(lon(r1, 'sun')), 'year': y, 'month': m, 'day': d, 'printed_middle': R['printed_middle'], 'eot': R['eot'], 'sun_err_noon1': e['sun', 0], 'sun_err_noon2': e['sun', 1], 'moon_err_noon1': e['moon', 0], 'moon_err_noon2': e['moon', 1], 'sun_err': eS, 'moon_err': eM, 'gain': gain,
                'sun_minutes': eS / gain, 'moon_minutes': -eM / gain, 'time_from_errors': (eS - eM) / gain, 'printed_err_middle_sundial': R['err_apparent'], 'printed_err_middle_clock': R['err_mean'], 'printed_err_opposition': R['printed_middle'] - opp,
                'sky_opposition': opp, 'sun_longitude': sun_at, 'sin_from_perigee': math.sin(math.radians(sun_at - (282.94 + 1.719 * ((y - 2000) / 100.0)))),
                'book_opposition_by_line': 1440.0 * K.wrap(lon(r1, 'sun') + 180.0 - lon(r1, 'moon')) / (K.wrap(lon(r2, 'moon') - lon(r1, 'moon')) - K.wrap(lon(r2, 'sun') - lon(r1, 'sun')))})
def corr(a, b): ma, mb = st.mean(a), st.mean(b); return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
W = [o for o in out if o['month'] in (11, 12, 1, 2)]; U = [o for o in out if o['month'] in (5, 6, 7, 8, 9)]
ref = 'printed_err_middle_clock' if MODE == 'mean' else 'printed_err_middle_sundial'
res = {'mode': MODE, 'rows': out, 'n': len(out), 'winter_n': len(W), 'summer_n': len(U), 'sun_err_winter_mean': st.mean(o['sun_err'] for o in W), 'sun_err_summer_mean': st.mean(o['sun_err'] for o in U),
       'within_10': sum(abs(o['time_from_errors'] - o[ref]) <= 10 for o in out), 'residuals': [o['time_from_errors'] - o[ref] for o in out], 'moon_corr_season': corr([o['moon_err'] for o in out], [o['sin_from_perigee'] for o in out]),
       'sun_corr_season': corr([o['sun_err'] for o in out], [o['sin_from_perigee'] for o in out]), 'moon_err_mean': st.mean(o['moon_err'] for o in out), 'moon_err_sd': st.stdev(o['moon_err'] for o in out), 'sun_err_mean': st.mean(o['sun_err'] for o in out), 'sun_err_sd': st.stdev(o['sun_err'] for o in out)}
res['residual_mean'] = st.mean(res['residuals']); res['residual_sd'] = st.stdev(res['residuals'])
json.dump(res, open(sys.argv[4], 'w'), indent=1)
hm = lambda x: '%d:%02d' % (int(round(x)) // 60, int(round(x)) % 60)
print('the noon taken: %s.   Errors in minutes of arc (the book less the sky); times in minutes' % {'apparent': 'the sundial\'s at Nuremberg', 'mean': 'an evenly running clock\'s at Nuremberg, and the eclipse hours such a clock\'s too', 'mixed': 'an evenly running clock\'s at Nuremberg, the eclipse hours a sundial\'s', 'book': 'the sundial\'s at Nuremberg, the Moon carried to it by the book\'s own two rules'}[MODE])
print('  day           Sun err (two noons)   Moon err (two noons)  | at the middle: Sun  Moon | the Sun makes  the Moon makes  together | the printed middle is out by (middle; opposition) | left over')
for o in out: print('  %s    %+6.1f %+6.1f        %+6.1f %+6.1f     |           %+6.1f %+6.1f |    %+6.1f        %+6.1f      %+6.1f |        %+6.1f   %+6.1f                 | %+6.1f' % (o['key'], o['sun_err_noon1'], o['sun_err_noon2'], o['moon_err_noon1'], o['moon_err_noon2'], o['sun_err'], o['moon_err'], o['sun_minutes'], o['moon_minutes'], o['time_from_errors'], o[ref], o['printed_err_opposition'] - (-o['eot'] if MODE == 'mean' else 0) + (o['eot'] if MODE == 'mixed' else 0) * 0, o['time_from_errors'] - o[ref]))
print('the Sun: mean error %+.1f, spread %.1f; at the %d eclipses of November to February %+.1f, at the %d of May to September %+.1f' % (res['sun_err_mean'], res['sun_err_sd'], len(W), res['sun_err_winter_mean'], len(U), res['sun_err_summer_mean']))
print('the Moon: mean error %+.1f, spread %.1f; its correlation with the sine of the Sun\'s distance from its perigee %+.2f (the Sun\'s: %+.2f)' % (res['moon_err_mean'], res['moon_err_sd'], res['moon_corr_season'], res['sun_corr_season']))
print('what the two errors make, less what the printed middle is out by: within 10 minutes in %d of %d; mean %+.1f, spread %.1f' % (res['within_10'], res['n'], res['residual_mean'], res['residual_sd']))
