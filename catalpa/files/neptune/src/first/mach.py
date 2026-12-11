# mach.py: the machinery of the Neptune study.
# A "setting" is a schedule of watching (dates and errors), a truth (the bodies that really pull) and a theory
# (the same without the unseen planet). For every trial orbit of an unseen planet the pull on Uranus's longitude
# is one vector; Uranus's own four in-plane corrections are projected out; the trial's mass is then one division.
import numpy as np, os, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

ANCIENT = np.array([1690.98, 1712.25, 1715.18, 1750.75, 1753.92, 1756.73, 1764.04, 1769.0, 1771.98])
MODERN = np.arange(1781.5, 1846.0, 1.0)            # 65 yearly places, mid 1781 to mid 1845
SIG_A, SIG_M = 6.0, 1.5                            # arcsec
T_PRED, T_EPOCH = 1847.0, 1800.0
GMN = GMALL[9]                                     # one Neptune mass, the unit of a trial's mass

def schedule(shift=0.0, anc=True):
    yrs = np.concatenate([ANCIENT, MODERN]) if anc else MODERN.copy()
    sig = np.concatenate([np.full(len(ANCIENT), SIG_A), np.full(len(MODERN), SIG_M)]) if anc else np.full(len(MODERN), SIG_M)
    return yrs + shift, sig, T_PRED + shift, T_EPOCH + shift

TRUTH = None                        # (gm, states at J2000) of Sun*, Jupiter, Saturn, Uranus and the fifth body
def set_truth_real():
    global TRUTH; TRUTH = base_j2000(True)
def set_truth_planted(a, e, varpi_deg, lam_deg, mass):
    """The real Sun*, Jupiter, Saturn and Uranus at J2000 with the real Neptune taken away and a planet of my own making
    in its place (elements at J2000 in the ecliptic plane, mean longitude lam; mass in Neptunes; a mass of 1e-9 is no planet)."""
    global TRUTH
    gm, st = base_j2000(True)
    gm = gm.copy(); st = st.copy(); gm[4] = mass * GMN
    st[4] = st[0] + kepler_state(gm[0] + gm[4], np.array([a]), np.array([e]), np.array([np.radians(varpi_deg)]), np.array([np.radians(lam_deg)]), J2000, J2000)[0]
    TRUTH = (gm, st)
def truth_states(years):
    """The truth system from J2000: states of Sun*, Jupiter, Saturn, Uranus and the fifth body at the years."""
    if TRUTH is None: set_truth_real()
    gm, st = TRUTH
    a = run(gm, st, J2000, jd(years), DUMMY, 'state', 8.0)[0]
    return gm, a[:, :5, :]

def hlon(states, i):                # heliocentric longitude of body i (radians), states (..., nbody, 6)
    return np.arctan2(states[..., i, 1] - states[..., 0, 1], states[..., i, 0] - states[..., 0, 0])

def grid(a_list, e_list, n_varpi, n_lam):
    rows = []
    lam = np.arange(n_lam) * 2 * np.pi / n_lam
    for a in a_list:
        for e in e_list:
            vps = [0.0] if e == 0 else np.arange(n_varpi) * 2 * np.pi / n_varpi
            for vp in vps:
                for l in lam:
                    rows.append((a, e, vp, l))
    return np.array(rows)

def _chunk(args):
    gm, st, t0, times, trials = args
    return run(gm, st, t0, times, trials, 'lon', 16.0)

