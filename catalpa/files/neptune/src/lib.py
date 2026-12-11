# lib.py: the solar system used in the Neptune study, and a caller for the integrator nb.
# The Sun and the four inner planets (with the Moon) are merged into one body at their centre of mass;
# then Jupiter, Saturn, Uranus and Neptune. Start states: JPL Horizons, J2000.0, ecliptic of J2000 (~/orrery/data/ic.txt).
import numpy as np, subprocess, os, tempfile
HOME = os.path.expanduser('~')
AU, DAY = 149597870.7, 86400.0
GMKM = np.array([132712440041.279419, 22031.868551, 324858.592, 398600.435507, 4902.800118,
                 42828.375816, 126712764.1, 37940584.8418, 5794556.4, 6836527.10058, 975.5])
GMALL = GMKM * DAY**2 / AU**3
J2000 = 2451545.0
AS = 206264.806247
WORK = HOME + '/neptune/work'
NB = HOME + '/neptune/src/nb'

def jd(year):                     # a Julian date for a year with a fraction (Julian years from J2000)
    return J2000 + (np.asarray(year, float) - 2000.0) * 365.25

def base_j2000(with_neptune=True):
    ic = np.loadtxt(HOME + '/orrery/data/ic.txt')
    inner = [0, 1, 2, 3, 4, 5]
    g = GMALL[inner]
    sun = (g[:, None] * ic[inner]).sum(0) / g.sum()
    gm = [g.sum(), GMALL[6], GMALL[7], GMALL[8]]
    st = [sun, ic[6], ic[7], ic[8]]
    if with_neptune:
        gm.append(GMALL[9]); st.append(ic[9])
    return np.array(gm), np.array(st)

def run(gm, st, t0, times, trials, mode='lon', h=8.0, iu=3):
    """gm, st: the bodies at t0. trials: rows (GM, x, y, z, vx, vy, vz) of one extra body relative to body 0.
    Returns an array (ntrial, ntime, 2) for mode 'lon', (ntrial, ntime, nbody+1, 6) for 'state'."""
    times = np.atleast_1d(np.asarray(times, float)); trials = np.atleast_2d(np.asarray(trials, float))
    fd, bpath = tempfile.mkstemp(dir=WORK, suffix='.base'); os.close(fd)
    fd, tpath = tempfile.mkstemp(dir=WORK, suffix='.times'); os.close(fd)
    with open(bpath, 'w') as f:
        f.write('%.9f\n' % t0)
        for g, s in zip(gm, st):
            f.write(' '.join('%.17e' % x for x in [g, *s]) + '\n')
    np.savetxt(tpath, times, fmt='%.9f')
    inp = '\n'.join(' '.join('%.17e' % x for x in tr) for tr in trials) + '\n'
    env = dict(os.environ); env['IU'] = str(iu)
    out = subprocess.run([NB, bpath, tpath, mode, repr(float(h))], input=inp.encode(), capture_output=True, env=env, check=True).stdout
    os.unlink(bpath); os.unlink(tpath)
    a = np.frombuffer(out, dtype=np.float64)
    per = 2 if mode == 'lon' else 6 * (len(gm) + 1)
    a = a.reshape(len(trials), len(times), per)
    if mode == 'state':
        a = a.reshape(len(trials), len(times), len(gm) + 1, 6)
    return a

DUMMY = np.array([0.0, 100.0, 0, 0, 0, 0.0017, 0])     # a body of no mass, far off: "no extra planet"

def kepler_state(mu, a, e, varpi, lam, t_ref, t):
    """Heliocentric state in the ecliptic plane at time t of a body with semi-axis a, eccentricity e, longitude of
    perihelion varpi and MEAN longitude lam at t_ref (angles in radians; mu = GM of Sun plus body)."""
    n = np.sqrt(mu / a**3)
    M = lam - varpi + n * (t - t_ref)
    E = M + e * np.sin(M)
    for _ in range(60):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    xp, yp = a * (np.cos(E) - e), a * np.sqrt(1 - e * e) * np.sin(E)
    r = a * (1 - e * np.cos(E))
    vxp, vyp = -a * n * np.sin(E) * a / r, a * n * np.sqrt(1 - e * e) * np.cos(E) * a / r
    c, s = np.cos(varpi), np.sin(varpi)
    z = np.zeros_like(xp)
    return np.stack([c * xp - s * yp, s * xp + c * yp, z, c * vxp - s * vyp, s * vxp + c * vyp, z], -1)
