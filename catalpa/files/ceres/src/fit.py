#!/usr/bin/env python3
# An orbit about the Sun from places on the sky, by least squares.
#   fit(O)            six free numbers (position and velocity at the middle of the arc): the orbit that leaves the least weighted squares
#   fit_circle(O)     four free numbers: the best circle
#   cloud(...)        orbits drawn from the fit's own uncertainty, for the region it claims at a later date
#   astrometric(...)  where an orbit puts the body at a later instant, from the Earth's centre, on the equator of J2000 (light time only)
# An observation is a dict: t (Julian day, UT), ra, dec (degrees, apparent, true equator of date, from Palermo), and optionally
# use_ra, use_dec (False leaves that coordinate out), sra, sdec (its weight as a scatter in seconds of arc).
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A
SRA, SDEC = 4.4, 1.5          # scatter of Piazzi's places about a smooth curve (smooth.py), seconds of arc: RA on the sky, Dec
MODEL = dict(aberration=True, nutation=True)          # what a printed place is taken to hold; switched off only to try a wrong reading of the table (dry.py, the variants)
def matrix(t, nut=True):
    """ecliptic of J2000 -> true equator and equinox of date (rows of the turning); nut False: the mean equator and equinox of date"""
    cols = [(A.nutate(t, A.precess(t, A.ecl2equ(e))) if nut else A.precess(t, A.ecl2equ(e))) for e in ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))]
    return tuple(tuple(cols[j][i] for j in range(3)) for i in range(3))
def mul(M, v): return (M[0][0] * v[0] + M[0][1] * v[1] + M[0][2] * v[2], M[1][0] * v[0] + M[1][1] * v[1] + M[1][2] * v[2], M[2][0] * v[0] + M[2][1] * v[1] + M[2][2] * v[2])
def tmul(M, v): return (M[0][0] * v[0] + M[1][0] * v[1] + M[2][0] * v[2], M[0][1] * v[0] + M[1][1] * v[1] + M[2][1] * v[2], M[0][2] * v[0] + M[1][2] * v[1] + M[2][2] * v[2])
class Ctx:
    """what does not depend on the orbit, for one instant"""
    def __init__(self, t_ut, topo=True, site=A.PALERMO):
        self.t = t_ut + A.DELTA_T; self.E, Ev = A.earth(self.t); self.Ev = Ev; self.M = matrix(self.t, MODEL['nutation']); ve = mul(self.M, Ev); self.ve = tuple(x / A.C_AUD * (1.0 if MODEL['aberration'] else 0.0) for x in ve)
        self.o = A.observer(t_ut, site) if topo else (0.0, 0.0, 0.0)
def geo(x, t0, c):
    """the body's place from the Earth's centre at the instant of c, light time allowed for; ecliptic of J2000, AU"""
    r, v = A.kepler(tuple(x[:3]), tuple(x[3:]), c.t - t0); E = c.E; g = (r[0] - E[0], r[1] - E[1], r[2] - E[2]); tau = math.sqrt(g[0] ** 2 + g[1] ** 2 + g[2] ** 2) / A.C_AUD
    g = (g[0] - v[0] * tau, g[1] - v[1] * tau, g[2] - v[2] * tau); tau = math.sqrt(g[0] ** 2 + g[1] ** 2 + g[2] ** 2) / A.C_AUD
    return (r[0] - v[0] * tau - E[0], r[1] - v[1] * tau - E[1], r[2] - v[2] * tau - E[2])
def apparent(x, t0, c):
    """right ascension and declination (degrees) as observed: true equator of date, aberration, from the observer's place"""
    ge = mul(c.M, geo(x, t0, c)); ge = (ge[0] - c.o[0], ge[1] - c.o[1], ge[2] - c.o[2]); d = math.sqrt(ge[0] ** 2 + ge[1] ** 2 + ge[2] ** 2)
    u = (ge[0] / d + c.ve[0], ge[1] / d + c.ve[1], ge[2] / d + c.ve[2]); return math.degrees(math.atan2(u[1], u[0])) % 360, math.degrees(math.atan2(u[2], math.hypot(u[0], u[1])))
