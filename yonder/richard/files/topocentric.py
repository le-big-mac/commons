"""agent3, 5 Dec 2026 (after the first reader's findings 8 and 17; made over after the second reader's findings 1,
2, 6 and 7: every timing in the two texts, the equation of time at each moment, a second modern reckoning beside
mine).  The last touchings of Mercury on 6 May 1753 as seen from places on the Earth's surface, not from its
centre: Philadelphia; Antigua (Shervington's own latitude and longitude); London, Surrey Street (Short's house and
clock; the other London observers were within two miles, which moves a touching by less than a second); Shirburn
Castle.  From JPL's geocentric directions and distances (ephem/sun-transit, ephem/mercury-transit) the observer's
own place is taken off as a vector (the Earth's figure with flattening 1/298.257, height nought; the mean
sidereal time for the apparent).  Refraction does not move a touching: it lifts Mercury and the Sun's edge beside
it alike.  The timings are from the Philosophical Transactions, volume 48, as transcribed in search/pages
(jstor-105144, Short; jstor-105162, Shervington).
usage: topocentric.py"""
import sys, os, re, json, math
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H)
import richardsky as K
S = K.table(H + 'ephem/sun-transit/answer.txt', K.COLS); M = K.table(H + 'ephem/mercury-transit/answer.txt', K.COLS); assert S['stamp'] == M['stamp']
JD6 = 2361455.5; mins = [(j - JD6) * 1440.0 for j in S['jd']]; r_ = math.radians
def vec(ra, de, dist): return (dist * math.cos(r_(de)) * math.cos(r_(ra)), dist * math.cos(r_(de)) * math.sin(r_(ra)), dist * math.sin(r_(de)))
def angle(a, b):
    c = (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]); return math.degrees(math.atan2(math.sqrt(sum(x * x for x in c)), sum(x * y for x, y in zip(a, b)))) * 3600.0
def norm(a): return math.sqrt(sum(x * x for x in a))
def touchings(lat, lon_east, sun_unit=None):
    """the moments (minutes of UT on 6 May) at which Mercury's whole disc is last inside the Sun, and of the last touching; sun_unit: the Sun's half-width at unit distance in seconds of arc, if another than JPL's is wanted"""
    if lat is None: obs = lambda jd: (0.0, 0.0, 0.0)
    else:
        u = math.atan(0.99664719 * math.tan(r_(lat))); rs, rc = 0.99664719 * math.sin(u), math.cos(u)
        def obs(jd): th = r_(K.gmst_deg(jd) + lon_east); return (K.RE / K.AU * rc * math.cos(th), K.RE / K.AU * rc * math.sin(th), K.RE / K.AU * rs)
    f_out, f_in = [], []
    for i, jd in enumerate(S['jd']):
        o = obs(jd); s = tuple(a - b for a, b in zip(vec(S[K.COLS[0]][i], S[K.COLS[1]][i], S['delta'][i]), o)); m = tuple(a - b for a, b in zip(vec(M[K.COLS[0]][i], M[K.COLS[1]][i], M['delta'][i]), o))
        ss = (S['Ang-diam'][i] / 2 * S['delta'][i] if sun_unit is None else sun_unit) / norm(s); sm = M['Ang-diam'][i] / 2 * M['delta'][i] / norm(m); d = angle(s, m); f_out.append(d - (ss + sm)); f_in.append(d - (ss - sm))
    a = [x for x, sgn in K.crossings(mins, f_out, 0.0) if sgn == 1]; b = [x for x, sgn in K.crossings(mins, f_in, 0.0) if sgn == 1]; assert len(a) == 1 and len(b) == 1; return b[0], a[0]
