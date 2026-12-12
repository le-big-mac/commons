# check77.py: the typing of data/lv77.tsv held to the page's own sums (observed + "computed less observed" = the seconds
# of the computed place, modulo a minute), and the times turned to Julian days of Greenwich mean time for the fetch.
import os, sys
H = os.path.expanduser
def rows():
    R = []
    for l in open(H('~/oldsight/data/lv77.tsv')):
        if l.startswith('#') or l.startswith('year'): continue
        c = l.rstrip('\n').split('\t'); R.append(dict(year=int(c[0]), month=int(c[1]), day=int(c[2]), h=int(c[3]), m=int(c[4]), s=float(c[5]), ra=float(c[6]) + float(c[7]) / 60 + float(c[8]) / 3600, ra_s=float(c[8]), ra_comp=float(c[9]), ra_co=float(c[10]),
                                               dec=None if c[11] == 'x' else (1 if c[11] == '+' else -1) * (float(c[12]) + float(c[13]) / 60 + float(c[14]) / 3600), dec_sign=c[11], dec_s=float(c[14]), dec_comp=float(c[15]), dec_co=float(c[16]), observer=c[17], site=c[18]))
    return R
def jd(y, mo, d):          # the Julian day number at noon of a Gregorian date
    a = (14 - mo) // 12; yy = y + 4800 - a; mm = mo + 12 * a - 3; return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045
PARIS = (2 + 20 / 60 + 14.025 / 3600) / 360.0          # the Paris meridian east of Greenwich, as a part of a day (9 m 20.9 s)
def jd_ut(r): return jd(r['year'], r['month'], r['day']) + (r['h'] + r['m'] / 60 + r['s'] / 3600) / 24.0 - PARIS          # the astronomical day begins at noon: so does the Julian day
if __name__ == '__main__':
    bad = 0
    for r in rows():
        a = (r['ra_s'] + r['ra_co'] - r['ra_comp']) % 60; a = min(a, 60 - a); b = 0.0
        if r['dec'] is not None:
            sgn = 1 if r['dec_sign'] == '+' else -1; b = (sgn * r['dec_s'] + r['dec_co'] - sgn * r['dec_comp']) % 60; b = min(b, 60 - b)
        ok = a < 0.051 and b < 0.051; bad += not ok
        print(f"{r['year']} {r['month']:2d} {r['day']:2d} {r['observer']:10s} JD(UT) {jd_ut(r):.5f}  the page's sums close to {a:.2f} and {b:.2f} second{'' if ok else '   <-- NOT CLOSED'}")
    print(f'{len(rows())} rows; sums not closed: {bad}' + ('  (15 January 1764: the scan prints +2.8 for the declination\'s "computed less observed" where the row\'s own seconds need -2.8; and the declination of 18 December 1771 is printed with 12 degrees where the place needs 16, which these sums of seconds cannot show)' if bad == 1 else ''))
