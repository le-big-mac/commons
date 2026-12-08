#!/usr/bin/env python3
# AFTERWARDS, second look: the figures of the checker's report on the scoring (after/check-self-12.md) made again by my own programs, before I use them.
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/ceres/src')); sys.argv = sys.argv[:1]
import numpy as np, astro as A, obs, fit as Fm, elem
B = os.path.expanduser('~/ceres/'); TD = B + 'lit/jpl-ceres/'
def body(fn): t = open(TD + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
O = obs.load()
for o in O: o['use_ra'] = (o['mark'] != '::'); o['use_dec'] = (not o['est'])
PAL = body('palermo.txt'); GEO = body('geocentre.txt'); G = {w[0]: (float(w[3]), float(w[4])) for w in GEO}; at, dt = G['1801-Dec-07 18:00']; T7 = A.jd(1801, 12, 7, 18.0)
tra = np.array([float(w[6]) for w in PAL]); tde = np.array([float(w[7]) for w in PAL]); ra = np.array([o['ra'] for o in O]); de = np.array([o['dec'] for o in O]); cd = np.cos(np.radians(de))
ea = ((ra - tra + 180) % 360 - 180) * 3600 * cd; ed = (de - tde) * 3600; UA = np.array([o['use_ra'] for o in O]); UD = np.array([o['use_dec'] for o in O]); tt = np.array([o['t'] for o in O]); XX = (tt - tt[0]) / (tt[-1] - tt[0]) - 0.5
def bend(y, use): c = np.polyfit(XX[use], y[use], 2); return c[0] / 4.0, c          # the ends of the parabola above its middle (as the made-up bows were planted)
def refit(ea2, ed2):
    M = [dict(t=o['t'], ra=a + x / 3600 / c, dec=d + y / 3600, use_ra=bool(p), use_dec=bool(q)) for o, a, d, x, y, c, p, q in zip(O, tra, tde, ea2, ed2, cd, UA, UD)]
    F = Fm.fit(M); af, df = Fm.astrometric(F['x'], F['t0'], T7); return A.sep(at, dt, af, df), F
b, c = bend(ed, UD); ba, _ = bend(ea, UA); rest = ed - np.polyval(c, XX); print(f'1. the bend of the declinations\' errors, ends above the middle: {b:+.2f} sec (the right ascensions\' {ba:+.2f}); the slope across the arc {c[1]:+.2f}; scatter of the declinations about their parabola {math.sqrt((rest[UD] ** 2).sum() / (UD.sum() - 3)):.2f} sec (rms {math.sqrt((rest[UD] ** 2).mean()):.2f})')
d0, F0 = refit(ea, ed); bow = 4 * XX * XX - 0.5; dp, _ = refit(ea, ed + bow); dm, _ = refit(ea, ed - bow)
def place(F): return Fm.astrometric(F['x'], F['t0'], T7)
_, Fp = refit(ea, ed + bow); _, Fm_ = refit(ea, ed - bow); a0, dd0 = place(F0); ap, ddp = place(Fp); am, ddm = place(Fm_)
print(f'2. one second of bow added to the declinations moves the fit\'s December place by {A.sep(a0, dd0, ap, ddp):.3f} deg; one second taken off, by {A.sep(a0, dd0, am, ddm):.3f}; {b:.2f} sec times the mean of those: {b * (A.sep(a0, dd0, ap, ddp) + A.sep(a0, dd0, am, ddm)) / 2:.2f} deg (the fit is {d0:.3f} off)')
dbend, _ = refit(ea, ed - b * bow); print(f'3. the bend alone taken out of the declinations, their slope left in: {dbend:.3f} deg from the truth')
low = ed.copy(); idx = [i for i, o in enumerate(O) if o['date'] in ('1801-02-02', '1801-02-05', '1801-02-08')]; between = [i for i, o in enumerate(O) if '1801-01-10' <= o['date'] <= '1801-02-01' and UD[i]]
low[idx] -= (np.median(ed[idx]) - np.median(ed[between])); print(f'   the declinations of 2, 5 and 8 February lowered by the {np.median(ed[idx]) - np.median(ed[between]):.1f} sec they stand above the rows between: {refit(ea, low)[0]:.3f}')
print(f'   the declinations that enter from 10 January to 1 February: {len(between)} rows, errors {ed[between].min():+.1f} to {ed[between].max():+.1f}')
rng = np.random.default_rng(5); n = 200000
for sig in (1.5, 1.8, 2.43):
    E = rng.standard_normal((n, int(UD.sum()))) * sig; Xd = np.vander(XX[UD], 3); coef = np.linalg.lstsq(Xd, E.T, rcond=None)[0]; bb = np.abs(coef[0] / 4.0)
    print(f'4. errors of {sig} sec with no run, {n} drawings at the 19 instants: a bend of {abs(b):.2f} sec or more, either way, in {int((bb >= abs(b)).sum()) / n * 10000:.0f} of 10,000; the bend\'s middle size {np.median(bb):.2f}')
# Gauss's ellipse against the rows
g = elem.load(B + 'data/gauss-elements.tsv'); xg = np.array(elem.state_from_print(g, F0['t0'])); P = Fm.Problem(O); rg = P.raw(xg); gd = np.array([r[1] for r in rg]); ga = np.array([r[0] for r in rg])
bg, cg = bend(gd, UD); print(f'5. the printed rows less Gauss\'s ellipse (my program, JPL\'s Earth): middle RA {np.median(ga[UA]):+.1f}, Dec {np.median(gd[UD]):+.1f} sec; the declinations bend {bg:+.2f} against his ellipse, {b:+.2f} against the truth: his ellipse took up {b - bg:.2f} of it; times {(A.sep(a0, dd0, ap, ddp) + A.sep(a0, dd0, am, ddm)) / 2:.3f} deg a second: {(b - bg) * (A.sep(a0, dd0, ap, ddp) + A.sep(a0, dd0, am, ddm)) / 2:.2f} deg (his ellipse is 0.254 off)')
dates = [o['date'] for o in O]
def three(ds):
    Q = [dict(O[dates.index(d)]) for d in ds]
    for q in Q: q['use_ra'] = q['use_dec'] = True
    F = Fm.fit(Q); a, d = Fm.astrometric(F['x'], F['t0'], T7); i = [dates.index(z) for z in ds]; line = ed[i[0]] + (ed[i[2]] - ed[i[0]]) * (XX[i[1]] - XX[i[0]]) / (XX[i[2]] - XX[i[0]]); return A.sep(at, dt, a, d), ed[i[1]] - line
for ds in (('1801-01-02', '1801-01-22', '1801-02-11'), ('1801-01-01', '1801-01-21', '1801-02-11'), ('1801-01-01', '1801-01-23', '1801-02-11'), ('1801-01-04', '1801-01-22', '1801-02-11'), ('1801-01-02', '1801-01-21', '1801-02-08')):
    dd, off = three(ds); print(f'6. an ellipse through {", ".join(z[5:] for z in ds)}: {dd:.3f} deg off; the middle row\'s declination error lies {off:+.1f} sec from the line through the outer two')
# the table less the truth taken four ways
xt = np.array([float(z) for z in body('vectors.txt')[0][2:8]]); t0 = float(body('vectors.txt')[0][0]); third = len(O) // 3
for label, model in (('apparent', {}), ('freed of nutation', dict(nutation=False)), ('freed of aberration', dict(aberration=False)), ('freed of both', dict(aberration=False, nutation=False))):
    Fm.MODEL.update(model); C = [Fm.Ctx(o['t']) for o in O]; Fm.MODEL.update(aberration=True, nutation=True); C0 = [Fm.Ctx(o['t']) for o in O]
    da = []; dd_ = []
    for o, c_, c0, a_true, d_true in zip(O, C, C0, tra, tde):
        a1, d1 = Fm.apparent(xt, t0, c_); a2, d2 = Fm.apparent(xt, t0, c0); da.append(((o['ra'] - (a_true + a1 - a2) + 180) % 360 - 180) * 3600 * math.cos(math.radians(o['dec']))); dd_.append((o['dec'] - (d_true + d1 - d2)) * 3600)
    da = np.array(da); dd_ = np.array(dd_); ca = np.polyfit(XX[UA], da[UA], 2); cdd = np.polyfit(XX[UD], dd_[UD], 2); g_ = np.linspace(-0.5, 0.5, 201); va = np.polyval(ca, g_); vd = np.polyval(cdd, g_)
    print(f'7. the table\'s places taken as {label}: middle RA {np.median(da[UA]):+.1f}, Dec {np.median(dd_[UD]):+.1f}; parabola\'s swing RA {va.max() - va.min():.1f}, Dec {vd.max() - vd.min():.1f}; Dec bend {cdd[0] / 4:+.2f}; first third less last third, RA {np.median(da[:third]) - np.median(da[-third:]):+.1f}')
# what a constant in the reductions would do to the declinations along this arc
z = np.radians(A.PALERMO[0] - tde); R = 58.3 * np.tan(z); print(f'8. refraction at the meridian: {R[0]:.1f} sec at the first row, {R[-1]:.1f} at the last; a tenth of it: {R[0] / 10:+.1f} and {R[-1] / 10:+.1f}; left out altogether it bends the declinations by {bend(-R, UD)[0]:+.2f} sec')
Cg = [Fm.Ctx(o['t'], topo=False) for o in O]; Ct = [Fm.Ctx(o['t']) for o in O]; par = np.array([(Fm.apparent(xt, t0, cg)[1] - Fm.apparent(xt, t0, ct)[1]) * 3600 for cg, ct in zip(Cg, Ct)]); print(f'   the planet\'s parallax taken off (the place as from the Earth\'s centre): {par[0]:+.1f} sec at the first row, {par[-1]:+.1f} at the last; bend {bend(par, UD)[0]:+.2f}')
Fm.MODEL.update(nutation=False); Cn = [Fm.Ctx(o['t']) for o in O]; Fm.MODEL.update(nutation=True); nd = np.array([(Fm.apparent(xt, t0, cn)[1] - Fm.apparent(xt, t0, ct)[1]) * 3600 for cn, ct in zip(Cn, Ct)]); print(f'   nutation left out: the declinations move by {nd[0]:+.1f} to {nd[-1]:+.1f} sec; bend {bend(nd, UD)[0]:+.2f}')
# Gauss's printed place for 7 December against JPL at his instant
rows = [(A.jd(int(w[0][:4]), {'Dec': 12}[w[0][5:8]], int(w[0][9:11]), 18.0), float(w[3]), float(w[4])) for w in GEO if w[0].startswith('1801-Dec-0')][4:9]          # 5 to 9 December, 18 h
ts = np.array([r[0] for r in rows]); t_g = A.jd(1801, 12, 7, 24.0 - g['meridian'] / 15.0); ja = float(np.polyval(np.polyfit(ts - t_g, [r[1] for r in rows], 3), 0.0)); jd_ = float(np.polyval(np.polyfit(ts - t_g, [r[2] for r in rows], 3), 0.0))
v = A.rx(A.EPS0, (math.cos(math.radians(jd_)) * math.cos(math.radians(ja)), math.cos(math.radians(jd_)) * math.sin(math.radians(ja)), math.sin(math.radians(jd_)))); e_ = elem.j2date(t_g + A.DELTA_T, v); lon = math.degrees(math.atan2(e_[1], e_[0])) % 360; lat = math.degrees(math.asin(e_[2]))
gl = 5 * 30 + 24 + 7 / 60; gb = 10 + 12 / 60; sep_ = A.sep(lon, lat, gl, gb); ag, dg = Fm.astrometric(xg, F0['t0'], t_g)
print(f'9. Gauss\'s printed place for 7 December (5 signs 24 deg 7 min; +10 deg 12 min; midnight at Palermo = {(t_g - A.jd(1801, 12, 7)) * 24:.2f} h UT): JPL then, on the ecliptic and equinox of the date, longitude {lon:.3f}, latitude {lat:+.3f}; his print less JPL {((gl - lon) * 60):+.1f} min in longitude, {(gb - lat) * 60:+.1f} in latitude: {sep_:.3f} deg; his elements at that instant by my program: {A.sep(ag, dg, ja, jd_):.4f} deg from JPL')
a = 10 ** g['loga']; nsid = math.degrees(A.K / a ** 1.5) * 3600; e = g['e']
def eqcentre(M):          # true anomaly less mean anomaly, by Kepler's equation
    E = M
    for _ in range(50): E = E - (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    return 2 * math.atan2(math.sqrt(1 + e) * math.sin(E / 2), math.sqrt(1 - e) * math.cos(E / 2)) - M
eqc = math.degrees(max(eqcentre(math.radians(k / 100.0)) for k in range(0, 18000))); print(f'10. the print\'s own derived figures: from its logarithm of the half-axis the daily motion is {nsid:.3f} sec, {nsid + elem.PRECESSION_DAILY:.3f} with a day\'s precession (printed 770.914); from its eccentricity the greatest equation of the centre is {int(eqc)} deg {int((eqc % 1) * 60)} min {((eqc * 60) % 1) * 60:.0f} sec, found as the greatest value of the true anomaly less the mean (printed 9 deg 27 min 41 sec; my first formula for it was wrong and gave 9 deg 26 min 45 sec; the checker has 44 sec)')
