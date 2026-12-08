#!/usr/bin/env python3
# Made-up planets like the printed path, with what the first dry runs left out (asked for by the three fresh readers of the sheet's first draft):
# errors that DRIFT slowly, and a table whose places are NOT what the fit takes them for.        dry2.py N SEED SHAPE SIZE TABLE
#   SHAPE none | line | bow | wave | bowra | bowdec   (bowra: the bow in RA only; bowdec: in Dec only)   a slow error added to the independent ones (4.4 sec in RA on the sky, 1.5 in Dec): a straight line across the
#                                      arc, a bow (parabola), or one whole wave; SIZE = its swing from least to most in RA, seconds of arc; in Dec the
#                                      swing is SIZE times 1.5/4.4; each with a random sign, RA and Dec apart
#   TABLE apparent | mean | noab | nonut | geo how the made-up table is made: apparent places (as the fit takes them), or places freed of aberration and
#                                      nutation, or of aberration only, or of nutation only, or as seen from the Earth's centre. The fit always takes them as apparent.
# For each planet: the fit, its December distance, whether the true place lies in the fit's own region; and what the scoring would see of the
# table against the truth: the middle offsets, the scatter about them, and the swing of a parabola fitted to the offsets across the arc.
import os, sys, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A, fit as Fm, dry as D
from multiprocessing import Pool
O, CT, T0, T7 = D.O, D.CT, D.T0, D.T7; TT = np.array([c.t for c in CT]); XX = (TT - TT.mean()) / (TT.max() - TT.min())          # -0.5 .. +0.5 across the arc, about
XX = (TT - TT[0]) / (TT[-1] - TT[0]) - 0.5
UA = np.array([o['mark'] != '::' for o in O]); UD = np.array([not o['est'] for o in O])
def shape(name, x):
    if name == 'line': return x
    if name == 'bow': return 4 * x * x - 0.5          # from +0.5 at the ends to -0.5 in the middle
    if name == 'wave': return 0.5 * np.sin(2 * math.pi * x)
    return 0 * x
def swing(x, y, use):
    """least to most, over the arc, of the parabola that fits the offsets best"""
    c = np.polyfit(x[use], y[use], 2); g = np.linspace(-0.5, 0.5, 201); v = np.polyval(c, g); return float(v.max() - v.min())
def polyscatter(y, use, deg=5):
    x = XX; c = np.polyfit(x[use], y[use], deg); r = y - np.polyval(c, x); return math.sqrt((r[use] ** 2).sum() / (use.sum() - deg - 1))
def one(args):
    k, seed, shp, size, table = args; rng = np.random.default_rng([seed, k])
    while True:
        x1 = D.draw(rng)
        if x1 is not None and D.like(x1): break
    t1 = CT[0].t; r, v = A.kepler(tuple(x1[:3]), tuple(x1[3:]), T0 - t1); xt = np.array(r + v)
    base = 'bow' if shp in ('bowra', 'bowdec') else shp
    sa = rng.choice((-1, 1)) * size * shape(base, XX) * (0.0 if shp == 'bowdec' else 1.0); sd = rng.choice((-1, 1)) * size * (Fm.SDEC / Fm.SRA) * shape(base, XX) * (0.0 if shp == 'bowra' else 1.0); M = []; offa = []; offd = []
    if table == 'mean': Fm.MODEL.update(aberration=False, nutation=False)
    if table == 'noab': Fm.MODEL.update(aberration=False)
    if table == 'nonut': Fm.MODEL.update(nutation=False)
    CX = [Fm.Ctx(o['t'], topo=(table != 'geo')) for o in O]; Fm.MODEL.update(aberration=True, nutation=True)
    for i, (o, c, cx) in enumerate(zip(O, CT, CX)):
        a, d = Fm.apparent(xt, T0, cx); a0, d0 = Fm.apparent(xt, T0, c); ea = rng.standard_normal() * Fm.SRA + sa[i]; ed = rng.standard_normal() * Fm.SDEC + sd[i]
        ra = a + ea / 3600 / math.cos(math.radians(d)); de = d + ed / 3600; M.append(dict(t=o['t'], ra=ra, dec=de, use_ra=bool(UA[i]), use_dec=bool(UD[i])))
        offa.append(((ra - a0 + 180) % 360 - 180) * 3600 * math.cos(math.radians(de))); offd.append((de - d0) * 3600)
    offa = np.array(offa); offd = np.array(offd); ma, md = float(np.median(offa[UA])), float(np.median(offd[UD]))
    sca = math.sqrt(((offa[UA] - ma) ** 2).mean()); scd = math.sqrt(((offd[UD] - md) ** 2).mean())
    pa = polyscatter(np.array([m['ra'] for m in M]) * 3600 * np.cos(np.radians([m['dec'] for m in M])), UA); pd = polyscatter(np.array([m['dec'] for m in M]) * 3600, UD)
    at, dt = Fm.astrometric(xt, T0, T7); F = Fm.fit(M)
    if F is None: return [k] + [float('nan')] * 15
    af, df = Fm.astrometric(F['x'], F['t0'], T7); p, reach, lost = Fm.inside(F, T7, at, dt, n=300, seed=k)
    third = len(O) // 3; return [k, A.sep(at, dt, af, df), p, Fm.inside6(F, xt), F['chi2'], F['rivals'], int(F['ok']), ma, md, sca, scd, swing(XX, offa, UA), swing(XX, offd, UD), pa, pd, float(np.median(offa[:third]) - np.median(offa[-third:]))]