def pulls(gm4, st4, t0, times, tpred, G, m0=1.0, procs=16):
    """For each row (a, e, varpi, lam) of G: Uranus's longitude with the trial planet (mass m0 Neptunes) less
    without it, per Neptune mass, at the times (radians); and the trial planet's own longitude at tpred."""
    mu = gm4[0] + m0 * GMN
    stt = kepler_state(mu, G[:, 0], G[:, 1], G[:, 2], G[:, 3], t0, t0)
    trials = np.column_stack([np.full(len(G), m0 * GMN), stt])
    alltimes = np.concatenate([times, [tpred]])
    none = run(gm4, st4, t0, alltimes, DUMMY, 'lon', 16.0)[0]
    n = max(1, min(procs, len(G) // 200 + 1))
    parts = np.array_split(trials, n * 4)
    jobs = [(gm4, st4, t0, alltimes, p) for p in parts if len(p)]
    if n > 1:
        with Pool(n) as pool:
            res = pool.map(_chunk, jobs)
    else:
        res = [_chunk(j) for j in jobs]
    r = np.concatenate(res, 0)
    d = r[:, :-1, 0] - none[None, :-1, 0]
    d = (d + np.pi) % (2 * np.pi) - np.pi
    return d / m0, r[:, -1, 1] % (2 * np.pi)

def own_partials(gm4, st4, t0, times):
    """Uranus's longitude at the times for small changes of its own x, y, vx, vy at t0 (four columns, per unit)."""
    cols = []
    for k, step in ((0, 1e-6), (1, 1e-6), (3, 1e-9), (4, 1e-9)):
        lo = []
        for sgn in (+1, -1):
            s = st4.copy(); s[3, k] += sgn * step
            lo.append(run(gm4, s, t0, times, DUMMY, 'lon', 16.0)[0][:, 0])
        d = (lo[0] - lo[1] + np.pi) % (2 * np.pi) - np.pi
        cols.append(d / 2)                        # per one step
    return np.column_stack(cols)

class Setting:
    """yrs, sig: the schedule; gm4, st4: Sun*, Jupiter, Saturn, Uranus at the epoch (the theory); ytrue: Uranus's
    true longitude at the dates less the theory's (radians)."""
    def __init__(self, yrs, sig, tpred, tepoch, gm4, st4, lon_true):
        self.yrs, self.sig, self.tpred, self.t0 = yrs, sig, jd(tpred), jd(tepoch)
        self.gm4, self.st4 = gm4, st4
        self.times = jd(yrs)
        th = run(gm4, st4, self.t0, self.times, DUMMY, 'lon', 16.0)[0][:, 0]
        self.y = ((lon_true - th + np.pi) % (2 * np.pi) - np.pi) * AS         # arcsec
        self.w = 1.0 / sig
        JU = own_partials(gm4, st4, self.t0, self.times) * AS
        self.Q, _ = np.linalg.qr(self.w[:, None] * JU)
        self.yt = self.proj(self.w * self.y)
    def proj(self, v):               # take out what Uranus's own corrections can absorb
        return v - self.Q @ (self.Q.T @ v) if v.ndim == 1 else v - (v @ self.Q) @ self.Q.T
    def load(self, G, procs=16):
        P, pred = pulls(self.gm4, self.st4, self.t0, self.times, self.tpred, G, procs=procs)
        self.G, self.pred = G, pred
        self.p = self.proj((P * AS) * self.w[None, :])       # (ntrial, nobs), in sigma units per Neptune mass
        self.pp = (self.p ** 2).sum(1)
    def fit(self, z=None, sel=None, mmax=None):
        """z: a noise vector in sigma units (None: no noise). sel: a mask over the trials. Returns the index of the
        best trial of positive mass, its mass, chi-square with it and chi-square with no planet."""
        v = self.yt if z is None else self.yt + self.proj(z)
        py = self.p @ v
        m = py / self.pp
        gain = py * py / self.pp
        ok = m > 0
        if mmax is not None: ok &= m < mmax
        if sel is not None: ok &= sel
        gain = np.where(ok, gain, -1.0)
        i = int(np.argmax(gain))
        c0 = float(v @ v)
        return i, float(m[i]), c0 - float(gain[i]), c0

def plane_elements(gm0, gmp, sun, body):
    """a, e, longitude of perihelion and MEAN longitude of a body about the Sun*, its motion flattened into the ecliptic."""
    r = (body[:3] - sun[:3]).copy(); v = (body[3:] - sun[3:]).copy(); r[2] = 0; v[2] = 0
    mu = gm0 + gmp; rr = np.linalg.norm(r); a = 1 / (2 / rr - v @ v / mu)
    h = r[0] * v[1] - r[1] * v[0]
    ex = v[1] * h / mu - r[0] / rr; ey = -v[0] * h / mu - r[1] / rr
    e = np.hypot(ex, ey); vp = np.arctan2(ey, ex)
    f = np.arctan2(r[1], r[0]) - vp
    E = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(f / 2), np.sqrt(1 + e) * np.cos(f / 2))
    M = E - e * np.sin(E)
    return np.array([a, e, vp, vp + M])

def make_setting(shift=0.0, anc=True, sigscale=1.0):
    """A setting in the truth system: the schedule moved by shift years."""
    yrs, sig, tp, te = schedule(shift, anc)
    gm, S = truth_states(np.concatenate([yrs, [te, tp]]))
    s = Setting(yrs, sig * sigscale, tp, te, gm[:4], S[-2][:4], hlon(S[:-2], 3))
    s.true_pred = float(hlon(S[-1], 4) % (2 * np.pi))
    s.truth_x = np.concatenate([plane_elements(gm[0], gm[4], S[-2][0], S[-2][4]), [gm[4] / GMN]])
    return s
real_setting = make_setting

def planted_setting(a, e, varpi_deg, lam_deg, mass, shift=0.0, anc=True):
    """The real Sun*, Jupiter, Saturn and Uranus at the epoch, the real Neptune taken away, and a planet of my own
    making put in (elements at the epoch, mass in Neptunes)."""
    yrs, sig, tp, te = schedule(shift, anc)
    gm, S = truth_states(np.array([te]))
    gm4, st4 = gm[:4], S[0][:4]
    mu = gm4[0] + mass * GMN
    ps = kepler_state(mu, a, e, np.radians(varpi_deg), np.radians(lam_deg), jd(te), jd(te))
    alltimes = np.concatenate([jd(yrs), [jd(tp)]])
    r = run(gm4, st4, jd(te), alltimes, np.concatenate([[mass * GMN], ps]), 'lon', 8.0)[0]
    s = Setting(yrs, sig, tp, te, gm4, st4, r[:-1, 0])
    s.true_pred = float(r[-1, 1] % (2 * np.pi))
    return s

def angdiff(a, b):                  # degrees, in (-180, 180]
    return (np.degrees(a - b) + 180.0) % 360.0 - 180.0

# ---- exact refinement, in this process, through the library ----
import ctypes
from scipy.optimize import least_squares
_lib = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'libnb.so'))
_dp = ctypes.POINTER(ctypes.c_double)
_lib.integrate.argtypes = [ctypes.c_int, _dp, _dp, ctypes.c_double, ctypes.c_int, _dp, _dp, ctypes.c_double, ctypes.c_int, ctypes.c_int, _dp]
_lib.integrate.restype = None

