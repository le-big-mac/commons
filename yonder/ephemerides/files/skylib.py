"""agent3, 5 Dec 2026.  What compare.py and test_method.py share: reading a Horizons answer, the angle between two
directions, the moments of touching in a passage of Mercury over the Sun and in an eclipse of the Moon, the
equation of time, the Moon's node.  Nothing here knows a place on the Earth: all moments are minutes of UT."""
import math, statistics
r_ = math.radians; d_ = math.degrees; AU = 149597870.7; RE = 6378.137
def read(path):
    t = open(path, encoding='utf-8', errors='replace').read(); lines = t.split('\n'); i = lines.index('$$SOE'); j = lines.index('$$EOE')
    head = [c.strip() for c in lines[i - 2].split(',')]; rows = [[c.strip() for c in l.split(',')] for l in lines[i + 1:j]]; assert all(len(r) == len(head) for r in rows), path
    return head, rows
def table(path, cols):
    h, r = read(path); return {'stamp': [x[0] for x in r], 'jd': [float(x[h.index('Date_________JDUT')]) for x in r], **{c: [float(x[h.index(c)]) for x in r] for c in cols}}
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def gmst_deg(jd): Tc = (jd - 2451545.0) / 36525.0; return (280.46061837 + 360.98564736629 * (jd - 2451545.0) + 0.000387933 * Tc * Tc - Tc ** 3 / 38710000.0) % 360.0
def eot_min(jd, ra_sun):      # apparent less mean solar time, minutes (the mean sidereal time for the apparent: a second at most)
    ut_h = ((jd + 0.5) % 1.0) * 24.0; app_h = wrap(gmst_deg(jd) - ra_sun) / 15.0 + 12.0; return wrap((app_h - ut_h) * 15.0) * 4.0
def sep(ra1, de1, ra2, de2):      # the angle between two directions, degrees (haversine form: sound for small angles)
    a = math.sin(r_(de2 - de1) / 2) ** 2 + math.cos(r_(de1)) * math.cos(r_(de2)) * math.sin(r_(ra2 - ra1) / 2) ** 2; return d_(2 * math.asin(math.sqrt(a)))
def crossings(x, y, level):      # the x at which y passes level, by a straight line between neighbours; +1 rising, -1 falling
    out = []
    for i in range(len(x) - 1):
        a, b = y[i] - level, y[i + 1] - level
        if a == 0 or a * b < 0: out.append((x[i] + (x[i + 1] - x[i]) * (a / (a - b)) if a != b else x[i], 1 if b > a else -1))
    return out
def least(x, y):      # the least of y, by a parabola through the lowest point and its neighbours
    i = min(range(1, len(y) - 1), key=lambda k: y[k]); a, b, c = y[i - 1], y[i], y[i + 1]; den = a - 2 * b + c; f = 0.5 * (a - c) / den if den else 0.0; return x[i] + f * (x[i + 1] - x[i]), b - 0.25 * (a - c) * f