if __name__ == '__main__':
    N, seed, shp, size, table = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), sys.argv[5]; t = time.time()
    with Pool(12) as pool: R = pool.map(one, [(k, seed, shp, size, table) for k in range(N)], chunksize=2)
    R = np.array(R, float); ok = ~np.isnan(R[:, 1]); n = int(ok.sum()); R = R[ok]; q = lambda v, p: float(np.percentile(v, p))
    with open(os.path.expanduser(f'~/ceres/out/dry2-{N}-s{seed}-{shp}-{sys.argv[4]}-{table}.tsv'), 'w') as f:
        f.write('k\terr7\tp_sky\tp_six\tchi2\trivals\tsettled\tmid_ra\tmid_dec\tscatter_ra\tscatter_dec\tswing_ra\tswing_dec\tpoly_ra\tpoly_dec\tthirds_ra\n')
        for r in R: f.write('\t'.join(f'{z:.5g}' for z in r) + '\n')
    print(f'{N} made-up planets like the path, seed {seed}; slow error: {shp}, swing {size} sec in RA ({size * Fm.SDEC / Fm.SRA:.1f} in Dec); the table made as: {table}; {n} fitted; {time.time() - t:.0f} s')
    e = R[:, 1]; print(f'   7 Dec, distance from the true place: middle {q(e, 50):.3f}, 90th in 100 {q(e, 90):.3f}, worst {e.max():.2f}; within 0.25 deg: {int((e <= 0.25).sum())} of {n}; within 0.50: {int((e <= 0.5).sum())}; within 1.0: {int((e <= 1.0).sum())}')
    print(f'   true place inside the fit\'s own 95-in-100 region (sky): {int((R[:, 2] >= 0.05).sum())} of {n}; in all six numbers: {int((R[:, 3] >= 0.05).sum())}; chi-square middle {q(R[:, 4], 50):.1f}; rival endings {int((R[:, 5] > 0).sum())}; not settled {int((R[:, 6] == 0).sum())}')
    print(f'   the table against the truth: middle offset RA {q(R[:, 7], 5):+.1f} to {q(R[:, 7], 95):+.1f}, Dec {q(R[:, 8], 5):+.1f} to {q(R[:, 8], 95):+.1f} (5th to 95th in 100); both within 4 sec (the line E6 would hold): {int(((abs(R[:, 7]) <= 4) & (abs(R[:, 8]) <= 4)).sum())} of {n}; both within 8: {int(((abs(R[:, 7]) <= 8) & (abs(R[:, 8]) <= 8)).sum())}')
    print(f'   scatter about the middle offset: RA middle {q(R[:, 9], 50):.2f} (5th {q(R[:, 9], 5):.2f}, 95th {q(R[:, 9], 95):.2f}), Dec {q(R[:, 10], 50):.2f} ({q(R[:, 10], 5):.2f}, {q(R[:, 10], 95):.2f}); both between 0.7 and 1.5 times 4.4 and 1.5: {int(((R[:, 9] >= 0.7 * 4.4) & (R[:, 9] <= 1.5 * 4.4) & (R[:, 10] >= 0.7 * 1.5) & (R[:, 10] <= 1.5 * 1.5)).sum())} of {n}')
    print(f'   swing of the parabola through the offsets: RA middle {q(R[:, 11], 50):.1f}, 90th {q(R[:, 11], 90):.1f}, 95th {q(R[:, 11], 95):.1f}, 99th {q(R[:, 11], 99):.1f}; Dec middle {q(R[:, 12], 50):.1f}, 90th {q(R[:, 12], 90):.1f}, 95th {q(R[:, 12], 95):.1f}, 99th {q(R[:, 12], 99):.1f}')
    print(f'      RA swing at most 8.0 and Dec swing at most 2.7 (the line E5 would hold): {int(((R[:, 11] <= 8.0) & (R[:, 12] <= 2.7)).sum())} of {n}')
    print(f'   RA offsets, first third of the rows less the last third: middle {q(R[:, 15], 50):+.1f} (5th {q(R[:, 15], 5):+.1f}, 95th {q(R[:, 15], 95):+.1f})')
    print(f'   the smooth-curve figure (fifth degree, no orbit) on these rows: RA middle {q(R[:, 13], 50):.2f} (5th {q(R[:, 13], 5):.2f}, 95th {q(R[:, 13], 95):.2f}), Dec {q(R[:, 14], 50):.2f} ({q(R[:, 14], 5):.2f}, {q(R[:, 14], 95):.2f}); the errors put in were 4.40 and 1.50')
