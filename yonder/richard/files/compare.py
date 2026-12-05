"""agent3, 5 Dec 2026.  "Poor Richard improved" for 1753 against JPL's ephemeris (Horizons, DE441; answers in
ephem/NAME/answer.txt, fetched by fetch_1753.py).  The conventions are those fixed in expectations-richard.md
before any modern position was fetched:
  places:  the modern apparent ecliptic longitude of date at 17h UT on the table's day; a printed "sign and d
           degrees" is the stretch [d, d+1) of that sign; the error is how far the modern longitude lies outside
           it.  Mars on 27 March is left out of the counts (flagged in the transcription).
  phases:  the moments at which the Moon is 0, 90, 180, 270 degrees of longitude ahead of the Sun, in Philadelphia
           mean time (Greenwich less 5 h 00.6 min); "12 aft." is midnight at the day's end.
  Mercury: first and last touching (centres apart by the sum of the half-widths) and the least distance, from the
           Earth's centre, in Philadelphia apparent time.
  eclipse: the Moon's limb touching the dark shadow, half-width 1.02 x (Moon's parallax + Sun's parallax - Sun's
           half-width), in Philadelphia apparent time; the share of the Moon's width covered at the middle.
Beyond the sealed lines it also reckons: the places with the printed degree read as the nearest whole degree; the
inner touchings of Mercury; the April eclipse of the Moon; the two eclipses of the Sun against the new moons; the
node; the Moon's latitude; the equation of time; sunrise at Philadelphia on 6 May.
usage: compare.py TRANSCRIPTION.json OUT.json"""
import sys, os, json, math, statistics
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H)
import richardsky as K
from richardsky import wrap, crossings, hm, r_, d_
T = json.load(open(sys.argv[1])); BOD = T['bodies']; MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
PHILA_MIN = 300.6; PHILA_LAT = 39.95      # 75 deg 09 min west; 39 deg 57 min north
def table(name, cols): return K.table(H + 'ephem/' + name + '/answer.txt', cols)
out = {'transcription': sys.argv[1].rsplit('/', 1)[-1]}

# ---- places
sunh = table('sun-hourly', ['ObsEcLon', 'ObsEcLat']); moonh = table('moon-hourly', ['ObsEcLon', 'ObsEcLat']); at = {s: i for i, s in enumerate(sunh['stamp'])}; assert moonh['stamp'] == sunh['stamp']
daily = {b: table(b + '-daily', ['ObsEcLon']) for b in BOD if b != 'sun'}; dat = {b: {s: i for i, s in enumerate(daily[b]['stamp'])} for b in daily}
def modern(b, mon, day):
    s = '1753-%s-%02d 17:00' % (MON[mon - 1], day); return sunh['ObsEcLon'][at[s]] if b == 'sun' else daily[b]['ObsEcLon'][dat[b][s]]
cells = []; left_out = []
for m in range(1, 13):
    for row in T['months'][str(m)]['rows']:
        for b in BOD:
            p = row['places'][b]; L = p['sign'] * 30 + p['degree']; lam = modern(b, m, row['day']); d = wrap(lam - L); err = 0.0 if 0 <= d < 1 else (-d if d < 0 else d - 1.0)
            c = {'month': m, 'day': row['day'], 'body': b, 'printed': L, 'modern': round(lam, 4), 'error': round(err, 4), 'modern_less_mid': round(d - 0.5, 4), 'error_nearest': round(max(0.0, abs(d) - 0.5), 4)}
            (left_out if (m, row['day'], b) == (3, 27, 'mars') else cells).append(c)
assert len(cells) == 431 and len(left_out) == 1
out['places'] = {b: [c['error'] for c in cells if c['body'] == b] for b in BOD}; out['cells'] = cells; out['left_out'] = left_out
print('PLACES (error = how far the modern longitude at 17h UT lies outside the printed degree)')
out['places_summary'] = {}
for b in BOD:
    C = [c for c in cells if c['body'] == b]; e = [c['error'] for c in C]; s = [c['modern_less_mid'] for c in C]; en = [c['error_nearest'] for c in C]
    S = {'cells': len(C), 'right': sum(x == 0 for x in e), 'median': statistics.median(e), 'largest': max(e), 'within_1': sum(x <= 1 for x in e), 'mean_modern_less_mid': statistics.mean(s), 'median_modern_less_mid': statistics.median(s),
         'right_nearest': sum(x == 0 for x in en), 'median_nearest': statistics.median(en), 'rms_modern_less_mid': math.sqrt(statistics.mean(x * x for x in s))}
    out['places_summary'][b] = S; w = max(C, key=lambda c: c['error'])
    print('  %-8s cells %2d | right %2d | median %.2f | largest %.2f (%d %s) | within one degree %2d | modern less the middle of the printed degree: mean %+.2f, median %+.2f, r.m.s. %.2f | read as nearest degree: right %2d' % (b, S['cells'], S['right'], S['median'], S['largest'], w['day'], MON[w['month'] - 1], S['within_1'], S['mean_modern_less_mid'], S['median_modern_less_mid'], S['rms_modern_less_mid'], S['right_nearest']))
