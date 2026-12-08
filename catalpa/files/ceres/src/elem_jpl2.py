#!/usr/bin/env python3
# Two trials of elem.py asked for by the fresh readers of the sheet's first draft.
# (1) The turning to the ecliptic and equinox of the date, against JPL: JPL prints Vesta's apparent longitude and latitude from the Earth's centre
#     on the ecliptic of date (IAU 1976/80). Mine: the apparent direction on the ecliptic of J2000, turned by elem.j2date (mean ecliptic and equinox
#     of date), the nutation in longitude added. This is the 2.8-degree turn that Gauss's elements will need, tried against an outside source.
# (2) Vesta's orbit written the way an astronomer of 1801 printed elements (epoch at the start of 1801, mean noon at a stated meridian; mean
#     longitude at the epoch; longitude of the APHELION; logarithm of the half-axis; all on the mean ecliptic and equinox of 1801.0), read back by
#     the same steps the sheet fixes for Gauss's print, carried to 7 December and set beside JPL's own place for Vesta.
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A, fit as Fm, elem
D = os.path.expanduser('~/ceres/lit/jpl-test/'); MON = dict(Jan=1, Feb=2, Mar=3, Apr=4, May=5, Jun=6, Jul=7, Aug=8, Sep=9, Oct=10, Nov=11, Dec=12)
def body(fn): t = open(D + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
V = {round(float(w[0]) - 0.5): (np.array([float(z) for z in w[2:8]]), float(w[0])) for w in body('vesta-vectors.txt')}; worst = 0.0
print('(1) apparent longitude and latitude on the ecliptic of date, mine less JPL\'s (sec of arc)')
for w in body('vesta-ecliptic.txt'):
    y, m, d = w[0].split()[0].split('-'); t_ut = A.jd(int(y), MON[m], int(d), 18.0); key = round(A.jd(int(y), MON[m], int(d)) - 0.5)
    if key not in V: continue
    x, t0 = V[key]; c = Fm.Ctx(t_ut, topo=False); g = Fm.geo(x, t0, c); n = math.sqrt(sum(z * z for z in g)); u = tuple(g[k] / n + c.Ev[k] / A.C_AUD for k in range(3))
    e = elem.j2date(c.t, u); lon = math.degrees(math.atan2(e[1], e[0])) % 360 + math.degrees(A.nutation(c.t)[0]); lat = math.degrees(math.asin(e[2] / math.sqrt(sum(z * z for z in e))))
    dl = ((lon - float(w[5]) + 180) % 360 - 180) * 3600 * math.cos(math.radians(lat)); db = (lat - float(w[6])) * 3600; worst = max(worst, abs(dl), abs(db)); print(f'   {w[0]}  {dl:+6.2f} {db:+6.2f}')
print(f'   largest: {worst:.2f} sec'); assert worst < 1.0
# (2)
key = round(A.jd(1801, 1, 21) - 0.5); x, t0 = V[key]; eq = A.jd(1801, 1, 1); a, e, inc, node, peri, L = elem.from_state(x, t0, eq)
SEEBERG = 10.0 + 43.0 / 60 + 48.0 / 3600          # east longitude of the Seeberg observatory near Gotha, degrees (10 deg 43.8 min)
epoch_ut = A.jd(1800, 12, 31, 12.0 - SEEBERG / 15.0); epoch = epoch_ut + A.DELTA_T          # "the beginning of 1801": mean noon of 31 December 1800 at Seeberg
n = math.degrees(A.K / a ** 1.5); L0 = (L - n * (t0 - epoch)) % 360; printed = dict(loga=math.log10(a), e=e, inc=inc, node=node, aphelion=(peri + 180) % 360, L0=L0, daily=n * 3600)
print('(2) Vesta in the form of 1801: log half-axis %.7f, eccentricity %.7f, tilt %.5f, node %.5f, aphelion %.5f, mean longitude at the epoch %.5f, daily motion %.3f sec' % tuple(printed[k] for k in ('loga', 'e', 'inc', 'node', 'aphelion', 'L0', 'daily')))
PR = dict(loga=printed['loga'], e=printed['e'], inc=printed['inc'], node=printed['node'], aphelion=printed['aphelion'], L0=printed['L0'], epoch_y=1800, epoch_m=12, epoch_d=31, epoch_h=12.0, meridian=SEEBERG, equinox_y=1801.0)
s = np.array(elem.state_from_print(PR, t0))          # the same road Gauss's printed figures will take
print('    read back and carried to the middle of the arc: apart from JPL\'s state by %.1e AU, %.1e AU/day' % (np.abs(s[:3] - x[:3]).max(), np.abs(s[3:] - x[3:]).max()))
G = {w[0]: (float(w[3]), float(w[4])) for w in body('vesta-geocentre.txt')}; a7, d7 = Fm.astrometric(s, t0, A.jd(1801, 12, 7, 18.0)); ja, jd_ = G['1801-Dec-07 18:00']
print(f'    its place on 7 Dec 18 h UT against JPL\'s Vesta: {A.sep(a7, d7, ja, jd_) * 3600:.1f} sec of arc apart (leaving out the planets\' pull costs Vesta 26 by then)'); assert A.sep(a7, d7, ja, jd_) * 3600 < 40
s2 = np.array(elem.state_from_print(PR, t0, hour=24.0)); b7, e7 = Fm.astrometric(s2, t0, A.jd(1801, 12, 7, 18.0))
print(f'    the epoch read as the midnight after in place of noon moves the December place by {A.sep(a7, d7, b7, e7):.3f} deg')
PR3 = {k: v for k, v in PR.items() if k != 'loga'}; PR3.update(daily=printed['daily'] + elem.PRECESSION_DAILY, tropical=1)
with open(os.path.expanduser('~/ceres/data/vesta-elements-test.tsv'), 'w') as f:
    f.write("# NOT Gauss's and not Ceres's: Vesta's orbit of January 1801 (JPL) written in the form of 1801, for the rehearsal of score.py. hour_stated 0 = the print does not say noon or midnight\n")
    for k, v in list(PR.items()) + [('hour_stated', 0)]: f.write(f'{k}\t{v:.7f}\n')
with open(os.path.expanduser('~/ceres/data/vesta-elements-test-reader.tsv'), 'w') as f:
    f.write("# the same with one figure changed (the mean longitude half a degree more), as a second reader's differing figures would stand\n")
    for k, v in list(PR.items()) + [('hour_stated', 0)]: f.write(f'{k}\t{v + (0.5 if k == "L0" else 0):.7f}\n')
s3 = np.array(elem.state_from_print(PR3, t0)); c7, f7 = Fm.astrometric(s3, t0, A.jd(1801, 12, 7, 18.0))
print(f'    the half-axis taken from a tropical daily motion in place of its logarithm: the December place moves by {A.sep(a7, d7, c7, f7) * 3600:.2f} sec of arc'); assert A.sep(a7, d7, c7, f7) * 3600 < 1.0; print('passed')