def _ptr(a): return a.ctypes.data_as(_dp)

def prepare(s):
    """Arrays the library needs, kept on the setting."""
    s._gm = np.ascontiguousarray(s.gm4, float); s._st = np.ascontiguousarray(s.st4, float).ravel()
    s._tt = np.ascontiguousarray(np.concatenate([s.times, [s.tpred]]), float)
    s._out = np.zeros((len(s._tt), 2))
    dummy = np.ascontiguousarray(DUMMY, float)
    _lib.integrate(4, _ptr(s._gm), _ptr(s._st), s.t0, len(s._tt), _ptr(s._tt), _ptr(dummy), 16.0, 3, 0, _ptr(s._out))
    s._th = s._out[:-1, 0].copy()

def model(s, a, e, varpi, lam, m):
    """Exact: Uranus's longitude with a planet of these elements at the epoch and mass m (Neptunes) less without,
    in sigma units and with Uranus's own corrections taken out; and the planet's longitude at the day predicted for."""
    mu = s.gm4[0] + m * GMN
    stt = kepler_state(mu, np.array([a]), np.array([e]), np.array([varpi]), np.array([lam]), s.t0, s.t0)[0]
    tr = np.ascontiguousarray(np.concatenate([[m * GMN], stt]), float)
    _lib.integrate(4, _ptr(s._gm), _ptr(s._st), s.t0, len(s._tt), _ptr(s._tt), _ptr(tr), 16.0, 3, 0, _ptr(s._out))
    d = (s._out[:-1, 0] - s._th + np.pi) % (2 * np.pi) - np.pi
    return s.proj(s.w * d * AS), float(s._out[-1, 1] % (2 * np.pi))

