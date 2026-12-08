#!/usr/bin/env python3
# Made-up planets, to learn what the fit can and cannot do before it meets Piazzi's own figures.     dry.py N KIND SEED [NOISE]
#   Every made-up planet stands, on 1 January 1801, in the direction Piazzi printed for that evening; its orbit is drawn at random among
#   orbits like the main belt's (half-axis 2.1 to 3.3 AU, eccentricity 0 to 0.25, tilt up to 20 degrees, any place on its ellipse).
#   KIND any  : all such planets
#   KIND like : only those whose noise-free path resembles the printed one in three gross figures: the change of right ascension from 1 Jan to
#               11 Jan (-0.42 deg, within 0.10) and to 11 Feb (+2.48, within 0.25), and of declination to 11 Feb (+3.17, within 0.25)
#   It is "observed" at Piazzi's instants from Palermo, with Gaussian errors of 4.4 sec in RA (on the sky) and 1.5 in Dec (NOISE multiplies them;
#   NOISE t = errors with heavier tails, Student's t of 3 degrees scaled to the same middle half), and the same two figures left out
#   as in the real table (the RA marked "::", the estimated Dec). Then: the least-squares orbit, the best circle, and where each puts the planet
#   on 7 December 1801 at 18 h UT, beside where the made-up planet truly is.
import os, sys, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A, obs, fit as Fm
from multiprocessing import Pool
O = obs.load(); CT = [Fm.Ctx(o['t']) for o in O]; T0 = sum(c.t for c in CT) / len(CT); T7 = A.jd(1801, 12, 7, 18.0); T31 = A.jd(1801, 12, 31, 18.0)
I11 = [o['date'] for o in O].index('1801-01-11'); REAL = (O[I11]['ra'] - O[0]['ra'], O[-1]['ra'] - O[0]['ra'], O[-1]['dec'] - O[0]['dec'])
WRONG = sys.argv[5] if len(sys.argv) > 5 else ''          # a fifth word tries a wrong reading of the table: mean (no aberration, no nutation in the fit), noab (no aberration), geo (the observer taken at the Earth's centre)
def first_direction():
    a, d = math.radians(O[0]['ra']), math.radians(O[0]['dec']); return np.array(Fm.tmul(CT[0].M, (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))))
U1 = first_direction(); E1 = np.array(CT[0].E)
def draw(rng):
    """a made-up planet: its state at the first instant (ecliptic of J2000), or None if the draw cannot stand in that direction"""
    a = rng.uniform(2.1, 3.3); e = rng.uniform(0, 0.25); inc = math.radians(rng.uniform(0, 20)); nu = rng.uniform(0, 2 * math.pi); p = a * (1 - e * e); r = p / (1 + e * math.cos(nu))
    b = float(E1 @ U1); q = b * b - (float(E1 @ E1) - r * r)
    if q <= 0: return None
    rho = -b + math.sqrt(q); P = E1 + rho * U1; rh = P / r; lat = math.asin(rh[2])
    if math.cos(inc) > math.cos(lat): return None
    chi = math.acos(math.cos(inc) / math.cos(lat)) * rng.choice((-1, 1)); eh = np.cross((0, 0, 1.0), rh); eh /= np.linalg.norm(eh); qh = np.cross(rh, eh)
    th = math.cos(chi) * eh + math.sin(chi) * qh; s = math.sqrt(A.GM / p); v = s * e * math.sin(nu) * rh + s * (1 + e * math.cos(nu)) * th
    return np.concatenate([P, v])
def like(x):
    t1 = CT[0].t; a0, d0 = Fm.apparent(x, t1, CT[0]); a1, d1 = Fm.apparent(x, t1, CT[I11]); a2, d2 = Fm.apparent(x, t1, CT[-1])
    return abs((a1 - a0) - REAL[0]) < 0.10 and abs((a2 - a0) - REAL[1]) < 0.25 and abs((d2 - d0) - REAL[2]) < 0.25
def one(args):
    k, kind, seed, noise = args; rng = np.random.default_rng([seed, k]); tries = 0
    while True:
        x1 = draw(rng); tries += 1
        if x1 is None: continue
        if kind == 'any' or like(x1): break
    t1 = CT[0].t; r, v = A.kepler(tuple(x1[:3]), tuple(x1[3:]), T0 - t1); xt = np.array(r + v); M = []
    for o, c in zip(O, CT):
        a, d = Fm.apparent(xt, T0, c)
        if noise == 't': za, zd = rng.standard_t(3, 2) * (0.6745 / 0.7649)
        else: za, zd = rng.standard_normal(2) * float(noise)
        M.append(dict(t=o['t'], ra=a + za * Fm.SRA / 3600 / math.cos(math.radians(d)), dec=d + zd * Fm.SDEC / 3600, use_ra=(o['mark'] != '::'), use_dec=(not o['est'])))
    if WRONG == 'mean': Fm.MODEL.update(aberration=False, nutation=False)          # the fit takes the places as freed of aberration and nutation, which they are not
    if WRONG == 'noab': Fm.MODEL.update(aberration=False)
    if WRONG == 'geo':
        for m in M: m['geo'] = True
    el = A.elements(tuple(xt[:3]), tuple(xt[3:])); at, dt = Fm.astrometric(xt, T0, T7); F = Fm.fit(M, topo=(WRONG != 'geo')); out = [k, tries, el[0], el[1], el[2]]
    if F is None: return out + [float('nan')] * 12
    ef = A.elements(tuple(F['x'][:3]), tuple(F['x'][3:])); af, df = Fm.astrometric(F['x'], F['t0'], T7); p, reach, lost = Fm.inside(F, T7, at, dt, n=300, seed=k); p6 = Fm.inside6(F, xt)
    a31, d31 = Fm.astrometric(xt, T0, T31); f31 = Fm.astrometric(F['x'], F['t0'], T31)
    Cc = Fm.fit_circle(M, P=F['P']); Fm.MODEL.update(aberration=True, nutation=True); ac, dc = Fm.astrometric(Cc['x'], Cc['t0'], T7) if Cc else (float('nan'),) * 2
    return out + [ef[0], ef[1], F['chi2'], F['rivals'], int(F['ok']), A.sep(at, dt, af, df), A.sep(a31, d31, *f31), p, reach, p6, Cc['p'][0] if Cc else float('nan'), A.sep(at, dt, ac, dc) if Cc else float('nan')]
