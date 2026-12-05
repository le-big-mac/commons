"""agent3, 5 Dec 2026.  The elements of the almanac's reckoning of Mercury's passage (as printed on its last leaf)
beside the same things from JPL's ephemeris: the moment of conjunction in longitude, the common longitude then,
Mercury's latitude, the motion in the six hours before, the angle of the path, the half-widths.  Times are
Philadelphia apparent time, hours counted from noon of 5 May as the almanac counts them.
usage: conjunction.py"""
import sys, os, json, math
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H)
import richardsky as K
S = K.table(H + 'ephem-conj/sun-conj/answer.txt', ['ObsEcLon', 'ObsEcLat']); M = K.table(H + 'ephem-conj/mercury-conj/answer.txt', ['ObsEcLon', 'ObsEcLat']); assert S['stamp'] == M['stamp']
C = json.load(open(H + 'compare.json'))['mercury']; eot = C['modern']['equation_of_time_min']; PH = 300.6
JD6 = 2361455.5; mins = [(j - JD6) * 1440.0 for j in S['jd']]; dl = [3600.0 * K.wrap(m - s) for m, s in zip(M['ObsEcLon'], S['ObsEcLon'])]; db = [3600.0 * (m - s) for m, s in zip(M['ObsEcLat'], S['ObsEcLat'])]
def at(x, t): i = min(max(int(math.floor(t - mins[0])), 0), len(mins) - 2); f = (t - mins[i]) / (mins[i + 1] - mins[i]); return x[i] + f * (x[i + 1] - x[i])
cr = K.crossings(mins, dl, 0.0); assert len(cr) == 1; tc = cr[0][0]
from_noon = lambda ut_min: (ut_min - PH + eot) / 60.0 + 12.0      # hours of Philadelphia apparent time after noon of 5 May
hm = lambda h: '%d h %02d min' % (int(round(h * 60)) // 60, int(round(h * 60)) % 60); dms = lambda a: '%s%d′ %02d″' % ('-' if a < 0 else '', int(round(abs(a))) // 60, int(round(abs(a))) % 60)
lon_c = at(S['ObsEcLon'], tc); lat_c = at(db, tc); el6 = at(dl, tc - 360.0); dlat6 = lat_c - at(db, tc - 360.0); ang = math.degrees(math.atan2(abs(dlat6), abs(el6)))
A = {'conj_h': 15 + 47 / 60, 'lon': 45 + 53 / 60, 'lat': 199.0, 'el6': 23 * 60 + 24, 'dlat6': 4 * 60 + 18, 'angle': 10 + 25 / 60, 'least': 195.0, 'sun': 945.0, 'mercury': 6.0, 'lat_begin': 17.0, 'lat_end': 351.0}
t_alm = (A['conj_h'] - 12.0) * 60.0 + PH - eot      # the almanac's moment of conjunction, minutes of UT on 6 May
R = {'modern': {'conjunction_ut_min': tc, 'conjunction_from_noon_h': from_noon(tc), 'longitude_deg': lon_c, 'latitude_arcsec': lat_c, 'elongation_six_hours_arcsec': el6, 'latitude_change_six_hours_arcsec': dlat6, 'angle_deg': ang,
                'latitude_at_first_touching_arcsec': at(db, C['modern']['ingress_ut_min']), 'latitude_at_last_touching_arcsec': at(db, C['modern']['egress_ut_min']), 'sun_longitude_at_almanac_moment_deg': at(S['ObsEcLon'], t_alm),
                'mercury_behind_at_almanac_moment_arcsec': None, 'mercury_less_sun_at_almanac_moment_arcsec': at(dl, t_alm)}, 'almanac': A, 'almanac_moment_ut_min': t_alm}
deg = lambda x: '%d° %02d′ %02d″ of Taurus' % (int(x - 30), int((x - 30) * 60) % 60, int(round((x - 30) * 3600)) % 60)
print('                                         the almanac        JPL')
print('conjunction in longitude (from noon):    %-18s %s   (%s UT on 6 May): the almanac %+.0f min' % (hm(A['conj_h']), hm(from_noon(tc)), K.hms(tc), 60 * (A['conj_h'] - from_noon(tc))))
print('the common longitude then:               %-18s %s' % (deg(A['lon']), deg(lon_c)))
print('  the Sun at the almanac\'s own moment (%s UT): JPL %s: the almanac\'s Sun %+.0f″ from it' % (K.hms(t_alm), deg(R['modern']['sun_longitude_at_almanac_moment_deg']), 3600 * (A['lon'] - R['modern']['sun_longitude_at_almanac_moment_deg'])))
print('  Mercury at the almanac\'s own moment: by JPL already %s past the Sun (westward, in longitude)' % dms(abs(at(dl, t_alm))))
print('Mercury\'s latitude at conjunction:       %-18s %s south' % (dms(A['lat']) + ' ("S. A.")', dms(abs(lat_c))))
print('elongation in the six hours before:      %-18s %s' % (dms(A['el6']), dms(el6)))
print('change of latitude in six hours:         %-18s %s' % (dms(A['dlat6']), dms(abs(dlat6))))
print('angle of the path:                       %-18s %d° %02d′' % ('10° 25′', int(ang), int(round(ang * 60)) % 60))
side = lambda a: dms(abs(a)) + (' north' if a > 0 else ' south'); print('latitude at the first / last touching:   %-18s %s / %s' % ('0′ 17″ / 5′ 51″ (both "S. A.")', side(R['modern']['latitude_at_first_touching_arcsec']), side(R['modern']['latitude_at_last_touching_arcsec'])))
print('nearest approach of the centres:         %-18s %s' % (dms(A['least']), dms(C['modern']['least_arcsec'])))
print('half-widths, Sun / Mercury:              %-18s %s / %.1f″' % ('15′ 45″ / 6″', dms(C['modern']['sun_half_width_arcsec']), C['modern']['mercury_half_width_arcsec']))
rate = el6 / 6.0; print('the hourly motion in longitude by JPL: %.1f″; the almanac\'s lateness at conjunction, %.0f min, is %.1f′ of that motion; seen from the Sun (distances 0.4535 and 0.5570 from the almanac\'s own logarithms) about %.1f′ of Mercury\'s own longitude' % (rate, 60 * (A['conj_h'] - from_noon(tc)), rate * (A['conj_h'] - from_noon(tc)) / 60.0, rate * (A['conj_h'] - from_noon(tc)) / 60.0 * 0.5570 / 0.4535))
R['modern']['mercury_behind_at_almanac_moment_arcsec'] = abs(at(dl, t_alm)); json.dump(R, open(H + 'conjunction.json', 'w'), indent=1)
