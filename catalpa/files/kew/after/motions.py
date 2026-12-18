#!/usr/bin/env python3
"""motions.py (a look after the run; not sealed): the difference of declination of tau Persei and gamma Draconis at the beginning of 1726,
and with it the screw and the constant of today's reckoning, under each set of places and motions in hand:
  the Hipparcos catalogue of 1997 (the sealed run's);  its new reduction of 2007 (I/311);  the FK5's own places and motions (I/149A; epoch
  and equinox J2000 in its own system: the tie to the Hipparcos frame, some hundredths of a second, is not applied);  the Hipparcos places
  with the FK5's motions;  the Hipparcos places with the Bright Star Catalogue's motions.
Beside: the screw by Graham's dimensions as Auwers reckons it (16.868), and Auwers's own difference from seventeen catalogues (286.35).
The fetched rows are in ~/kew/lit/pm (VizieR's mirror at Harvard, 17 December 2026).  Writes after/out/motions.out."""
import os, sys, math
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
sys.path.insert(0, os.path.expanduser('~/kew/src')); import kew
stars = kew.stars; AS = kew.AS
JD = stars.jd_of(1726, 1, 0) + 0.67; J1991 = 2448349.0625; J2000 = 2451545.0
def mean_dec(ra_deg, de_deg, pmra, pmde, jd, epoch):
    """kew.mean_dec with the epoch of the place as an argument (motions in thousandths of a second a year)"""
    yrs = (jd - epoch) / 365.25; T = (jd - 2451545.0) / 36525.0
    de0 = math.radians(de_deg + pmde * 1e-3 * yrs / 3600.0); ra0 = math.radians(ra_deg + pmra * 1e-3 * yrs / 3600.0 / math.cos(math.radians(de_deg)))
    gam = (-0.052928 + (10.556378 + (0.4932044 + (-0.00031238 + (-0.000002788 + 0.0000000260 * T) * T) * T) * T) * T) * AS
    phi = (84381.412819 + (-46.811016 + (0.0511268 + (0.00053289 + (-0.000000440 - 0.0000000176 * T) * T) * T) * T) * T) * AS
    psi = (-0.041775 + (5038.481484 + (1.5584175 + (-0.00018522 + (-0.000026452 - 0.0000000148 * T) * T) * T) * T) * T) * AS
    eps = (84381.406 + (-46.836769 + (-0.0001831 + (0.00200340 + (-0.000000576 - 0.0000000434 * T) * T) * T) * T) * T) * AS
    v = kew.R1(-eps) @ kew.R3(-psi) @ kew.R1(phi) @ kew.R3(gam) @ np.array([math.cos(de0) * math.cos(ra0), math.cos(de0) * math.sin(ra0), math.sin(de0)])
    return math.asin(v[2]) / AS
dms = lambda d, m, s: d + m / 60.0 + s / 3600.0
hms = lambda h, m, s: 15.0 * (h + m / 60.0 + s / 3600.0)
H1 = kew.HIP                                                                                           # 1997: degrees at 1991.25, motions
H2 = {'G': (269.15157428, 51.48895101, -8.48, -22.79), 'TP': (43.56442622, 52.76248950, -1.26, -4.37)}   # 2007 (lit/pm/hip2.tsv); ranges of the motions in declination 0.10 and 0.29
# the FK5 (lit/pm/fk5-gdra.tsv, fk5-tper.tsv): J2000 places; motions in seconds of time and of arc a century; mean epochs of the declinations 1931.31 and 1937.39; ranges 0.36 and 0.48 thousandths a year
F5 = {'G': (hms(17, 56, 36.367), dms(51, 29, 20.21), -0.081 * 15.0 * 10.0 * math.cos(math.radians(51.489)), -1.94 * 10.0), 'TP': (hms(2, 54, 15.457), dms(52, 45, 44.95), -0.004 * 15.0 * 10.0 * math.cos(math.radians(52.762)), -0.54 * 10.0)}
# the motion of each star from the FK5's place at the FK5's own mean epoch to the Hipparcos place of 1991.25 ("the long base"; added after the checker's report 123, which asked for tau Persei's beside gamma Draconis's)
EPF = {'G': 1931.31, 'TP': 1937.39}
LB = {k: (H2[k][1] * 3600.0 - (F5[k][1] * 3600.0 + F5[k][3] * 1e-3 * (EPF[k] - 2000.0))) / (1991.25 - EPF[k]) * 1e3 for k in ('G', 'TP')}
SETS = [('the Hipparcos catalogue of 1997 (the sealed run)', H1, J1991, None),
        ('its new reduction of 2007', H2, J1991, None),
        ('the FK5, its own places and motions', F5, J2000, None),
        ('Hipparcos places (1997), the FK5\'s motions in declination', {k: (H1[k][0], H1[k][1], H1[k][2], F5[k][3]) for k in H1}, J1991, None),
        ('Hipparcos places (1997), the Bright Star Catalogue\'s motions', {k: (H1[k][0], H1[k][1], H1[k][2], kew.BSC_PMDE[k]) for k in H1}, J1991, None),
        ('Hipparcos places; gamma Draconis by the long base, tau Persei Hipparcos', {'G': (H1['G'][0], H1['G'][1], H1['G'][2], LB['G']), 'TP': H1['TP']}, J1991, None),
        ('Hipparcos places; both stars by the long base', {k: (H1[k][0], H1[k][1], H1[k][2], LB[k]) for k in H1}, J1991, None)]