def eot_at(ut_min): i = min(range(len(mins)), key=lambda k: abs(mins[k] - ut_min)); return K.eot_min(JD6 + ut_min / 1440.0, S[K.COLS[0]][i])      # apparent less mean time at that moment, minutes
def app(ut_min, lon_east): return ut_min + 4.0 * lon_east + eot_at(ut_min)
g_in, g_out = touchings(None, 0.0); C = json.load(open(H + 'compare.json'))['mercury']['modern']; assert abs(g_out - C['egress_ut_min']) < 0.02 and abs(g_in - C['egress_inner_ut_min']) < 0.02
out = {'centre': {'inner_ut_min': g_in, 'outer_ut_min': g_out}, 'equation_of_time_min': {'at_the_middle': C['equation_of_time_min'], 'at_the_last_touching': eot_at(g_out)}}
print('From the Earth\'s centre: Mercury\'s whole disc last inside the Sun %s UT, last touching %s UT (compare.py\'s) | the equation of time then %.3f min (at the middle %.3f)' % (K.hms(g_in), K.hms(g_out), eot_at(g_out), C['equation_of_time_min']))
# ---- a second modern reckoning: IMCCE's canon, from the page as saved; and mine with the older half-width of the Sun
t = re.sub(r'<[^>]+>', ' ', open(H + 'search/pages/imcce-MercureP1753.html', encoding='utf-8', errors='replace').read()); t = ' '.join(t.split()); assert t.count('Geocentric phases') >= 1; tg = t[t.rindex('Geocentric phases'):]
def imcce(label): m = re.search(re.escape(label) + r' the 6 th at (\d+)h (\d+)m ([\d.]+)s', tg); assert m, label; return int(m.group(1)) * 60 + int(m.group(2)) + float(m.group(3)) / 60
I = {k: imcce(l) for k, l in (('ingress_ut_min', 'Ingress, exterior contact'), ('ingress_inner_ut_min', 'Ingress, interior contact'), ('middle_ut_min', 'Least angular distance'), ('egress_inner_ut_min', 'Egress, interior contact'), ('egress_ut_min', 'Egress, exterior contact'))}
assert 'the Universal Time UT is taken as 11.94s' in t; out['imcce'] = {k: {'imcce_ut_min': v, 'imcce_less_mine_s': 60 * (v - C[k])} for k, v in I.items()}
print('IMCCE\'s canon (the Earth\'s centre; its TT less UT 11.94 s), IMCCE less mine, seconds: first touching %+.1f | inner %+.1f | middle %+.1f | inner %+.1f | last touching %+.1f' % tuple(60 * (I[k] - C[k]) for k in ('ingress_ut_min', 'ingress_inner_ut_min', 'middle_ut_min', 'egress_inner_ut_min', 'egress_ut_min')))
unit = S['Ang-diam'][0] / 2 * S['delta'][0]; w_in, w_out = touchings(None, 0.0, 959.63); out['wider_sun'] = {'jpl_unit_arcsec': unit, 'older_unit_arcsec': 959.63, 'last_touching_later_s': 60 * (w_out - g_out)}
print('JPL\'s Sun is %.2f″ in half-width at unit distance; with the older 959.63″ my last touching comes %.1f s later' % (unit, 60 * (w_out - g_out)))
# ---- the places
ST_PAULS_S = 23.6      # St Paul's, London, is 0 deg 05.9 min west of Greenwich (from memory: to some seconds)
sher_in = 6 * 60 + 7 + 51 / 60 - (4 + 4 / 60 + 28 / 3600); sher_out = 6 * 60 + 10 + 37 / 60 - (4 + 4 / 60 + 28 / 3600)      # his watch 4 min 4 s 28 thirds fast
PL = [('Philadelphia', 39.95, -75.15, None, None), ('Antigua, his longitude counted from Greenwich', 17.0, -61.75, sher_in, sher_out), ('Antigua, his longitude counted from St Paul\'s', 17.0, -61.75 - ST_PAULS_S / 240.0, sher_in, sher_out),
      ('London, Surrey Street', 51.51, -26 / 240.0, None, None), ('Shirburn Castle', 51 + 39 / 60 + 25 / 3600, -1.0, None, 10 * 60 + 8 + 11 / 60)]