if __name__ == '__main__':
    N, kind, seed = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]); noise = sys.argv[4] if len(sys.argv) > 4 else '1'; t = time.time()
    with Pool(12) as pool: R = pool.map(one, [(k, kind, seed, noise) for k in range(N)], chunksize=2)
    R = np.array(R, float); name = os.path.expanduser(f'~/ceres/out/dry-{kind}-{N}-s{seed}-n{noise}{"-" + WRONG if WRONG else ""}.tsv')
    with open(name, 'w') as f:
        f.write('k\ttries\ta\te\ti\ta_fit\te_fit\tchi2\trivals\tsettled\terr7\terr31\tp_sky\treach\tp_six\tcircle_radius\tcircle_err7\n')
        for r in R: f.write('\t'.join(f'{z:.5g}' for z in r) + '\n')
    e7 = R[:, 10]; ok = ~np.isnan(e7); n = ok.sum(); q = lambda v, p: float(np.nanpercentile(v, p))
    print(f'{N} made-up planets, kind {kind}, seed {seed}, noise {noise}{", the fit reading the table wrongly: " + WRONG if WRONG else ""}; {n} fitted; draws for each planet kept: {R[:, 1].mean():.1f}; {time.time() - t:.0f} s')
    if kind == 'any': print(f'the planets: half-axis {q(R[:, 2], 5):.2f} to {q(R[:, 2], 95):.2f} (middle {q(R[:, 2], 50):.2f}), eccentricity middle {q(R[:, 3], 50):.3f}, tilt middle {q(R[:, 4], 50):.1f} (5th to 95th in 100)')
    # for the kind "like" these are not printed: they would be a rough orbit of the real planet reckoned from its printed path (the checker's finding M5)
    print(f'least squares, 7 Dec: distance from the true place, degrees: middle {q(e7, 50):.3f}; 80th in 100 {q(e7, 80):.3f}; 90th {q(e7, 90):.3f}; 95th {q(e7, 95):.3f}; worst {np.nanmax(e7):.2f}')
    for lim in (0.25, 0.5, 1.0, 2.0, 3.0, 5.0): print(f'   within {lim:4.2f} deg: {int((e7[ok] <= lim).sum())} of {n}')
    e31 = R[:, 11]; print(f'least squares, 31 Dec: middle {q(e31, 50):.3f}; 90th {q(e31, 90):.3f}')
    print(f"the fit's own region on 7 Dec (sky): true place inside the 95-in-100 region in {int((R[ok, 12] >= 0.05).sum())} of {n}; inside the 50-in-100 region in {int((R[ok, 12] >= 0.5).sum())}; reach of the cloud: middle {q(R[:, 13], 50):.2f} deg, 90th {q(R[:, 13], 90):.2f}")
    print(f"the fit's own region in all six numbers: truth inside 95 in 100 in {int((R[ok, 14] >= 0.05).sum())} of {n}; inside 50 in 100 in {int((R[ok, 14] >= 0.5).sum())}")
    print(f'chi-square on {len(O) * 2 - 2 - 6} degrees: middle {q(R[:, 7], 50):.1f}; fits with a rival ending: {int((R[ok, 8] > 0).sum())}; not settled: {int((R[ok, 9] == 0).sum())}')
    print(f'half-axis fitted less true: middle {q(R[:, 5] - R[:, 2], 50):+.3f}, 5th {q(R[:, 5] - R[:, 2], 5):+.3f}, 95th {q(R[:, 5] - R[:, 2], 95):+.3f}; eccentricity fitted less true: 5th {q(R[:, 6] - R[:, 3], 5):+.3f}, 95th {q(R[:, 6] - R[:, 3], 95):+.3f}')
    ec = R[:, 16]; print(f'best circle, 7 Dec: distance from the true place: middle {q(ec, 50):.2f}; 10th in 100 {q(ec, 10):.2f}; 90th {q(ec, 90):.2f}')
    for lim in (1.0, 3.0, 5.0, 10.0): print(f'   beyond {lim:4.1f} deg: {int((ec[ok] > lim).sum())} of {n}')
    print(f'   the circle nearer than the least-squares orbit: {int((ec[ok] < e7[ok]).sum())} of {n}')
