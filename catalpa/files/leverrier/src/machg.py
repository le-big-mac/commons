# machg.py: the Neptune study's estimator (mach.py, as sealed on 11 December 2026 and not changed here) made to work
# with longitudes SEEN FROM THE EARTH. Le Verrier's equations of condition are in geocentric longitude, at oppositions
# and quadratures, so a change of Uranus's place about the Sun shows through its longitude AND its distance.
#
# How: the integrator's copy nbg.c takes, for each time, the Earth's place (x, y) about the Sun and gives Uranus's
# longitude as seen from there; for a time with no Earth's place on record it is given (0, 0), and the longitude is the
# one about the Sun, as in nb.c. This module puts its own caller and its own exact model in place of mach.py's, so
# that every routine of mach.py (the grid of pulls, Uranus's own partials, the search, the refinement) runs on
# geocentric longitudes without a line of it changed. With no Earth on record everything is mach.py's own, bit for
# bit (t_machg.py tries that).
import numpy as np, os, sys, subprocess, tempfile, ctypes
sys.path.insert(0, os.path.expanduser('~/neptune/src'))
import mach
from mach import *
HERE = os.path.dirname(os.path.abspath(__file__))
NBG = os.path.join(HERE, 'nbg'); WORKG = os.path.expanduser('~/leverrier/work'); os.makedirs(WORKG, exist_ok=True)
EARTH = {}                                    # Julian day rounded to 1e-5 -> (x, y) of the Earth about the Sun (au, ecliptic of J2000)
def set_earth(jds, xy):
    for t, (x, y) in zip(np.atleast_1d(jds), xy): EARTH[round(float(t), 5)] = (float(x), float(y))
def clear_earth(): EARTH.clear()
def earth_of(times):
    return np.array([EARTH.get(round(float(t), 5), (0.0, 0.0)) for t in np.atleast_1d(times)], float).reshape(-1, 2)

def run_g(gm, st, t0, times, trials, mode='lon', h=8.0, iu=3):
    """As lib.run, through nbg: mode 'lon' gives the watched planet's longitude as seen from the Earth's place on record
    for each time (from the Sun where none is on record) and the extra body's longitude about the Sun."""
    times = np.atleast_1d(np.asarray(times, float)); trials = np.atleast_2d(np.asarray(trials, float))
    fd, bpath = tempfile.mkstemp(dir=WORKG, suffix='.base'); os.close(fd)
    fd, tpath = tempfile.mkstemp(dir=WORKG, suffix='.times'); os.close(fd)
    with open(bpath, 'w') as f:
        f.write('%.9f\n' % t0)
        for g, s in zip(gm, st): f.write(' '.join('%.17e' % x for x in [g, *s]) + '\n')
    np.savetxt(tpath, np.column_stack([times, earth_of(times)]), fmt=['%.9f', '%.17e', '%.17e'])
    inp = '\n'.join(' '.join('%.17e' % x for x in tr) for tr in trials) + '\n'
    env = dict(os.environ); env['IU'] = str(iu)
    out = subprocess.run([NBG, bpath, tpath, mode, repr(float(h))], input=inp.encode(), capture_output=True, env=env, check=True).stdout
    os.unlink(bpath); os.unlink(tpath)
    a = np.frombuffer(out, dtype=np.float64)
    per = 2 if mode == 'lon' else 6 * (len(gm) + 1)
    a = a.reshape(len(trials), len(times), per)
    if mode == 'state': a = a.reshape(len(trials), len(times), len(gm) + 1, 6)
    return a

_libg = ctypes.CDLL(os.path.join(HERE, 'libnbg.so')); _dp = ctypes.POINTER(ctypes.c_double)
_libg.integrate.argtypes = [ctypes.c_int, _dp, _dp, ctypes.c_double, ctypes.c_int, _dp, _dp, _dp, ctypes.c_double, ctypes.c_int, ctypes.c_int, _dp]
_libg.integrate.restype = None
def _ptr(a): return a.ctypes.data_as(_dp)

def prepare_g(s):
    s._gm = np.ascontiguousarray(s.gm4, float); s._st = np.ascontiguousarray(s.st4, float).ravel()
    s._tt = np.ascontiguousarray(np.concatenate([s.times, [s.tpred]]), float)
    s._ea = np.ascontiguousarray(earth_of(s._tt), float).ravel()
    s._out = np.zeros((len(s._tt), 2))
    dummy = np.ascontiguousarray(DUMMY, float)
    _libg.integrate(4, _ptr(s._gm), _ptr(s._st), s.t0, len(s._tt), _ptr(s._tt), _ptr(s._ea), _ptr(dummy), HTRIAL, 3, 0, _ptr(s._out))
    s._th = s._out[:-1, 0].copy()

def model_g(s, a, e, varpi, lam, m):
    mu = s.gm4[0] + m * GMN
    stt = kepler_state(mu, np.array([a]), np.array([e]), np.array([varpi]), np.array([lam]), s.t0, s.t0)[0]
    tr = np.ascontiguousarray(np.concatenate([[m * GMN], stt]), float)
    _libg.integrate(4, _ptr(s._gm), _ptr(s._st), s.t0, len(s._tt), _ptr(s._tt), _ptr(s._ea), _ptr(tr), HTRIAL, 3, 0, _ptr(s._out))
    d = (s._out[:-1, 0] - s._th + np.pi) % (2 * np.pi) - np.pi
    return s.proj(s.w * d * AS), float(s._out[-1, 1] % (2 * np.pi))

mach.run = run_g; mach.prepare = prepare_g; mach.model = model_g          # mach.py's routines now call these
run, prepare, model = run_g, prepare_g, model_g

def setting_g(yrs, sig, tpred=None, tepoch=None):
    """A setting at the dates yrs (years as the study counts them) with errors sig (seconds), in the real world; the
    Earth's places on record at those dates make every longitude geocentric."""
    tpred = T_PRED if tpred is None else tpred; tepoch = T_EPOCH if tepoch is None else tepoch
    yrs = np.asarray(yrs, float); sig = np.asarray(sig, float)
    gm, S = mach.truth_states(np.concatenate([yrs, [tepoch, tpred]]))
    E = earth_of(jd(yrs))
    lon_true = np.arctan2(S[:-2, 3, 1] - S[:-2, 0, 1] - E[:, 1], S[:-2, 3, 0] - S[:-2, 0, 0] - E[:, 0])
    s = Setting(yrs, sig, tpred, tepoch, gm[:4], S[-2][:4], lon_true)
    s.true_pred = float(hlon(S[-1], 4) % (2 * np.pi))
    s.truth_x = np.concatenate([plane_elements(gm[0], gm[4], S[-2][0], S[-2][4]), [gm[4] / GMN]])
    s.geo = bool(np.any(E != 0))
    return s