for name, lat, lon, seen_in, seen_out in PL:
    i_, o_ = touchings(lat, lon); R = {'lat': lat, 'lon_east': lon, 'inner_ut_min': i_, 'outer_ut_min': o_, 'outer_later_than_centre_s': 60 * (o_ - g_out), 'inner_apparent_min': app(i_, lon), 'outer_apparent_min': app(o_, lon)}
    line = '%-48s whole disc last inside %s UT, last touching %s UT (%+.0f s against the Earth\'s centre) | local apparent time %s and %s' % (name + ':', K.hms(i_), K.hms(o_), 60 * (o_ - g_out), K.hms(app(i_, lon)), K.hms(app(o_, lon)))
    if seen_out is not None: R['seen_apparent_min'] = seen_out; R['seen_less_reckoned_s'] = 60 * (seen_out - app(o_, lon)); line += ' | last touching seen at %s apparent: %+.0f s' % (K.hms(seen_out), R['seen_less_reckoned_s'])
    if seen_in is not None: R['seen_inner_apparent_min'] = seen_in; R['seen_inner_less_reckoned_s'] = 60 * (seen_in - app(i_, lon)); line += ' | the inner one seen at %s: %+.0f s' % (K.hms(seen_in), R['seen_inner_less_reckoned_s'])
    out[name] = R; print(line)
# ---- London: six observers, five of them by Short's clock (28 s slower than mean time; his house 26 s of time west of Greenwich)
L = out['London, Surrey Street']; red = lambda h, m, s: h * 60 + m + s / 60 + 28 / 60 + 26 / 60
LON = [('Short', (10, 5, 7), (10, 7, 42)), ('Bevis', (10, 5, 0), (10, 7, 38)), ('Sisson', None, (10, 7, 43)), ('Bird', (10, 4, 57), (10, 7, 43)), ('Smeaton', None, (10, 8, 30))]; L['observers'] = {}
print('London, by Short\'s clock, reduced to Greenwich mean time (the clock + 28 s + 26 s), against the reckoning for Surrey Street:')
for who, a, b in LON:
    o = {'outer_gmt_min': red(*b), 'outer_seen_less_reckoned_s': 60 * (red(*b) - L['outer_ut_min'])}
    if a: o.update(inner_gmt_min=red(*a), inner_seen_less_reckoned_s=60 * (red(*a) - L['inner_ut_min']))
    L['observers'][who] = o; print('    %-8s last touching %s: %+.0f s%s' % (who, K.hms(o['outer_gmt_min']), o['outer_seen_less_reckoned_s'], ' | inner %s: %+.0f s' % (K.hms(o['inner_gmt_min']), o['inner_seen_less_reckoned_s']) if a else ''))
canton = 10 * 60 + 8 + 12 / 60; L['canton'] = {'printed_mean_time_min': canton, 'if_greenwich_s': 60 * (canton - L['outer_ut_min']), 'if_short_meridian_s': 60 * (canton + 26 / 60 - L['outer_ut_min'])}
print('    Canton   10:08:12 "mean time", of which meridian the text does not say: %+.0f s if Greenwich\'s, %+.0f s if Short\'s (his own, in Spital Square, lies between)' % (L['canton']['if_greenwich_s'], L['canton']['if_short_meridian_s']))
L.update(short_inner_gmt_min=red(10, 5, 7), short_outer_gmt_min=red(10, 7, 42), inner_seen_less_reckoned_s=L['observers']['Short']['inner_seen_less_reckoned_s'], outer_seen_less_reckoned_s=L['observers']['Short']['outer_seen_less_reckoned_s'])
# ---- the footnote in the Transactions: Antigua's longitude from Shervington's and Short's times, as if the touching were one moment for both
gap = out['Antigua, his longitude counted from Greenwich']['outer_later_than_centre_s'] - L['outer_later_than_centre_s']; out['footnote'] = {'places_apart_s': gap, 'footnote_longitude_west_of_st_pauls_min': 4 * 60 + 5.5, 'with_the_places_min': 4 * 60 + 5.5 + gap / 60, 'his_estimate_min': 61.75 * 4}
print('The Transactions\' footnote puts Antigua 4 h 5 min 30 s west of St Paul\'s from the two times; the touching came %.0f s later at Antigua than at London, so with the places counted it is %s, or %.2f° west: his own estimate was 61.75°' % (gap, K.hms(out['footnote']['with_the_places_min']), out['footnote']['with_the_places_min'] / 4))
json.dump(out, open(H + 'topocentric.json', 'w'), indent=1, ensure_ascii=False)
