#!/usr/bin/env python3
# The first step after the lock: the fit on Piazzi's rows, and where it and the best circle put the planet on 7 December 1801, written down
# BEFORE Gauss's elements are read and BEFORE the truth is fetched (the order the sheet fixes). It uses no truth file.     fileplace.py
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A, obs, fit as Fm
O = obs.load()
for o in O: o['use_ra'] = (o['mark'] != '::'); o['use_dec'] = (not o['est'])
T7 = A.jd(1801, 12, 7, 18.0); F = Fm.fit(O); el = A.elements(tuple(F['x'][:3]), tuple(F['x'][3:])); a7, d7 = Fm.astrometric(F['x'], F['t0'], T7)
print(f"least squares: chi-square {F['chi2']:.3f} on {F['dof']}; settled {F['ok']}; rival endings {F['rivals']}")
print('   state at the middle of the arc (JD %.6f TT; ecliptic of J2000; AU, AU/day): ' % F['t0'] + ' '.join(f'{z:.10f}' for z in F['x']))
print(f'   half-axis {el[0]:.5f}, eccentricity {el[1]:.5f}, tilt {el[2]:.4f}, node {el[3]:.4f}, perihelion {((el[3] + el[4]) % 360):.4f}')
print(f'   7 Dec 1801, 18 h UT, from the Earth\'s centre, J2000: RA {a7:.5f} Dec {d7:+.5f}')
for r in F.get('others', []): print('   rival ending: chi-square %.3f; 7 Dec RA %.5f Dec %+.5f' % ((r[0],) + Fm.astrometric(r[1], F['t0'], T7)))
C = Fm.fit_circle(O, P=F['P']); ac, dc = Fm.astrometric(C['x'], C['t0'], T7)
print(f"best circle: radius {C['p'][0]:.5f}; chi-square {C['chi2']:.1f} on {C['dof']}; settled {C['ok']}; rival endings {C.get('rivals', 'not counted')}; 7 Dec RA {ac:.5f} Dec {dc:+.5f}")
for r in C.get('others', []): print('   rival ending: chi-square %.1f; 7 Dec RA %.5f Dec %+.5f' % ((r[0],) + Fm.astrometric(Fm.circ_state(r[1]), C['t0'], T7)))