FAMILIES = {      # name: (a_lo, a_hi, e_hi); a_lo == a_hi fixes the distance; e_hi == 0 makes the orbit a circle
    'bode':   (38.8, 38.8, 0.0),
    'lv':     (35.0, 38.0, 0.20),
    'free':   (27.0, 60.0, 0.15),      # nearest approach to the Sun 22.95 au at the least: clear of Uranus (20.1)
    'truec':  (30.07, 30.07, 0.0),
    'truee':  (30.07, 30.07, 0.20),
}
MMAX = 60.0

def polish(s, v, x0, fam):
    """Least squares from the start x0 = (a, e, varpi, lam, m) inside the family's bounds. v: the data vector (sigma
    units, Uranus's own corrections out). Returns (chi2, x, predicted longitude)."""
    alo, ahi, ehi = FAMILIES[fam]
    free = [alo < ahi, ehi > 0, ehi > 0, True, True]
    lb = np.array([alo, 0.0, -np.inf, -np.inf, 0.0]); ub = np.array([ahi, max(ehi, 1e-9), np.inf, np.inf, MMAX])
    x = np.array(x0, float)
    if not free[0]: x[0] = alo
    if not free[1]: x[1] = 0.0; x[2] = 0.0
    x[0] = min(max(x[0], alo), ahi); x[1] = min(max(x[1], 0.0), ehi); x[4] = min(max(x[4], 1e-3), MMAX - 1e-3)
    idx = [i for i in range(5) if free[i]]
    def full(p):
        y = x.copy(); y[idx] = p; return y
    def fun(p):
        y = full(p); return v - model(s, *y)[0]
    p0 = x[idx]
    p0 = np.minimum(np.maximum(p0, lb[idx] + 1e-9), ub[idx] - 1e-9)
    sc = np.array([1.0, 0.05, 0.5, 0.05, 1.0])[idx]
    r = least_squares(fun, p0, bounds=(lb[idx], ub[idx]), x_scale=sc, method='trf', xtol=1e-9, ftol=1e-9, gtol=1e-9, max_nfev=200,
                      diff_step=1e-5)
    y = full(r.x)
    return float(2 * r.cost), y, model(s, *y)[1]

def family_mask(G, fam):
    alo, ahi, ehi = FAMILIES[fam]
    return (G[:, 0] >= alo - 1e-9) & (G[:, 0] <= ahi + 1e-9) & (G[:, 1] <= ehi + 1e-9)

def search(s, z, fam, K=4, extra_starts=()):
    """The estimate for one noise draw z (sigma units; None for none): the grid's best trial in each 30-degree sector
    of predicted longitude, the K best of those refined exactly, the lowest chi-square kept.
    Returns dict(chi2, x, pred, chi0, grid_pred, starts)."""
    v = s.yt if z is None else s.yt + s.proj(z)
    py = s.p @ v; m = py / s.pp; gain = py * py / s.pp
    ok = (m > 0) & (m < MMAX) & family_mask(s.G, fam)
    gain = np.where(ok, gain, -1.0)
    sector = (np.degrees(s.pred) // 30).astype(int)
    champs = []
    for k in range(12):
        j = np.where(sector == k)[0]
        if len(j) == 0: continue
        i = j[np.argmax(gain[j])]
        if gain[i] > 0: champs.append((gain[i], i))
    champs.sort(reverse=True)
    best = None; c0 = float(v @ v)
    starts = [np.concatenate([s.G[i], [m[i]]]) for _, i in champs[:K]] + [np.array(x) for x in extra_starts]
    for x0 in starts:
        c, x, pred = polish(s, v, x0, fam)
        if best is None or c < best[0]: best = (c, x, pred)
    gi = champs[0][1] if champs else None
    return dict(chi2=best[0] if best else c0, x=best[1] if best else None, pred=best[2] if best else np.nan, chi0=c0,
                grid_pred=float(s.pred[gi]) if gi is not None else np.nan, nstart=len(starts))

def std_grid():
    a_list = [27, 28.5, 30.07, 32, 34, 35, 36, 37, 38, 38.8, 40, 42, 44, 48, 52, 56, 60]
    return grid(a_list, [0, 0.05, 0.10, 0.15, 0.20], 12, 120)
