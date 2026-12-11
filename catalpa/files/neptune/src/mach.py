# mach.py: the machinery of the Neptune study.
# A "setting" is a schedule of watching (dates and errors), a truth (the bodies that really pull) and a theory
# (the same without the unseen planet). For every trial orbit of an unseen planet the pull on Uranus's longitude
# is one vector; Uranus's own four in-plane corrections are projected out; the trial's mass is then one division.
import numpy as np, os, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

# The watch, as Adams reduced it (his memoir of 1846, sections 6 and 52): eight early sightings and 21 "normal errors
# of the Tables", one for every three years from 1780 to 1840. Each is put at the middle of its printed year.
# Flamsteed's sighting of 1690 he left out as unsafe; Le Verrier used it; it is a variant here.
EARLY = np.array([1712, 1715, 1750, 1753, 1756, 1764, 1769, 1771]) + 0.5
MODERN = np.arange(1780, 1841, 3) + 0.5            # 21 places
RICH = np.arange(1781.5, 1846.0, 1.0)              # a richer watch, for a variant: 65 yearly places
SIG_A, SIG_M = 7.0, 1.5                            # arcsec: an early sighting; a three-year place
T_PRED, T_EPOCH = 1847.0, 1800.0
WATCH_LO, WATCH_HI = 1779.0, 1842.0                # the years the 21 three-year groups cover
GMN = GMALL[9]                                     # one Neptune mass, the unit of a trial's mass
HTRIAL = 32.0                                      # step (days) for trial orbits
# slots of the noise vector: 0 Flamsteed's 1690; 1-8 the early sightings; 9-29 the 21 places; 30-94 the yearly places
NSLOT = 95

def schedule(shift=0.0, kind='adams'):
    """Dates, errors, and the slots of the noise vector each date takes."""
    if kind == 'adams':
        yrs = np.concatenate([EARLY, MODERN]); sig = np.r_[np.full(8, SIG_A), np.full(21, SIG_M)]; slots = np.arange(1, 30)
    elif kind == 'f1690':
        yrs = np.concatenate([[1690.5], EARLY, MODERN]); sig = np.r_[np.full(9, SIG_A), np.full(21, SIG_M)]; slots = np.arange(0, 30)
    elif kind == 'modern':
        yrs = MODERN.copy(); sig = np.full(21, SIG_M); slots = np.arange(9, 30)
    elif kind == 'rich':
        yrs = np.concatenate([[1690.5], EARLY, RICH]); sig = np.r_[np.full(9, SIG_A), np.full(65, SIG_M)]; slots = np.r_[np.arange(0, 9), np.arange(30, 95)]
    else:
        raise ValueError(kind)
    return yrs + shift, sig, T_PRED + shift, T_EPOCH + shift, slots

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
    return run(gm, st, t0, times, trials, 'lon', HTRIAL)

def pulls(gm4, st4, t0, times, tpred, G, m0=1.0, procs=16):
    """For each row (a, e, varpi, lam) of G: Uranus's longitude with the trial planet (mass m0 Neptunes) less
    without it, per Neptune mass, at the times (radians); and the trial planet's own longitude at tpred."""
    mu = gm4[0] + m0 * GMN
    stt = kepler_state(mu, G[:, 0], G[:, 1], G[:, 2], G[:, 3], t0, t0)
    trials = np.column_stack([np.full(len(G), m0 * GMN), stt])
    alltimes = np.concatenate([times, [tpred]])
    none = run(gm4, st4, t0, alltimes, DUMMY, 'lon', HTRIAL)[0]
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
            lo.append(run(gm4, s, t0, times, DUMMY, 'lon', HTRIAL)[0][:, 0])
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
        th = run(gm4, st4, self.t0, self.times, DUMMY, 'lon', HTRIAL)[0][:, 0]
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

def make_setting(shift=0.0, kind='adams', sigscale=1.0):
    """A setting in the truth system: the schedule moved by shift years. The epoch of the trial orbits and the day
    predicted for move with it."""
    yrs, sig, tp, te, slots = schedule(shift, kind)
    gm, S = truth_states(np.concatenate([yrs, [te, tp]]))
    s = Setting(yrs, sig * sigscale, tp, te, gm[:4], S[-2][:4], hlon(S[:-2], 3))
    s.slots = slots
    s.true_pred = float(hlon(S[-1], 4) % (2 * np.pi))
    s.truth_x = np.concatenate([plane_elements(gm[0], gm[4], S[-2][0], S[-2][4]), [gm[4] / GMN]])
    return s
real_setting = make_setting

def angdiff(a, b):                  # degrees, in [-180, 180)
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
    _lib.integrate(4, _ptr(s._gm), _ptr(s._st), s.t0, len(s._tt), _ptr(s._tt), _ptr(dummy), HTRIAL, 3, 0, _ptr(s._out))
    s._th = s._out[:-1, 0].copy()

