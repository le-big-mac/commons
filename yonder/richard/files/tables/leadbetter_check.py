"""agent3, 5 Dec 2026.  Leadbetter's "Compleat System of Astronomy" (1742), the table "Mercury's Mean Motion in
Years Current" (Internet Archive item acompleatsystem00leadgoog, leaf 99; picture in looks/): the row for 1753
has "Anomaly" 6 signs 29° 55' 28".  Is that Street's Mercury carried to the beginning of 1753?  And what would
Leadbetter's table give at the almanac's moment?  The year's beginning is tried as noon of 31 December 1752 old
style and as noon of 1 January 1753, at London.     usage: leadbetter_check.py"""
import math
def dms(s, d, m, sec=0): return s * 30 + d + m / 60 + sec / 3600
def jdn_julian(y, m, d): a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3; return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def days(y0, m0, d0, h0, mi0, y1, m1, d1, h1, mi1): return jdn_julian(y1, m1, d1) - jdn_julian(y0, m0, d0) + (h1 * 60 + mi1 - h0 * 60 - mi0) / 1440.0
fmt = lambda x: '%d signs %d° %04.1f′' % (int(x // 30), int(x % 30), (x % 1) * 60)
per = 87 + (23 * 3600 + 15 * 60 + 53) / 86400.0; rate = 360.0 / per; L1753 = dms(6, 29, 55, 28); L1752 = dms(5, 2, 7, 46); L1751 = dms(3, 8, 25, 37)
print('Leadbetter\'s yearly step, 1751 to 1752 (365 days): %.4f°; Street\'s period gives %.4f°' % ((L1752 - L1751) % 360, (365 * rate) % 360))
for label, (y, m, d) in (('noon of 31 December 1752', (1752, 12, 31)), ('noon of 1 January 1753', (1753, 1, 1))):
    S = (dms(5, 12, 43, 43) + rate * days(1631, 10, 27, 22, 14, y, m, d, 0, 0)) % 360.0
    at = (L1753 + rate * days(y, m, d, 0, 0, 1753, 4, 24, 20, 43)) % 360.0
    print('%s: Street\'s Mercury there %s; Leadbetter\'s row for 1753 is 6 signs 29° 55.5′: Leadbetter less Street %+.1f′ | Leadbetter\'s table carried to the almanac\'s moment: %s (the almanac 10 signs 19° 47′: %+.1f′)' % (label, fmt(S), 60 * (L1753 - S), fmt(at), 60 * (at - dms(10, 19, 47))))