c = left_out[0]; print('  left out: Mars on 27 March, printed %d (19 Aquarius), modern %.2f: error %.2f; read as 10 Aquarius the error would be %.2f' % (c['printed'], c['modern'], c['error'], (lambda d: 0.0 if 0 <= d < 1 else (-d if d < 0 else d - 1))(wrap(c['modern'] - 310))))

# ---- phases
el = [(mo - su) % 360.0 for mo, su in zip(moonh['ObsEcLon'], sunh['ObsEcLon'])]; un = [el[0]]
for v in el[1:]: un.append(un[-1] + wrap(v - un[-1]))
jd = sunh['jd']; moments = {k: [] for k in ('new', 'first', 'full', 'last')}
n0 = int(math.floor(un[0] / 90.0)); n1 = int(math.ceil(un[-1] / 90.0))
for n in range(n0, n1 + 1):
    for x, _ in crossings(jd, un, 90.0 * n): moments[('new', 'first', 'full', 'last')[n % 4]].append(x)
JD0 = 2361330.5      # 1753 Jan 1, 0h UT
def doy(mon, day): return sum((31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)[:mon - 1]) + day - 1
phases = []
eot_hourly = None
for m in range(1, 13):
    for p in T['months'][str(m)]['phases']:
        printed_local_h = doy(m, p['day']) * 24.0 + p['hour']; best = min(moments[p['phase']], key=lambda x: abs((x - JD0) * 24.0 - PHILA_MIN / 60.0 - printed_local_h)); modern_local_h = (best - JD0) * 24.0 - PHILA_MIN / 60.0
        phases.append({'month': m, 'phase': p['phase'], 'day': p['day'], 'printed': p['printed'], 'hour': p['hour'], 'modern_local_day_hour': [int(modern_local_h // 24) - doy(m, 1) + 1, round(modern_local_h % 24, 2)], 'error_h': round(printed_local_h - modern_local_h, 3)})
assert len(phases) == 49; out['phases'] = phases; e = [p['error_h'] for p in phases]
print('PHASES (printed hour less the modern moment, Philadelphia mean time): within half an hour %d | within one hour %d | within two hours %d | of 49; mean %+.2f h, median %+.2f h, largest %+.2f h' % (sum(abs(x) <= 0.5 for x in e), sum(abs(x) <= 1 for x in e), sum(abs(x) <= 2 for x in e), statistics.mean(e), statistics.median(e), max(e, key=abs)))
for p in sorted(phases, key=lambda p: -abs(p['error_h']))[:8]: print('    %s %-5s printed %2d, %-8s modern day %2d, %5.2f h: %+.2f h' % (MON[p['month'] - 1], p['phase'], p['day'], p['printed'] + ';', p['modern_local_day_hour'][0], p['modern_local_day_hour'][1], p['error_h']))
out['phases_summary'] = {'within_half': sum(abs(x) <= 0.5 for x in e), 'within_1': sum(abs(x) <= 1 for x in e), 'within_2': sum(abs(x) <= 2 for x in e), 'mean': statistics.mean(e), 'median': statistics.median(e)}

# ---- Mercury over the Sun
JD6 = 2361455.5      # 1753 May 6, 0h UT
TR = K.transit(H + 'ephem/sun-transit/answer.txt', H + 'ephem/mercury-transit/answer.txt', JD6); S = TR.pop('sun_table'); mins = TR.pop('mins'); assert S['stamp'][120] == '1753-May-06 00:00' and abs(S['jd'][120] - JD6) < 1e-6
eot = TR['equation_of_time_min']; ss = TR['sun_half_width_arcsec']; sm = TR['mercury_half_width_arcsec']; dmin = TR['least_arcsec']; tmid = TR['middle_ut_min']
loc = lambda ut_min: ut_min - PHILA_MIN + eot      # Philadelphia apparent time, minutes after midnight of 6 May (negative: the evening of the 5th)
out['mercury'] = {'almanac': {'ingress_min': -16, 'middle_min': 217, 'conjunction_min': 226, 'egress_min': 451, 'duration_min': 467, 'least_arcsec': 195, 'sun_half_width_arcsec': 945, 'mercury_half_width_arcsec': 6, 'sunrise_min': 301},
                  'modern': dict(TR, ingress_min=loc(TR['ingress_ut_min']), middle_min=loc(TR['middle_ut_min']), egress_min=loc(TR['egress_ut_min']), ingress_centre_min=loc(TR['ingress_centre_ut_min']), egress_centre_min=loc(TR['egress_centre_ut_min']))}
Mo = out['mercury']['modern']; A = out['mercury']['almanac']
print('MERCURY OVER THE SUN, 6 May 1753, from the Earth\'s centre (UT; then Philadelphia apparent time = UT - 5 h 00.6 min %+.1f min)' % eot)
for label, k, ak in (('first touching', 'ingress_ut_min', 'ingress_min'), ('middle (least distance)', 'middle_ut_min', 'middle_min'), ('last touching', 'egress_ut_min', 'egress_min')):
    print('    %-24s %s UT | Philadelphia %s | the almanac %s: %+.0f min' % (label, hm(Mo[k]), hm(loc(Mo[k])), hm(A[ak]), A[ak] - loc(Mo[k])))
print('    inner touchings %s and %s UT | duration %s (almanac 7:47: %+.0f min) | least distance %.1f″ (almanac 195″: %+.0f″) | half-widths: Sun %.1f″ (almanac 945″), Mercury %.2f″ (almanac 6″)' % (hm(Mo['ingress_inner_ut_min']), hm(Mo['egress_inner_ut_min']), hm(Mo['duration_min']), A['duration_min'] - Mo['duration_min'], dmin, 195 - dmin, ss, sm))
print('    Mercury\'s centre on the Sun\'s edge (what the almanac\'s "enters" and "emerges" are, by its own arithmetic): %s and %s UT | Philadelphia %s and %s | the almanac %s and %s: %+.1f and %+.1f min | between them %s (almanac 7:47: %+.0f min)' % (K.hms(Mo['ingress_centre_ut_min']), K.hms(Mo['egress_centre_ut_min']), K.hms(loc(Mo['ingress_centre_ut_min'])), K.hms(loc(Mo['egress_centre_ut_min'])), hm(A['ingress_min']), hm(A['egress_min']), A['ingress_min'] - loc(Mo['ingress_centre_ut_min']), A['egress_min'] - loc(Mo['egress_centre_ut_min']), hm(Mo['duration_centre_min']), A['duration_min'] - Mo['duration_centre_min']))
# sunrise at Philadelphia on 6 May, apparent time: the Sun's centre on the true horizon, and its upper edge with 34 minutes of refraction
i6 = min(range(len(mins)), key=lambda i: abs(mins[i] - (5 * 60 + PHILA_MIN))); dec = S['DEC___(a-app)'][i6]
def rise(h0): return 720.0 - 4.0 * d_(math.acos((math.sin(r_(h0)) - math.sin(r_(PHILA_LAT)) * math.sin(r_(dec))) / (math.cos(r_(PHILA_LAT)) * math.cos(r_(dec)))))
out['mercury']['sunrise'] = {'centre_no_refraction_min': rise(0.0), 'upper_edge_refracted_min': rise(-(34.0 / 60 + ss / 3600)), 'declination': dec}
print('    sunrise at Philadelphia (latitude %.2f), apparent time: centre on the true horizon %s; upper edge with refraction %s; the almanac 5:01' % (PHILA_LAT, hm(rise(0.0)), hm(rise(-(34.0 / 60 + ss / 3600)))))

# ---- the eclipses of the Moon
def lunar(tag, jd0, label):
    R = K.lunar(H + 'ephem/sun-eclipse-%s/answer.txt' % tag, H + 'ephem/moon-eclipse-%s/answer.txt' % tag, jd0); eo = R['equation_of_time_min']; L = lambda u: u - PHILA_MIN + eo; tm = R['middle_ut_min']; dm = R['least_arcsec']; umbra = R['umbra_arcsec']; s_m = R['moon_half_width_arcsec']; R['middle_min'] = L(tm)
    cr = [(R['begin_ut_min'], -1), (R['end_ut_min'], 1)] if 'begin_ut_min' in R else []
    if cr: R.update(begin_min=L(cr[0][0]), end_min=L(cr[1][0]))
    print('ECLIPSE OF THE MOON, %s: middle %s UT (Philadelphia apparent %s) | least distance from the shadow\'s centre %.0f″ | shadow %.0f″, Moon %.0f″ | share of the Moon\'s width in the dark shadow %.3f' % (label, hm(tm), hm(L(tm)), dm, umbra, s_m, R['magnitude']) + (' | touchings %s and %s UT (Philadelphia apparent %s and %s), %.0f min apart' % (hm(cr[0][0]), hm(cr[1][0]), hm(L(cr[0][0])), hm(L(cr[1][0])), cr[1][0] - cr[0][0]) if len(cr) == 2 else ' | no touching of the dark shadow'))
    return R
O = lunar('oct', 2361614.5, '12 October'); A_B, A_E = 2 * 60 + 26, 4 * 60 + 56
O.update(almanac_begin_min=A_B, almanac_end_min=A_E, begin_error_min=A_B - O['begin_min'], end_error_min=A_E - O['end_min']); out['eclipse_oct'] = O
print('    the almanac: begins 2:26, ends 4:56 (2 h 30 min), "almost six Digits": beginning %+.0f min, end %+.0f min, duration %+.0f min against the modern; six digits are a share of 0.5' % (O['begin_error_min'], O['end_error_min'], 150 - O['duration_min']))
Ap = lunar('apr', 2361436.5, '17 April'); out['eclipse_apr'] = Ap
print('    the almanac: "about Two a Clock in the Afternoon" of 17 April (14:00): %+.0f min against the modern middle' % (14 * 60 - Ap['middle_min']))

# ---- the eclipses of the Sun, against the new moons (the moment of conjunction in longitude)
out['solar'] = []
for label, mon, day, hour in (('3 May, "about Two a Clock in the Morning"', 5, 3, 2), ('26 October, "about Five a Clock in the Morning"', 10, 26, 5)):
    ph = doy(mon, day) * 24.0 + hour; best = min(moments['new'], key=lambda x: abs((x - JD0) * 24.0 - PHILA_MIN / 60.0 - ph)); ml = (best - JD0) * 24.0 - PHILA_MIN / 60.0; i = min(range(len(jd)), key=lambda k: abs(jd[k] - best))
    out['solar'].append({'label': label, 'new_moon_local_h': ml - doy(mon, day) * 24.0, 'error_h': ph - ml, 'moon_latitude_deg': moonh['ObsEcLat'][i]})
    print('ECLIPSE OF THE SUN, %s: the new moon falls at %.2f h of that day, Philadelphia mean time (%+.2f h); the Moon\'s latitude then %+.2f°' % (label, ml - doy(mon, day) * 24.0, ph - ml, moonh['ObsEcLat'][i]))

# ---- the node (mean ascending node, Meeus's formula) and the Moon's latitude at 17h UT
nodes = []
for m in range(1, 13):
    for nd in T['months'][str(m)]['node']:
        j = JD0 + doy(m, nd['day']) + 17.0 / 24; L = nd['sign'] * 30 + nd['degree']; dd = wrap(K.mean_node(j) - L); dt = wrap(K.true_node(j) - L); nodes.append({'month': m, 'day': nd['day'], 'printed': L, 'modern_mean': round(K.mean_node(j), 3), 'modern_less_printed': round(dd, 3), 'modern_true': round(K.true_node(j), 3), 'true_less_printed': round(dt, 3)})
out['node'] = nodes; x = [n['modern_less_printed'] for n in nodes]; print('NODE (36 printed places against the mean node at 17h UT): modern less printed: mean %+.2f°, least %+.2f°, greatest %+.2f°; inside the printed degree %d of %d' % (statistics.mean(x), min(x), max(x), sum(0 <= v < 1 for v in x), len(x)))
x = [n['true_less_printed'] for n in nodes]; print('     against the true node (the mean node with its five largest wobbles, Meeus): mean %+.2f°, least %+.2f°, greatest %+.2f°; inside the printed degree %d of %d; within half a degree of its middle or edge (read as the nearest degree) %d' % (statistics.mean(x), min(x), max(x), sum(0 <= v < 1 for v in x), len(x), sum(abs(v) <= 0.5 for v in x)))
lat = []; sgn = None
for m in range(1, 13):
    for row in T['months'][str(m)]['rows']:
        s = row['moon_latitude'].split(); 
        if len(s) == 2: sgn = {'N': 1, 'S': -1}[s[0]]
        v = int(s[-1]); b = moonh['ObsEcLat'][at['1753-%s-%02d 17:00' % (MON[m - 1], row['day'])]]; lat.append({'month': m, 'day': row['day'], 'printed': row['moon_latitude'], 'printed_signed': sgn * v, 'modern': round(b, 3), 'modern_abs_less_printed': round(abs(b) - v, 3), 'same_side': (b > 0) == (sgn > 0) or v == 0})
out['moon_latitude'] = lat; x = [l['modern_abs_less_printed'] for l in lat]
print('MOON\'S LATITUDE (72 cells; whole degrees, the side N or S printed only where it changes): modern size less printed: mean %+.2f°, within one degree %d of 72; the side as carried down the column agrees in %d of 72' % (statistics.mean(x), sum(abs(v) <= 1 for v in x), sum(l['same_side'] for l in lat)))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
