"""AFTER-LOOK: Busch's Table IV itself (the two columns I have typed from the scan, column5.py) against today's northward aberration in his
constant (20.255) at the table's own instants in 1730: the scale, what is left, and what is left when the instant is let slide by tau days
and when a term on the cosine and the sine of the Sun's longitude is let in (a wrong place of the star would show as that).
usage: table4.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math, re
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
src = open(os.path.expanduser('~/busch/rest/after/column5.py')).read(); ns = {}
exec(src[src.index('TAB = {'):src.index('FR = {')], ns); TAB = ns['TAB']
names = R.load_names(); cat = stars.load_bsc(); SD = 0.99726957
def bstart(y):
    j0 = stars.jd_of(y, 1, 1) - 1.0
    f = lambda j: (((280.46646 + 36000.76983 * ((j - 2451545.0) / 36525.0) + 0.0003032 * ((j - 2451545.0) / 36525.0) ** 2 - 20.4898 / 3600.0) - 280.0 + 180.0) % 360.0) - 180.0
    a, b = j0 - 2.0, j0 + 3.0
    for _ in range(60):
        m_ = (a + b) / 2
        if f(a) * f(m_) <= 0: b = m_
        else: a = m_
    return (a + b) / 2
t0 = bstart(1730)
for T, (alpha_h, V, D1, VAR) in TAB.items():
    st = R.cat_star(cat, names[T][1]); tv = np.array(V); jd = np.array([t0 + 10.0 * n * SD for n in range(38)])
    mod = lambda tau: np.array([S0.modern(st, j + tau)[0] * S0.K0 / stars.KAPPA for j in jd])
    def left(tau):
        m = mod(tau); s = float(m @ tv / (m @ m)); return float(np.sqrt(np.mean((tv - s * m) ** 2))), s
    l0, s0 = left(0.0); best = min(((left(t)[0], t) for t in np.arange(-3.0, 3.01, 0.05)), key=lambda x: x[0]); sb = left(best[1])[1]
    L = np.array([math.radians((280.0 + 0.98565 * 10.0 * n * SD) % 360.0) for n in range(38)]); m = mod(0.0)
    X = np.column_stack([m, np.cos(L), np.sin(L), np.ones(38)]); co = np.linalg.lstsq(X, tv, rcond=None)[0]; r = tv - X @ co
    print('%-10s his table = %.4f x today\'s at its own instants, left %.3f; with the instant slid by %+.2f day: %.4f, left %.3f; with a yearly term and a constant let in: scale %.4f, the term %+.3f cos %+.3f sin, constant %+.3f, left %.3f'
          % (names[T][1], s0, l0, best[1], sb, best[0], co[0], co[1], co[2], co[3], float(np.sqrt(np.mean(r ** 2)))))