def model(s, a, e, varpi, lam, m):
    """Exact: Uranus's longitude with a planet of these elements at the epoch and mass m (Neptunes) less without,
    in sigma units and with Uranus's own corrections taken out; and the planet's longitude at the day predicted for."""
    mu = s.gm4[0] + m * GMN
    stt = kepler_state(mu, np.array([a]), np.array([e]), np.array([varpi]), np.array([lam]), s.t0, s.t0)[0]
    tr = np.ascontiguousarray(np.concatenate([[m * GMN], stt]), float)
    _lib.integrate(4, _ptr(s._gm), _ptr(s._st), s.t0, len(s._tt), _ptr(s._tt), _ptr(tr), HTRIAL, 3, 0, _ptr(s._out))
    d = (s._out[:-1, 0] - s._th + np.pi) % (2 * np.pi) - np.pi
    return s.proj(s.w * d * AS), float(s._out[-1, 1] % (2 * np.pi))

FAMILIES = {      # name: (a_lo, a_hi, e_hi); a_lo == a_hi fixes the distance; e_hi == 0 makes the orbit a circle
    'lv36':   (36.15, 36.15, 0.20),     # the distance of Le Verrier's own orbit, the shape free
    'ad37':   (37.25, 37.25, 0.20),     # the distance of Adams's second orbit, the shape free
    'lv':     (35.0, 38.0, 0.20),       # Le Verrier's range for the distance
    'w36c':   (36.15, 36.15, 0.0),      # a circle at Le Verrier's distance
    'bode':   (38.8, 38.8, 0.0),        # a circle at Bode's distance
    'truec':  (30.07, 30.07, 0.0),      # a circle at the true distance
    'truee':  (30.07, 30.07, 0.20),     # the true distance, the shape free
    'truer':  (28.5, 31.5, 0.20),       # a range as wide as Le Verrier's about the true distance
    'free':   (28.5, 60.0, 0.20),       # no belief about the distance (nearest approach to the Sun 22.8 au at the least)
}
NSTART = {'w36c': 12, 'bode': 12, 'truec': 12}      # circles: every sector; the others: the six best sectors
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
    x[0] = min(max(x[0], alo), ahi); x[1] = min(max(x[1], 0.02 if free[1] else 0.0), ehi); x[4] = min(max(x[4], 1e-3), MMAX - 1e-3)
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
    return float(2 * r.cost), y, model(s, *y)[1], int(r.nfev), int(r.status)

def family_mask(G, fam):
    alo, ahi, ehi = FAMILIES[fam]
    return (G[:, 0] >= alo - 1e-9) & (G[:, 0] <= ahi + 1e-9) & (G[:, 1] <= ehi + 1e-9)

def search(s, v, fam, K=None):
    """The estimate for one data vector v (sigma units, Uranus's own corrections out): the grid's best trial in each
    30-degree sector of predicted longitude; the K best of those (by the grid's gain) refined exactly; the lowest
    chi-square kept. K=None takes the family's number (NSTART, else 6); K=12 refines every sector.
    Returns dict(chi2, x, pred, chi0, nstart, nfev, status)."""
    if K is None: K = NSTART.get(fam, 6)
    py = s.p @ v; m = py / s.pp; gain = py * py / s.pp
    ok = (m > 0) & (m < MMAX) & family_mask(s.G, fam)
    gain = np.where(ok, gain, -1.0)
    sector = (np.degrees(s.pred) // 30).astype(int) % 12
    champs = []
    for k in range(12):
        j = np.where(sector == k)[0]
        if len(j) == 0: continue
        i = j[np.argmax(gain[j])]
        if gain[i] > 0: champs.append((gain[i], i))
    champs.sort(reverse=True)
    best = None; c0 = float(v @ v)
    starts = [np.concatenate([s.G[i], [m[i]]]) for _, i in champs[:K]]
    for x0 in starts:
        c, x, pred, nfev, status = polish(s, v, x0, fam)
        if best is None or c < best[0]: best = (c, x, pred, nfev, status)
    if best is None: raise RuntimeError('no trial of positive mass in the family')
    return dict(chi2=best[0], x=best[1], pred=best[2], chi0=c0, nstart=len(starts), nfev=best[3], status=best[4])

def data_vector(s, z):
    """The data of a setting with the noise draw z (a vector of NSLOT standard normal numbers; None for none)."""
    return s.yt if z is None else s.yt + s.proj(z[s.slots])

def rescale(s, k):
    """The same setting with every error k times as large (the grid's pulls need not be reckoned again)."""
    if not hasattr(s, '_w0'): s._w0, s._yt0, s._p0, s._pp0 = s.w.copy(), s.yt.copy(), s.p.copy(), s.pp.copy()
    s.w = s._w0 / k; s.yt = s._yt0 / k; s.p = s._p0 / k; s.pp = s._pp0 / (k * k)

def std_grid():
    a_list = [28.5, 29.25, 30.07, 30.75, 31.5, 33, 35, 36.15, 37.25, 38, 38.8, 40, 42, 44, 48, 52, 56, 60]
    return grid(a_list, [0, 0.05, 0.10, 0.15, 0.20], 12, 120)