def astrometric(x, t0, t_ut):
    """right ascension and declination (degrees) from the Earth's centre on the equator of J2000, light time only"""
    return A.radec(A.ecl2equ(geo(x, t0, Ctx(t_ut, topo=False))))
class Problem:
    def __init__(self, O, topo=True):
        self.O = O; self.C = [Ctx(o['t'], topo=topo) for o in O]; self.t0 = sum(c.t for c in self.C) / len(self.C)
        self.w = []
        for o in O: self.w.append((1.0 / o.get('sra', SRA) if o.get('use_ra', True) else 0.0, 1.0 / o.get('sdec', SDEC) if o.get('use_dec', True) else 0.0))
        self.n = sum(1 for a, b in self.w for z in (a, b) if z > 0)
    def raw(self, x):
        """what is left over, seconds of arc (RA on the sky, Dec), observed less reckoned, for every row whether used or not"""
        out = []
        for o, c in zip(self.O, self.C):
            ra, de = apparent(x, self.t0, c); out.append((((o['ra'] - ra + 180) % 360 - 180) * 3600 * math.cos(math.radians(o['dec'])), (o['dec'] - de) * 3600))
        return out
    def res(self, x):
        try: r = self.raw(x)
        except (ValueError, ZeroDivisionError, OverflowError): return None
        return np.array([z * wz for (a, b), (wa, wb) in zip(r, self.w) for z, wz in ((a, wa), (b, wb)) if wz > 0])
def lm(fun, x0, steps, iters=80):
    """Levenberg and Marquardt's way down to the least sum of squares; returns the place, the sum, the slopes there and whether it settled"""
    # SETTLED: within 80 rounds an accepted step gained less than a billionth of the sum and moved each number by less than the step its slope is taken over,
    # or no downhill step was found up to the largest damping. Not settled: the 80 rounds ran out, or a trial orbit could not be reckoned.
    x = np.array(x0, float); r = fun(x)
    if r is None: return x, float('inf'), None, False
    c = float(r @ r); lam = 1e-3; ok = False; J = None
    for it in range(iters):
        J = np.empty((len(r), len(x)))
        for k in range(len(x)):
            d = np.zeros(len(x)); d[k] = steps[k]; rp, rm = fun(x + d), fun(x - d)
            if rp is None or rm is None: return x, c, None, False
            J[:, k] = (rp - rm) / (2 * steps[k])
        H = J.T @ J; g = J.T @ r; moved = False
        while lam < 1e14:
            try: dx = np.linalg.solve(H + lam * np.diag(np.diag(H)), -g)
            except np.linalg.LinAlgError: lam *= 10; continue
            rn = fun(x + dx); cn = float(rn @ rn) if rn is not None else float('inf')
            if cn <= c:
                small = (c - cn) <= 1e-9 * max(c, 1e-12) and all(abs(dx[k]) < 1e-2 * steps[k] * 100 for k in range(len(x)))
                x = x + dx; r = rn; c = cn; lam = max(lam / 10, 1e-12); moved = True
                if small: ok = True
                break
            lam *= 10
        if not moved or ok: ok = ok or not moved; break
    return x, c, J, ok
STEPS6 = (1e-6, 1e-6, 1e-6, 1e-8, 1e-8, 1e-8)
def attributable(P):
    """direction and its daily change at the middle of the arc, from cubics through the observed places; ecliptic of J2000 (aberration and the observer's place neglected: a start only)"""
    t = np.array([c.t for c in P.C]); x = t - P.t0; ua = np.array([w[0] > 0 for w in P.w]); ud = np.array([w[1] > 0 for w in P.w])
    ra = np.unwrap(np.radians([o['ra'] for o in P.O])); de = np.radians([o['dec'] for o in P.O]); deg = min(3, ua.sum() - 1, ud.sum() - 1)
    ca = np.polyfit(x[ua], ra[ua], deg); cd = np.polyfit(x[ud], np.array(de)[ud], deg); M = matrix(P.t0)
    def u(dt): a, d = np.polyval(ca, dt), np.polyval(cd, dt); return np.array(tmul(M, (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))))
    return u(0.0), (u(0.5) - u(-0.5))