out = []; P = out.append
T1, EQ = kew.load(); m = kew.modern(kew.places(kew.join(T1, EQ))); K1 = m['K']
chk = mean_dec(*H1['TP'], JD, J1991) - mean_dec(*H1['G'], JD, J1991); assert abs(chk - (kew.mean_dec(*H1['TP'], JD) - kew.mean_dec(*H1['G'], JD))) < 1e-9
P('today\'s reckoning at 16.973 (the sealed run): %.4f; his measured difference 287.04 on an arc of 323.0' % K1)
P('%-62s %9s %9s %9s %9s' % ('places and motions', 'motions', 'at 1726.0', 'screw', 'constant'))
for nm, S, ep, _ in SETS:
    d = mean_dec(*S['TP'], JD, ep) - mean_dec(*S['G'], JD, ep); sc = kew.SCREW0 * (1.0 + (d - 287.04) / 323.0)
    P('%-62s %+9.2f %9.3f %9.4f %9.4f' % (nm, S['TP'][3] - S['G'][3], d, sc, K1 * sc / kew.SCREW0))
P('%-62s %9s %9.3f %9.4f %9.4f' % ('Auwers: seventeen catalogues of 1755 to 1865', '', 286.35, kew.SCREW0 * (1.0 + (286.35 - 287.04) / 323.0), K1 * (1.0 + (286.35 - 287.04) / 323.0)))
P('%-62s %9s %9s %9.4f %9.4f' % ('Graham\'s dimensions as Auwers reckons them (no star places)', '', '', 16.868, K1 * 16.868 / kew.SCREW0))
P('(motions: tau Persei less gamma Draconis in declination, thousandths of a second a year; a thousandth is worth 0.265 second at 1726)')
# what mean motion of the pair from 1726 to 1991 does Auwers's figure ask for, with the Hipparcos places?
base = mean_dec(*H1['TP'], JD, J1991) - mean_dec(*H1['G'], JD, J1991); per = (mean_dec(H1['TP'][0], H1['TP'][1], H1['TP'][2], H1['TP'][3] + 1.0, JD, J1991) - mean_dec(*H1['G'], JD, J1991)) - base
need = (H1['TP'][3] - H1['G'][3]) + (286.35 - base) / per
P('his 286.35 with the Hipparcos places of 1991 asks a motion of the pair of %+.2f, give or take %.2f (his probable error 0.255 as a mean error, 0.378, over 265 years); Hipparcos has %+.2f and %+.2f, the FK5 %+.2f' % (need, 0.378 / abs(per), H1['TP'][3] - H1['G'][3], H2['TP'][3] - H2['G'][3], F5['TP'][3] - F5['G'][3]))
# the FK5's place of each star at its own mean epoch against the Hipparcos place carried there by each motion (declination, seconds; no rotation: both at the equinox J2000)
for k, nm, ep in (('G', 'gamma Draconis', 1931.31), ('TP', 'tau Persei', 1937.39)):
    f = F5[k][1] * 3600.0 + F5[k][3] * 1e-3 * (ep - 2000.0); h_h = H2[k][1] * 3600.0 + H2[k][3] * 1e-3 * (ep - 1991.25); h_f = H2[k][1] * 3600.0 + F5[k][3] * 1e-3 * (ep - 1991.25)
    P('%s at %.2f: the FK5\'s place less the Hipparcos place carried back by the Hipparcos motion %+.3f, by the FK5\'s motion %+.3f; the motion from the FK5\'s place then to the Hipparcos place of 1991: %+.2f' % (nm, ep, f - h_h, f - h_f, (H2[k][1] * 3600.0 - f) / (1991.25 - ep) * 1e3))
open(kew.HH + 'after/out/motions.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
