#!/usr/bin/env python3
# A first trial of fit.py: one made-up planet, noise-free and then with noise, at Piazzi's instants.
import os, sys, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A, obs, fit as Fm
O = obs.load(); tm = sum(o['t'] for o in O) / len(O) + A.DELTA_T
r0, v0 = (-1.2, 2.3, 0.15), (-0.0100, -0.0052, 0.0011); x0 = np.array(r0 + v0); print('truth: a %.4f e %.4f i %.3f node %.3f peri %.3f' % A.elements(r0, v0)[:5])
T7 = A.jd(1801, 12, 7, 18.0); rng = np.random.default_rng(3)
for sig in (0.0, 1.0):
    M = []
    for o in O:
        c = Fm.Ctx(o['t']); a, d = Fm.apparent(x0, tm, c)
        M.append(dict(t=o['t'], ra=a + sig * Fm.SRA * rng.standard_normal() / 3600 / math.cos(math.radians(d)), dec=d + sig * Fm.SDEC * rng.standard_normal() / 3600))
    t = time.time(); F = Fm.fit(M); el = A.elements(tuple(F['x'][:3]), tuple(F['x'][3:]))
    print(f"noise x{sig}: chi2 {F['chi2']:.3f} on {F['dof']} dof, settled {F['ok']}, rivals {F['rivals']}, {time.time() - t:.1f} s; a {el[0]:.4f} e {el[1]:.4f} i {el[2]:.3f} node {el[3]:.3f} peri {el[4]:.3f}")
    at, dt = Fm.astrometric(x0, tm, T7); af, df = Fm.astrometric(F['x'], F['t0'], T7); print(f'   7 Dec: truth {at:.4f} {dt:.4f}; fit {af:.4f} {df:.4f}; apart {A.sep(at, dt, af, df):.4f} deg')
    if sig: p, reach, lost = Fm.inside(F, T7, at, dt); print(f'   share of the cloud beyond the truth {p:.3f}; reach of the cloud {reach:.3f} deg; lost {lost}; six-number chance {Fm.inside6(F, x0):.3f}')
    t = time.time(); Cc = Fm.fit_circle(M); ac, dc = Fm.astrometric(Cc['x'], Cc['t0'], T7); print(f"   circle: radius {Cc['p'][0]:.4f}, chi2 {Cc['chi2']:.1f}, settled {Cc['ok']}, {time.time() - t:.1f} s; 7 Dec apart from truth {A.sep(at, dt, ac, dc):.3f} deg")