def hm(minutes): m = int(round(minutes)); return '%d:%02d' % (m // 60 % 24, m % 60)
def hms(minutes): s = int(round(minutes * 60)); return '%d:%02d:%02d' % (s // 3600 % 24, s % 3600 // 60, s % 60)
COLS = ['R.A.__(a-app)', 'DEC___(a-app)', 'Ang-diam', 'delta']
def transit(sun_path, mercury_path, jd0):
    """Mercury over the Sun, from the Earth's centre; minutes of UT after jd0."""
    S = table(sun_path, COLS); M = table(mercury_path, COLS); assert S['stamp'] == M['stamp']
    mins = [(j - jd0) * 1440.0 for j in S['jd']]; d = [3600.0 * sep(a, b, c, e) for a, b, c, e in zip(S[COLS[0]], S[COLS[1]], M[COLS[0]], M[COLS[1]])]
    ss = statistics.mean(S['Ang-diam']) / 2; sm = statistics.mean(M['Ang-diam']) / 2; ext = crossings(mins, d, ss + sm); inn = crossings(mins, d, ss - sm); cen = crossings(mins, d, ss); assert len(cen) == 2 and cen[0][1] == -1 and cen[1][1] == 1
    assert len(ext) == 2 and len(inn) == 2 and ext[0][1] == -1 and ext[1][1] == 1, (ext, inn)
    tmid, dmin = least(mins, d); k = min(range(len(mins)), key=lambda i: abs(mins[i] - tmid))
    return {'ingress_ut_min': ext[0][0], 'ingress_inner_ut_min': inn[0][0], 'middle_ut_min': tmid, 'egress_inner_ut_min': inn[1][0], 'egress_ut_min': ext[1][0], 'duration_min': ext[1][0] - ext[0][0], 'ingress_centre_ut_min': cen[0][0], 'egress_centre_ut_min': cen[1][0], 'duration_centre_min': cen[1][0] - cen[0][0], 'least_arcsec': dmin,
            'sun_half_width_arcsec': ss, 'mercury_half_width_arcsec': sm, 'equation_of_time_min': eot_min(jd0 + tmid / 1440.0, S[COLS[0]][k]), 'sun_table': S, 'mins': mins}
def lunar(sun_path, moon_path, jd0):
    """An eclipse of the Moon; minutes of UT after jd0.  The dark shadow's half-width by the usual rule: 1.02 x (Moon's parallax + Sun's parallax - Sun's half-width)."""
    Su = table(sun_path, COLS); Mn = table(moon_path, COLS); assert Su['stamp'] == Mn['stamp']; mm = [(j - jd0) * 1440.0 for j in Su['jd']]
    dist = [3600.0 * sep((a + 180.0) % 360.0, -b, c, e) for a, b, c, e in zip(Su[COLS[0]], Su[COLS[1]], Mn[COLS[0]], Mn[COLS[1]])]
    tm, dm = least(mm, dist); k = min(range(len(mm)), key=lambda i: abs(mm[i] - tm))
    pm = 3600.0 * d_(math.asin(RE / (Mn['delta'][k] * AU))); ps = 3600.0 * d_(math.asin(RE / (Su['delta'][k] * AU))); s_s = Su['Ang-diam'][k] / 2; s_m = Mn['Ang-diam'][k] / 2
    umbra = 1.02 * (pm + ps - s_s); penumbra = 1.02 * (pm + ps + s_s); cr = crossings(mm, dist, umbra + s_m)
    R = {'middle_ut_min': tm, 'least_arcsec': dm, 'umbra_arcsec': umbra, 'moon_half_width_arcsec': s_m, 'moon_parallax_arcsec': pm, 'sun_parallax_arcsec': ps, 'sun_half_width_arcsec': s_s, 'magnitude': (umbra + s_m - dm) / (2 * s_m),
         'penumbral_magnitude': (penumbra + s_m - dm) / (2 * s_m), 'equation_of_time_min': eot_min(jd0 + tm / 1440.0, Su[COLS[0]][k])}
    if len(cr) == 2: R.update(begin_ut_min=cr[0][0], end_ut_min=cr[1][0], duration_min=cr[1][0] - cr[0][0])
    return R
def moon_args(j):      # Meeus, Astronomical Algorithms, chapter 47: D, M, M', F and the mean node, degrees
    T = (j - 2451545.0) / 36525.0
    D = 297.8501921 + 445267.1114034 * T - 0.0018819 * T ** 2 + T ** 3 / 545868.0 - T ** 4 / 113065000.0; M = 357.5291092 + 35999.0502909 * T - 0.0001536 * T ** 2 + T ** 3 / 24490000.0
    M1 = 134.9633964 + 477198.8675055 * T + 0.0087414 * T ** 2 + T ** 3 / 69699.0 - T ** 4 / 14712000.0; F = 93.2720950 + 483202.0175233 * T - 0.0036539 * T ** 2 - T ** 3 / 3526000.0 + T ** 4 / 863310000.0
    Om = 125.0445479 - 1934.1362891 * T + 0.0020754 * T ** 2 + T ** 3 / 467441.0 - T ** 4 / 60616000.0; return D, M, M1, F, Om
def mean_node(j): return moon_args(j)[4] % 360.0
def true_node(j):
    D, M, M1, F, Om = moon_args(j); s = lambda x: math.sin(r_(x)); return (Om - 1.4979 * s(2 * (D - F)) - 0.1500 * s(M) - 0.1226 * s(2 * D) + 0.1176 * s(2 * F) - 0.0801 * s(2 * (M1 - F))) % 360.0
