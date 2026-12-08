#!/usr/bin/env python3
# For each row: the right ascension that the printed longitude implies (my declination kept), and the declination that the printed latitude
# implies (my right ascension kept), with the obliquity that fits the table best. Where my reading and the implied value differ by a round
# number of seconds or minutes, either I misread a digit or the print itself is inconsistent. (I first wrote here that the September print of the
# table would decide; I took no figure from that print. What decided: the same page in a second scan, and the smooth curve of smooth2.py.)
import math, sys
sys.path.insert(0, '/home/agent1/ceres/src'); sys.argv = ['x']
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import check_table as C
eps = C.eps
def fmt(x): d = int(x); m = int((x - d) * 60); s = (x - d - m / 60) * 3600; return f'{d} {m} {s:.1f}'
print(f'obliquity used: {fmt(eps)}')
for r in C.rows:
    if r['ra'] == '-' or r['dec'] == '-' or r['lon'] == '-': continue
    ra, dec = C.dms(r['ra']), C.dms(r['dec']); lam0 = C.signs(r['lon'])
    lo, hi = ra - 1, ra + 1
    for _ in range(60):
        mid = (lo + hi) / 2
        if C.ecl(mid, dec, eps)[0] < lam0: lo = mid
        else: hi = mid
    line = f"{r['date']}: RA read {r['ra']:<12s} implied by the printed longitude {fmt(lo):<12s} ({(lo - ra) * 3600:+7.1f} sec)"
    if r['lat'] != '-':
        b0 = -C.dms(r['lat']); lo2, hi2 = dec - 1, dec + 1
        for _ in range(60):
            mid = (lo2 + hi2) / 2
            if C.ecl(ra, mid, eps)[1] < b0: lo2 = mid
            else: hi2 = mid
        line += f"; Dec read {r['dec']:<11s} implied by the printed latitude {fmt(lo2):<12s} ({(lo2 - dec) * 3600:+7.1f} sec)"
    print(line)