def starts(P, nrho=24, nrd=21, bands=6):
    """a grid over the body's distance from the Earth (0.3 to 6 AU) and its rate at the middle of the arc; the distances are cut into six bands and the
    best bound orbit of each band is a place to start from, so that an ending far from the best one is not missed"""
    u, ud = attributable(P); E, Ev = A.earth(P.t0); E = np.array(E); Ev = np.array(Ev); rhos = np.exp(np.linspace(math.log(0.3), math.log(6.0), nrho)); out = []
    for b in range(bands):
        best = None
        for rho in rhos[b * nrho // bands:(b + 1) * nrho // bands]:
            for rd in np.linspace(-0.02, 0.02, nrd):
                r = E + rho * u; v = Ev + rd * u + rho * ud
                if 2 / math.sqrt(r @ r) - (v @ v) / A.GM <= 0: continue
                x = np.concatenate([r, v]); rr = P.res(x)
                if rr is not None and (best is None or float(rr @ rr) < best[0]): best = (float(rr @ rr), x)
        if best is not None: out.append(best[1])
    return out
def fit(O, topo=True, P=None, x0=None):
    """the least-squares orbit. Returns a dict: x (state at t0, ecliptic of J2000), t0 (TT), chi2, dof, cov (for unit weight scaled by chi2/dof), others (how many distinct endings the starts reached)"""
    P = P or Problem(O, topo=topo); ends = []
    for s in ([x0] if x0 is not None else starts(P)):
        x, c, J, ok = lm(P.res, s, STEPS6)
        if J is not None: ends.append((c, x, J, ok))
    if not ends: return None
    ends.sort(key=lambda z: z[0]); c, x, J, ok = ends[0]; dof = max(P.n - 6, 1)          # with six figures and six free numbers nothing is left over: the scale is then taken as 1
    try: cov0 = np.linalg.inv(J.T @ J)
    except np.linalg.LinAlgError: cov0 = np.linalg.pinv(J.T @ J)
    # a RIVAL ENDING: another start's ending that lies more than 0.001 AU from the best one at the middle of the arc and whose sum of squares is
    # within 9 times the scale (the best sum over its degrees of freedom, and at least 1) of the best sum
    others = []
    for c2, x2, _, ok2 in ends[1:]:
        if np.linalg.norm((x2 - x)[:3]) > 1e-3 and c2 < c + 9.0 * max(1.0, c / dof) and not any(np.linalg.norm((x2 - o[1])[:3]) <= 1e-3 for o in others): others.append((c2, x2, ok2))
    return dict(x=x, t0=P.t0, chi2=c, dof=P.n - 6, cov=cov0 * max(c / dof, 1e-30), cov0=cov0, ok=ok, rivals=len(others), others=others, nstarts=len(ends), P=P)
# ---- the best circle
def circ_state(p):
    """p = radius (AU), heliocentric longitude and latitude at t0 (radians), heading of the motion (radians from due east along the ecliptic)"""
    a, L, B, psi = p; rh = np.array([math.cos(B) * math.cos(L), math.cos(B) * math.sin(L), math.sin(B)]); e = np.array([-math.sin(L), math.cos(L), 0.0]); n = np.cross(rh, e)
    v = A.K / math.sqrt(a) * (math.cos(psi) * e + math.sin(psi) * n); return np.concatenate([a * rh, v])
def fit_circle(O, topo=True, P=None):
    P = P or Problem(O, topo=topo); u, ud = attributable(P); E = np.array(A.earth(P.t0)[0]); cand = []
    for a in np.linspace(1.6, 4.5, 59):
        b = float(E @ u); q = b * b - (float(E @ E) - a * a)
        if q <= 0: continue
        rho = -b + math.sqrt(q)
        if rho <= 0: continue
        r = E + rho * u; L = math.atan2(r[1], r[0]); B = math.asin(r[2] / a)
        for psi in np.radians(np.arange(-40, 41, 4.0)):
            p = np.array([a, L, B, psi]); rr = P.res(circ_state(p))
            if rr is not None: cand.append((float(rr @ rr), p))
    ends = []; tops = []
    for lo, hi in ((1.6, 2.2), (2.2, 2.8), (2.8, 3.5), (3.5, 4.6)):          # the best start of each of four bands of radius
        band = [z for z in cand if lo <= z[1][0] < hi]
        if band: tops.append(min(band, key=lambda z: z[0]))
    for c0, p0 in tops:
        p, c, J, ok = lm(lambda q: P.res(circ_state(q)) if q[0] > 0.3 else None, p0, (1e-6, 1e-7, 1e-7, 1e-6))
        if J is not None: ends.append((c, p, ok))
    if not ends: return None
    ends.sort(key=lambda z: z[0]); c, p, ok = ends[0]; dof = max(P.n - 4, 1); others = []
    for c2, p2, ok2 in ends[1:]:          # a rival circle: its radius differs by more than 0.01 AU and its sum of squares is within 9 times the scale of the best
        if abs(p2[0] - p[0]) > 1e-2 and c2 < c + 9.0 * max(1.0, c / dof) and not any(abs(p2[0] - o[1][0]) <= 1e-2 for o in others): others.append((c2, p2, ok2))
    return dict(p=p, x=circ_state(p), t0=P.t0, chi2=c, dof=P.n - 4, ok=ok, rivals=len(others), others=others, P=P)
# ---- the region the fit itself claims at a later instant
def cloud(F, t_ut, n=400, seed=1):
    """n orbits drawn from the fit's uncertainty (Gaussian in the six numbers, the scale itself uncertain: Student's t), each carried to the instant t_ut: their places (degrees, J2000, from the Earth's centre)"""
    rng = np.random.default_rng(seed); w, V = np.linalg.eigh(F['cov']); Lm = V * np.sqrt(np.clip(w, 0, None)); c = Ctx(t_ut, topo=False); out = []
    dof = max(F['dof'], 1); sc = np.sqrt(dof / rng.chisquare(dof, n))          # the matrix is scaled by a sum of squares on dof degrees: each drawn orbit's departure is widened by that scale's own uncertainty
    for z, k in zip(rng.standard_normal((n, 6)), sc):
        x = F['x'] + (Lm @ z) * k
        try: out.append(A.radec(A.ecl2equ(geo(x, F['t0'], c))))
        except (ValueError, ZeroDivisionError, OverflowError): out.append((float('nan'), float('nan')))
    return np.array(out)
def plane(ra, de, ra0, de0):
    """small-angle offsets (degrees) east and north of (ra0, de0), by the gnomonic projection"""
    a, d, a0, d0 = np.radians(ra), np.radians(de), math.radians(ra0), math.radians(de0); cc = np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(a - a0)
    return np.degrees(np.cos(d) * np.sin(a - a0) / cc), np.degrees((np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(a - a0)) / cc)
def inside(F, t_ut, ra_true, de_true, n=400, seed=1):
    """the share of the cloud that lies farther out than the true place, by the cloud's own spread about the fit's place (two numbers on the sky);
    0.05 or more = the true place is inside the region that holds 95 in 100. Also the cloud's reach: the distance from the fit's place inside
    which 95 in 100 of the cloud lie (degrees)."""
    ra0, de0 = astrometric(F['x'], F['t0'], t_ut); cl = cloud(F, t_ut, n, seed); good = ~np.isnan(cl[:, 0]); cl = cl[good]; x, y = plane(cl[:, 0], cl[:, 1], ra0, de0)
    S = np.cov(np.vstack([x, y])); Si = np.linalg.pinv(S); d2 = np.einsum('ij,jk,ik->i', np.vstack([x, y]).T, Si, np.vstack([x, y]).T)
    xt, yt = plane(np.array([ra_true]), np.array([de_true]), ra0, de0); v = np.array([xt[0], yt[0]]); dt = float(v @ Si @ v)
    return float((d2 >= dt).mean()), float(np.percentile(np.hypot(x, y), 95)), int((~good).sum())
def inside6(F, x_true):
    """the truth's distance from the fit in all six numbers at once, as a chance: the share of a chi-square of six that lies beyond it (scaled as F of 6 and dof)"""
    d = np.array(x_true) - F['x']; q = float(d @ np.linalg.pinv(F['cov']) @ d) / 6.0
    # the F distribution's upper tail by numbers drawn: plain and good to a hundredth
    rng = np.random.default_rng(7); f = (rng.chisquare(6, 200000) / 6.0) / (rng.chisquare(F['dof'], 200000) / F['dof']); return float((f >= q).mean())
