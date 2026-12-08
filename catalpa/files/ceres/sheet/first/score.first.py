#!/usr/bin/env python3
# The scoring.     score.py real            Piazzi's table, the truth from lit/jpl-ceres (fetched only after the lock)
#                  score.py vesta SEED      the whole chain tried on a body that is not the one in question: Vesta's true apparent places from
#                                           Palermo at Piazzi's instants (JPL), with made-up errors of Piazzi's size, fitted, carried to December
#                                           and scored against JPL's Vesta. No line of the sheet is about Vesta.
# Lines of the sheet (the program prints HELD or FAILED for each):
#   E1  the least-squares orbit puts the planet, on 7 December 1801 at 18 h UT, within 0.50 deg of where it was      E1b  within 0.25 deg
#   E2  the best circle puts it more than 3 deg away
#   E3  the true place lies inside the region that the fit itself claims to hold 95 in 100
#   E4  Gauss's printed elements, through my program, put it within 1 deg                                             E4b  my orbit is nearer than his
#   E5  Piazzi's places against the truth scatter, about their middle offset, between 0.7 and 1.5 times 4.4 sec (RA on the sky) and 1.5 sec (Dec)
#   E6  the middle offsets are within 8 sec in both coordinates
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A, obs, fit as Fm, elem
mode = sys.argv[1]; B = os.path.expanduser('~/ceres/'); TD = B + ('lit/jpl-ceres/' if mode == 'real' else 'lit/jpl-vesta/')
MON = dict(Jan=1, Feb=2, Mar=3, Apr=4, May=5, Jun=6, Jul=7, Aug=8, Sep=9, Oct=10, Nov=11, Dec=12)
def body(fn): t = open(TD + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
O = obs.load()
for o in O: o['use_ra'] = (o['mark'] != '::'); o['use_dec'] = (not o['est'])
PAL = body('palermo.txt'); assert len(PAL) == len(O) and all(abs(float(w[1]) - o['t']) < 2e-6 for w, o in zip(PAL, O)), 'the truth file is not at the rows\' instants'
if mode == 'vesta':
    rng = np.random.default_rng(int(sys.argv[2]))
    for o, w in zip(O, PAL):
        o['dec'] = float(w[7]) + rng.standard_normal() * Fm.SDEC / 3600; o['ra'] = float(w[6]) + rng.standard_normal() * Fm.SRA / 3600 / math.cos(math.radians(o['dec']))
    print(f'TRIAL on Vesta, made-up errors, seed {sys.argv[2]}')
else: print(open(TD + 'fetched.time').read().strip(), '(the truth)')
GEO = {}
for w in body('geocentre.txt'):
    y, m, d = w[0].split()[0].split('-'); GEO[(int(y), MON[m], int(d))] = (float(w[3]), float(w[4]))
def truth(y, m, d): return GEO[(y, m, d)]
def verdict(name, ok, text): print(f'{name:4s} {"HELD  " if ok else "FAILED"} {text}')
D7 = (1801, 12, 7); T7 = A.jd(*D7, 18.0)
def dist(x, t0, day): a, d = Fm.astrometric(x, t0, A.jd(*day, 18.0)); return A.sep(a, d, *truth(*day)), a, d
# ---- the least-squares orbit
F = Fm.fit(O); P = F['P']; el = A.elements(tuple(F['x'][:3]), tuple(F['x'][3:]))
print(f"\nleast squares: {P.n} figures (RA and Dec of {len(O)} rows, less those left out), 6 free numbers; chi-square {F['chi2']:.1f} on {F['dof']} degrees; settled {F['ok']}; rival endings {F['rivals']}")
print(f'   its ellipse (ecliptic of J2000): half-axis {el[0]:.4f} AU, eccentricity {el[1]:.4f}, tilt {el[2]:.3f}, node {el[3]:.3f}, perihelion {((el[3] + el[4]) % 360):.3f} deg (longitude), period {el[5]:.3f} years')
raw = P.raw(F['x']); ra_r = np.array([r[0] for r in raw]); de_r = np.array([r[1] for r in raw]); ua = np.array([o['use_ra'] for o in O]); ud = np.array([o['use_dec'] for o in O])
print(f'   left over, observed less reckoned (sec): RA on the sky rms {math.sqrt((ra_r[ua] ** 2).mean()):.2f}, Dec rms {math.sqrt((de_r[ud] ** 2).mean()):.2f}; row by row ("x" = left out of the fit):')
for o, a, d, p, q in zip(O, ra_r, de_r, ua, ud): print(f"      {o['date']}  {a:+7.1f}{' ' if p else 'x'} {d:+7.1f}{' ' if q else 'x'}  {o['mark']}")
d7, a7, de7 = dist(F['x'], F['t0'], D7); at, dt = truth(*D7)
print(f'\n7 December 1801, 18 h UT, from the Earth\'s centre (J2000): the truth {at:.4f} {dt:+.4f}; least squares {a7:.4f} {de7:+.4f}; apart {d7:.3f} deg')
for day in ((1801, 12, 31), (1802, 1, 1)): print(f'   {day[0]}-{day[1]:02d}-{day[2]:02d}: apart {dist(F["x"], F["t0"], day)[0]:.3f} deg')
verdict('E1', d7 <= 0.50, f'least squares within 0.50 deg on 7 Dec: {d7:.3f}'); verdict('E1b', d7 <= 0.25, f'within 0.25 deg: {d7:.3f}')
dp = B + 'out/dry-like-400-s2-n1.tsv'; e400 = [float(l.split('\t')[10]) for l in open(dp).read().strip().split('\n')[1:]]
print(f'   printed with no line: of the {len(e400)} made-up planets like the printed path (Gaussian errors), {sum(1 for z in e400 if z > d7)} lay farther from their true place than this')
# ---- the best circle
Cc = Fm.fit_circle(O, P=P); dc, ac, dcc = dist(Cc['x'], Cc['t0'], D7)
print(f"\nbest circle: radius {Cc['p'][0]:.4f} AU, tilt {A.elements(tuple(Cc['x'][:3]), tuple(Cc['x'][3:]))[2]:.2f} deg; chi-square {Cc['chi2']:.0f} on {Cc['dof']}; settled {Cc['ok']}; 7 Dec at {ac:.3f} {dcc:+.3f}: apart {dc:.2f} deg")
verdict('E2', dc > 3.0, f'the circle more than 3 deg away: {dc:.2f}')
# ---- the fit's own region
p, reach, lost = Fm.inside(F, T7, at, dt, n=2000, seed=1)
print(f'\nthe fit\'s own region on 7 Dec: 2,000 orbits drawn from its uncertainty; 95 in 100 of them lie within {reach:.3f} deg of its place; share of them farther out than the truth (by their own spread): {p:.3f}; lost {lost}')
verdict('E3', p >= 0.05, f'the true place inside the 95-in-100 region (share beyond it {p:.3f}, to be 0.05 or more)')
V = body('vectors.txt')[0]; xt = np.array([float(z) for z in V[2:8]]); assert abs(float(V[0]) - F['t0']) < 2e-6, (V[0], F['t0']); et = A.elements(tuple(xt[:3]), tuple(xt[3:]))
print(f'   printed with no line: the true ellipse at the middle of the arc (JPL): half-axis {et[0]:.4f}, eccentricity {et[1]:.4f}, tilt {et[2]:.3f}, node {et[3]:.3f}, perihelion {((et[3] + et[4]) % 360):.3f}; in all six numbers at once the truth has the chance {Fm.inside6(F, xt):.3f} (0.05 or more = inside 95 in 100)')
# ---- Gauss's printed elements
gp = B + 'data/gauss-elements.tsv'; G = None
if mode == 'real' and os.path.exists(gp):
    g = elem.load(gp); t0g = F['t0']; G = np.array(elem.state(g['a'], g['e'], g['inc'], g['node'], g['peri'], g['L0'], g['epoch'], g['equinox'], t0g)); dg, ag, deg_ = dist(G, t0g, D7)
    print(f"\nGauss's printed elements (data/gauss-elements.tsv): half-axis {g['a']:.4f}, eccentricity {g['e']:.4f}, tilt {g['inc']:.3f}; 7 Dec at {ag:.3f} {deg_:+.3f}: apart {dg:.3f} deg")
    verdict('E4', dg <= 1.0, f"Gauss's elements within 1 deg: {dg:.3f}"); verdict('E4b', d7 < dg, f'my orbit nearer than his: {d7:.3f} against {dg:.3f}')
    rg = P.raw(G); print(f'   his ellipse against Piazzi\'s rows (sec): RA on the sky rms {math.sqrt((np.array([r[0] for r in rg])[ua] ** 2).mean()):.1f}, Dec rms {math.sqrt((np.array([r[1] for r in rg])[ud] ** 2).mean()):.1f}')
elif mode == 'real': print('\nE4, E4b: no file of Gauss\'s elements yet')
# ---- Piazzi's rows against the truth
jr = np.array([((o['ra'] - float(w[6]) + 180) % 360 - 180) * 3600 * math.cos(math.radians(o['dec'])) for o, w in zip(O, PAL)]); jd_ = np.array([(o['dec'] - float(w[7])) * 3600 for o, w in zip(O, PAL)])
ma, md = float(np.median(jr[ua])), float(np.median(jd_[ud])); sa = math.sqrt(((jr[ua] - ma) ** 2).mean()); sd = math.sqrt(((jd_[ud] - md) ** 2).mean())
print(f'\nthe rows against the truth (JPL\'s apparent place from Palermo at each instant; printed less true, sec): middle offset RA on the sky {ma:+.1f}, Dec {md:+.1f}; scatter about it {sa:.2f} and {sd:.2f}')
for o, a, d, p_, q_ in zip(O, jr, jd_, ua, ud): print(f"      {o['date']}  {a:+7.1f}{' ' if p_ else 'x'} {d:+7.1f}{' ' if q_ else 'x'}  {o['mark']}")
third = len(O) // 3; print(f'   first third less last third of the rows: RA {np.median(jr[:third]) - np.median(jr[-third:]):+.1f}, Dec {np.median(jd_[:third]) - np.median(jd_[-third:]):+.1f}')
verdict('E5', 0.7 * Fm.SRA <= sa <= 1.5 * Fm.SRA and 0.7 * Fm.SDEC <= sd <= 1.5 * Fm.SDEC, f'scatter between 0.7 and 1.5 times {Fm.SRA} and {Fm.SDEC}: {sa:.2f} ({sa / Fm.SRA:.2f} times), {sd:.2f} ({sd / Fm.SDEC:.2f} times)')
verdict('E6', abs(ma) <= 8 and abs(md) <= 8, f'middle offsets within 8 sec: {ma:+.1f}, {md:+.1f}')
# ---- other ways of taking the table, printed with no line
print('\nother ways of taking the table (7 Dec, apart from the truth, deg; no line of the sheet):')
def variant(name, change=None, model=None, topo=True, rows=None):
    O2 = [dict(o) for o in (O if rows is None else [O[k] for k in rows])]
    if change: change(O2)
    if model: Fm.MODEL.update(model)
    try: F2 = Fm.fit(O2, topo=topo)
    finally: Fm.MODEL.update(aberration=True, nutation=True)
    if F2 is None: print(f'   {name}: no fit'); return
    e2 = A.elements(tuple(F2['x'][:3]), tuple(F2['x'][3:])); print(f"   {name}: {dist(F2['x'], F2['t0'], D7)[0]:.3f}   (half-axis {e2[0]:.4f}, eccentricity {e2[1]:.4f}; chi-square {F2['chi2']:.1f} on {F2['dof']})")
def allin(Q):
    for o in Q: o['use_ra'] = o['use_dec'] = True
def colon(Q):
    for o in Q: o['use_ra'] = o['mark'] == ''
def j13(Q):
    for o in Q:
        if o['date'] == '1801-01-13': o['use_ra'] = False
def equal(Q):
    for o in Q: o['sra'] = o['sdec'] = 1.0
variant('nothing left out', allin); variant('the RA marked ":" left out as well', colon); variant('the RA of 13 January left out as well', j13); variant('equal weights for RA and Dec', equal)
variant('the places read as freed of aberration and nutation', model=dict(aberration=False, nutation=False)); variant('the observer put at the Earth\'s centre', topo=False)
dates = [o['date'] for o in O]; three = [dates.index(d) for d in ('1801-01-02', '1801-01-22', '1801-02-11')]
variant('three rows only (2 Jan, 22 Jan, 11 Feb), an ellipse through them', allin, rows=three)
half = len(O) // 2; variant(f'the first {half} rows only', rows=list(range(half))); variant(f'the last {len(O) - half} rows only', rows=list(range(half, len(O))))
# ---- the track, for a picture
with open(B + f'out/track-{mode}.tsv', 'w') as f:
    f.write('date\ttrue_ra\ttrue_dec\tls_ra\tls_dec\tls_apart\tcircle_ra\tcircle_dec\tcircle_apart' + ('\tgauss_ra\tgauss_dec\tgauss_apart' if G is not None else '') + '\n')
    for day in sorted(GEO):
        if day < (1801, 2, 12) or day > (1802, 1, 10): continue          # the Earth's table ends on 15 January 1802
        r = [f'{day[0]}-{day[1]:02d}-{day[2]:02d}', *truth(*day)]
        for x, t0 in ((F['x'], F['t0']), (Cc['x'], Cc['t0'])) + (((G, F['t0']),) if G is not None else ()): dd, a, d = dist(x, t0, day); r += [a, d, dd]
        f.write('\t'.join(z if isinstance(z, str) else f'{z:.5f}' for z in r) + '\n')
print(f'\ntrack written: out/track-{mode}.tsv')
