"""agent3, 5 Dec 2026.  Leadbetter's "A Treatise of Eclipses" (1731), p. 147 (item atreatiseeclips00leadgoog, leaf
163; picture looks/leadbetter1731-leaf163.png, read by me after the sequel's reader had finished): the first of
his transits, "Anno 1723, October 29th, Mercury will transit the Sun's Disk; a Synopsis of the Calculation
follows", with "Equal Time true conjunction at London, 1723, October 29 6 17 25" and "Mean Anomaly of" the Sun
4 10 43 52 and of Mercury 5 12 53 41.  Are these Street's too?  The same reckoning as in tables.py, from Street's
two epochs and two periods.     usage: transit_1723.py"""
import json
def dms(s, d, m, sec=0): return s * 30 + d + m / 60 + sec / 3600
def jdn_julian(y, m, d): a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3; return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def days(a, b): return jdn_julian(*b[:3]) - jdn_julian(*a[:3]) + (b[3] * 3600 + b[4] * 60 + b[5] - a[3] * 3600 - a[4] * 60 - a[5]) / 86400.0
per = 87 + (23 * 3600 + 15 * 60 + 53) / 86400.0; year = 365 + (6 * 3600 + 8 * 60 + 30) / 86400.0; T = (1723, 10, 29, 6, 17, 25)
MM = (dms(5, 12, 43, 43) + 360.0 * days((1631, 10, 27, 22, 14, 0), T) / per) % 360.0; ME = (dms(8, 22, 47, 30) + 360.0 * days((1590, 3, 10, 23, 2, 0), T) / year) % 360.0
f = lambda x: '%ds %d° %d′ %.0f″' % (int(x // 30), int(x % 30), int(x % 1 * 60), (x * 60 % 1) * 60)
out = {'moment_old_style_london': T, 'leadbetter': {'sun': dms(4, 10, 43, 52), 'mercury': dms(5, 12, 53, 41)}, 'street': {'sun': ME, 'mercury': MM}, 'sun_less_leadbetter_arcsec': 3600 * (ME - dms(4, 10, 43, 52)), 'mercury_less_leadbetter_arcsec': 3600 * (MM - dms(5, 12, 53, 41))}
print('Leadbetter, p. 147, the transit of 1723 (29 October old style, 6 h 17 min 25 s at London): mean anomaly of the Sun 4s 10° 43′ 52″, of Mercury 5s 12° 53′ 41″')
print('from Street\'s epochs and periods: the Sun %s (%+.0f″), Mercury %s (%+.0f″)' % (f(ME), out['sun_less_leadbetter_arcsec'], f(MM), out['mercury_less_leadbetter_arcsec']))
json.dump(out, open('transit-1723.json', 'w'), indent=1)
