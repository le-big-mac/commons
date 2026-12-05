"""agent3, 5 Dec 2026.  Thomas Street's "Astronomia Carolina" (London, 1661), read from the scan at the Internet
Archive (item bim_early-english-books-1641-1700_astronomia-carolina-a-n_streete-thomas_1661; pictures of the leaves
in looks/), against the figures that "Poor Richard improved" for 1753 prints for its conjunction of Mercury.
Street's figures, each as I read it from his page:
  p. 23 (leaf 22)  the Earth: "Her Eccentricity 1732 such parts as her mean distance from the Sun is 100000";
                   1590 March the 10th day 23h. 2' at London (old style, the day from noon): "The Mean Anomaly
                   8. 22. 47. 30"; "20 Julian years 19 revolutions 11 signes 29 degrees 53 minutes 1 second"
  p. 39 (leaf 38)  the periods: the Earth 365 d 6 h 8' 30"; Mercury 87 d 23 h 15' 53"; mean distances 100000, 38710
  p. 50 (leaf 49)  Mercury: "the mean distance of Mercury from the Sun 38710 parts, We state his Eccentricity 7970"
  p. 51 (leaf 50)  1631 October the 27th day 22h. 14' at London: Mercury's "Mean Anomaly 5 12 43 43"
The almanac's moment: 5 May 1753 (new style), 15 h 43 min of mean time from noon, taken as five hours later at
London, which is 24 April old style, 20 h 43 min.  Anomalies are counted from the aphelion, as Street counts.
usage: street.py"""
import math, json, datetime
def dms(s, d, m, sec=0): return s * 30 + d + m / 60 + sec / 3600
def jdn_julian(y, m, d):      # day number of a date in the old style (Julian calendar)
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3; return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def days(y0, m0, d0, h0, mi0, y1, m1, d1, h1, mi1): return jdn_julian(y1, m1, d1) - jdn_julian(y0, m0, d0) + (h1 * 60 + mi1 - h0 * 60 - mi0) / 1440.0
def kepler(M, e):
    E = M
    for _ in range(60): E = E - (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    return E
fmt = lambda x: '%d signs %d° %04.1f′' % (int(x // 30), int(x % 30), (x % 1) * 60)
T = (1753, 4, 24, 20, 43); out = {'moment_old_style_london': T}
for shift_h, label in ((5.0, 'five hours later at London (the almanac\'s own "near five hours west from London")'), (0.0, 'no change of meridian'), (5.01, '5 h 0.6 min (Philadelphia\'s true longitude)')):
    t = (1753, 4, 24, 15, 43 + round(shift_h * 60)) if shift_h != 5.0 else T
    # the Sun (the Earth)
    dE = days(1590, 3, 10, 23, 2, 1753, 4, 24, 15, 43) + shift_h / 24.0; year = 365 + (6 * 3600 + 8 * 60 + 30) / 86400.0; ME = (dms(8, 22, 47, 30) + 360.0 * dE / year) % 360.0
    ME20 = (dms(8, 22, 47, 30) + (19 * 360 + dms(11, 29, 53, 1)) * dE / 7305.0) % 360.0
    dM = days(1631, 10, 27, 22, 14, 1753, 4, 24, 15, 43) + shift_h / 24.0; per = 87 + (23 * 3600 + 15 * 60 + 53) / 86400.0; MM = (dms(5, 12, 43, 43) + 360.0 * dM / per) % 360.0
    print('%s:' % label); print('    the Sun\'s mean anomaly %s (by the 20-year motion: %s) | the almanac 10 signs 6° 21′: %+.1f′' % (fmt(ME), fmt(ME20), 60 * (ME - dms(10, 6, 21))))
    print('    Mercury\'s mean anomaly %s | the almanac 10 signs 19° 47′: %+.1f′' % (fmt(MM), 60 * (MM - dms(10, 19, 47))))
    if shift_h == 5.0: out['street'] = {'sun_mean_anomaly_deg': ME, 'sun_mean_anomaly_by_20_years_deg': ME20, 'mercury_mean_anomaly_deg': MM, 'sun_less_almanac_arcmin': 60 * (ME - dms(10, 6, 21)), 'mercury_less_almanac_arcmin': 60 * (MM - dms(10, 19, 47)), 'days_since_1590_epoch': dE, 'days_since_1631_epoch': dM}; ME5, MM5 = ME, MM
# the distances, on Street's ellipses, from his own mean anomalies and from the almanac's printed ones
def r_kepler(a, e, M_ap): return a * (1 - e * math.cos(kepler(math.radians(M_ap - 180.0), e)))
def r_simple(a, e, M_ap):      # the "simple elliptical hypothesis": the line from the empty focus turns evenly; the distance then from the ellipse
    M = math.radians(M_ap - 180.0); v = 2 * math.atan(math.tan(M / 2) * (1 + e) / (1 - e)); return a * (1 - e * e) / (1 + e * math.cos(v))
eS = 1732 / 100000.0; aM = 0.38710; eM = 7970 / 38710.0; out['elements'] = {'sun_eccentricity': eS, 'mercury_mean_distance': aM, 'mercury_eccentricity': eM}
print('the logarithms of the distances (the almanac: the Sun 5,004518; Mercury 4,656557):')
for name, a, e, Mst, Malm, printed in (('the Sun', 1.0, eS, ME5, dms(10, 6, 21), 5.004518), ('Mercury', aM, eM, MM5, dms(10, 19, 47), 4.656557)):
    k1, k2, s1 = 5 + math.log10(r_kepler(a, e, Mst)), 5 + math.log10(r_kepler(a, e, Malm)), 5 + math.log10(r_simple(a, e, Malm))
    print('    %-8s Street\'s ellipse, by Kepler\'s rule, at Street\'s anomaly %.6f, at the almanac\'s printed anomaly %.6f (%+.6f from the almanac); by the simple hypothesis of the empty focus %.6f (%+.6f)' % (name, k1, k2, k2 - printed, s1, s1 - printed))
    out.setdefault('logs', {})[name] = {'kepler_at_street_anomaly': k1, 'kepler_at_printed_anomaly': k2, 'simple_at_printed_anomaly': s1, 'printed': printed}
r_s = 10 ** (out['logs']['the Sun']['kepler_at_printed_anomaly'] - 5); r_m = 10 ** (4.656557 - 5); print('the third logarithm: the Sun\'s distance less Mercury\'s, %.6f, has the logarithm %.6f (the almanac 4,745839)' % (10 ** 0.004518 - r_m, 5 + math.log10(10 ** 0.004518 - r_m)))
json.dump(out, open('street.json', 'w'), indent=1)
