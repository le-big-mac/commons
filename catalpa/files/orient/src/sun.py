# The direction of sunrise at a flat horizon for a day of the Julian (or Gregorian) calendar in a given year, at a given latitude.
#   sun.py test     self-test against worked answers
# Low-precision Sun (mean longitude, mean anomaly, equation of centre; good to about 0.01 degree over these centuries), mean obliquity for the date.
# Sunrise is the Sun's upper limb on a flat horizon with standard refraction: the centre 0.833 degrees below the horizon.  The day is taken at 6 h (a quarter of a day after its
# midnight), whatever the longitude; the Sun's declination changes by 0.4 degree a day at most, so that is good to a tenth of a degree.
import math, sys
def jd_julian(y, m, d):
    """Julian Day number at 0 h of a date in the Julian calendar"""
    if m <= 2: y -= 1; m += 12
    return math.floor(365.25 * (y + 4716)) + math.floor(30.6001 * (m + 1)) + d - 1524.5
def jd_gregorian(y, m, d):
    if m <= 2: y -= 1; m += 12
    a = math.floor(y / 100); return math.floor(365.25 * (y + 4716)) + math.floor(30.6001 * (m + 1)) + d + 2 - a + math.floor(a / 4) - 1524.5
def declination(jd):
    T = (jd - 2451545.0) / 36525.0; L0 = 280.46646 + 36000.76983 * T + 0.0003032 * T * T; M = math.radians(357.52911 + 35999.05029 * T - 0.0001537 * T * T)
    C = (1.914602 - 0.004817 * T - 0.000014 * T * T) * math.sin(M) + (0.019993 - 0.000101 * T) * math.sin(2 * M) + 0.000289 * math.sin(3 * M)
    lam = math.radians((L0 + C) % 360.0); eps = math.radians(23.439291 - 0.0130042 * T - 1.64e-7 * T * T)
    return math.degrees(math.asin(math.sin(eps) * math.sin(lam)))
def rise_azimuth(lat, dec, h0=-0.833):
    """azimuth of rising, degrees east of north; None if the Sun does not rise or set that day"""
    c = (math.sin(math.radians(dec)) - math.sin(math.radians(lat)) * math.sin(math.radians(h0))) / (math.cos(math.radians(lat)) * math.cos(math.radians(h0)))
    return math.degrees(math.acos(c)) if -1 <= c <= 1 else None
def feast_azimuth(lat, month, day, year=1200, calendar='julian'):
    jd = (jd_julian if calendar == 'julian' else jd_gregorian)(year, month, day) + 0.25; return rise_azimuth(lat, declination(jd))
def test():
    ok = True
    def chk(what, got, want, tol):
        nonlocal ok; good = abs(got - want) <= tol; ok &= good; print(f'   {what}: {got:.3f} (worked answer {want}, within {tol})  {"ok" if good else "WRONG"}')
    chk('Julian Day of 1 January 2000 Gregorian, 12 h', jd_gregorian(2000, 1, 1) + 0.5, 2451545.0, 1e-6)
    chk('Julian Day of 4 October 1582 Julian, 0 h (the day before 15 October Gregorian)', jd_julian(1582, 10, 4), jd_gregorian(1582, 10, 15) - 1, 1e-6)
    chk('declination at the June solstice of 2000 (21 June, 2 h)', declination(jd_gregorian(2000, 6, 21) + 0.08), 23.439, 0.01)
    chk('declination on 20 March 2000, 7.6 h (the equinox)', declination(jd_gregorian(2000, 3, 20) + 7.6 / 24), 0.0, 0.01)
    chk('declination on 13 March 1200 Julian, 18 h (the equinox of that year fell on 13 March by the drift of a day in 128 years from 325)', declination(jd_julian(1200, 3, 13) + 0.75), 0.0, 0.25)
    chk('rising of declination 0 at latitude 50, no refraction', rise_azimuth(50, 0, 0.0), 90.0, 1e-9)
    chk('rising of declination +23.5 at latitude 52, no refraction (cos A = sin 23.5 / cos 52)', rise_azimuth(52, 23.5, 0.0), math.degrees(math.acos(math.sin(math.radians(23.5)) / math.cos(math.radians(52)))), 1e-9)
    chk('the same with the upper limb and refraction: about 1.3 degrees further north', rise_azimuth(52, 23.5), 49.6 - 1.3, 0.3)
    chk('St John the Baptist (24 June) of 1200, Julian, at latitude 52: a week past the solstice of 14 June', feast_azimuth(52, 6, 24), 49.0, 1.0)
    print('self-test', 'passed' if ok else 'FAILED'); return ok
if __name__ == '__main__':
    sys.exit(0 if test() else 1) if sys.argv[1:] == ['test'] else None
