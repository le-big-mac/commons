# why1.py (exploring, 12 December 2026, after the page was out; no real figures are read): for one and the same planet,
# the pull by exact gravity less the pull by Adams's formulas, date by date on a dense run of dates 1690 to 1846, with
# Uranus's own corrections taken out of both; how it grows with the planet's eccentricity; and which waves it is made of.
#   HYP=1|2 why1.py -> why1-{HYP}.out
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/series/src'))
import fit2
from fit2 import *
HYP = firm.HYP; lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
Wk = W2(list(EARLY_V), 7.0, HYP)                      # for his ellipse of Uranus, the planet's rate, his printed planet
yrs = np.arange(1690.0, 1847.0, 2.0); S = setting_g(yrs, np.ones(len(yrs))); prepare(S); t = (yrs - T0) * 365.25; M = (Wk.lU - Wk.wU) + Wk.nU * t
_, r_a = kep_true(M, Wk.eU); fac = r_a**2 / np.sqrt(1 - Wk.eU**2)
def exact(p):          # the projected pull in seconds of true longitude, for the planet whose mean elements at his epoch are p = [m', L0, ex, ey]
    mp, L0, ex, ey = p; e = np.hypot(ex, ey) / 20.0; D = np.arctan2(ey, ex)
    x = (Wk.ap, e, D + Wk.wU, L0 + Wk.wU - Wk.npl * (float(jd(T0)) - S.t0), mp / 5000.0 * GMALL[0] / GMN); return model(S, *x)[0] / S.w
def formulas(p):
    mp, L0, ex, ey = p; return S.proj(S.w * series(M, L0 + Wk.npl * t, mp, ex, ey, HYP) / fac) / S.w
rms = lambda v: float(np.sqrt((np.asarray(v)**2).mean()))
ph = his_p(Wk, HYP); e_his = np.hypot(ph[2], ph[3]) / 20
out(f"hypothesis {HYP} (a' = {Wk.ap:.2f}); Adams's printed planet (m' {ph[0]:.4f}, e' {e_his:.4f}); {len(yrs)} dates two years apart, 1690 to 1846, all weighed alike; Uranus's own corrections (exact ones) out of both pulls; seconds of true longitude")
out('the planet\'s eccentricity as a share of his | exact pull rms | formulas\' pull rms | exact less formulas: rms all, 1690-1778, 1780-1846 | largest')
Dk = {}
for k in (0.0, 0.25, 0.5, 0.75, 1.0, 1.25):
    p = np.array([ph[0], ph[1], k * ph[2], k * ph[3]]); X, F = exact(p), formulas(p); d = X - F; Dk[k] = d
    out(f'    {k:4.2f} (e\' {k * e_his:.3f})   {rms(X):7.2f}   {rms(F):7.2f}   {rms(d):6.2f}  {rms(d[yrs < 1779]):6.2f}  {rms(d[yrs >= 1779]):6.2f}   {np.abs(d).max():6.2f}')
out('exact less formulas at his own eccentricity, every tenth year: ' + ' '.join(f'{int(y)}:{v:+.1f}' for y, v in zip(yrs, Dk[1.0]) if int(y) % 10 == 0))
out('the same with the planet on a circle:                         ' + ' '.join(f'{int(y)}:{v:+.1f}' for y, v in zip(yrs, Dk[0.0]) if int(y) % 10 == 0))
# how the part that comes with the eccentricity grows: as its first power, its square?
a = {k: Dk[k] - Dk[0.0] for k in Dk}
out(f'the part that comes with the eccentricity (the difference less the circle\'s): rms at 0.5 of his {rms(a[0.5]):.2f}, at his {rms(a[1.0]):.2f} (ratio {rms(a[1.0]) / rms(a[0.5]):.2f}; 2 if it goes as the first power, 4 as the square); at 0.25: {rms(a[0.25]):.2f}; at 1.25: {rms(a[1.25]):.2f}')
lin = (4 * a[0.5] - a[1.0]) / 1.0; quad = 2 * (a[1.0] - 2 * a[0.5])          # a(k) = lin*k + quad*k^2/2... solved from k = 0.5 and 1: a(0.5) = lin/2 + quad/8 ... (see below)
c1 = 4 * a[0.5] - a[1.0]; c2 = 2 * a[1.0] - 4 * a[0.5]          # a(k) = c1 k + c2 k^2 through k = 0.5 and k = 1
out(f'    split through those two: a part going as the first power, rms {rms(c1):.2f} at his eccentricity, and a part going as the square, rms {rms(c2):.2f}; they foretell at 0.25: {rms(0.25 * c1 + 0.0625 * c2):.2f}, at 1.25: {rms(1.25 * c1 + 1.5625 * c2):.2f}')
# which waves? candidate arguments (multiples of Uranus's mean longitude and the planet's), each as a cos and sin pair, fitted to the difference after projection
def share(d, args):
    A = np.column_stack([f(a_) for a_ in args for f in (np.cos, np.sin)]); A = np.column_stack([S.proj(S.w * A[:, j]) / S.w for j in range(A.shape[1])]); c = np.linalg.lstsq(A, d, rcond=None)[0]; return 1 - float(((d - A @ c)**2).sum()) / float((d**2).sum())
L = ph[1] + Wk.npl * t; n, n1 = Wk.nU * 365.25 * UNIT, Wk.npl * 365.25 * UNIT
CAND = {'4(M-L)': 4 * (M - L), '5(M-L)': 5 * (M - L), 'M-3L (three of the planet\'s rounds to one of Uranus\'s)': M - 3 * L, '2M-L': 2 * M - L, '3M-2L': 3 * M - 2 * L, '3M-4L': 3 * M - 4 * L, '2L': 2 * L, '2M-4L': 2 * M - 4 * L, 'M+L': M + L, '3M-5L': 3 * M - 5 * L, '4M-5L': 4 * M - 5 * L, '4M-3L': 4 * M - 3 * L, 'M-L (again)': M - L, '2(M-L) (again)': 2 * (M - L), '3(M-L) (again)': 3 * (M - L), 'L (again)': L, 'M-2L (again)': M - 2 * L, '2M-3L (again)': 2 * M - 3 * L}
RATE = {'4(M-L)': 4 * (n - n1), '5(M-L)': 5 * (n - n1), 'M-3L (three of the planet\'s rounds to one of Uranus\'s)': n - 3 * n1, '2M-L': 2 * n - n1, '3M-2L': 3 * n - 2 * n1, '3M-4L': 3 * n - 4 * n1, '2L': 2 * n1, '2M-4L': 2 * n - 4 * n1, 'M+L': n + n1, '3M-5L': 3 * n - 5 * n1, '4M-5L': 4 * n - 5 * n1, '4M-3L': 4 * n - 3 * n1, 'M-L (again)': n - n1, '2(M-L) (again)': 2 * (n - n1), '3(M-L) (again)': 3 * (n - n1), 'L (again)': n1, 'M-2L (again)': n - 2 * n1, '2M-3L (again)': 2 * n - 3 * n1}
for name, d in (('at his own eccentricity', Dk[1.0]), ('with the planet on a circle', Dk[0.0]), ('the part going as the square of the eccentricity', c2), ('the part going as its first power', c1)):
    sh = sorted(((share(d, [CAND[k]]), k) for k in CAND), reverse=True)
    out(f'exact less formulas {name} (rms {rms(d):.2f}): the share of its sum of squares that one wave takes out, the best six: ' + '; '.join(f'{k} ({abs(360 / np.degrees(RATE[k]) * UNIT):.0f} years) {s_:.2f}' for s_, k in sh[:6]))
    best = [sh[0][1]]
    for _ in range(3):
        nxt = max((share(d, [CAND[k] for k in best + [k2]]), k2) for k2 in CAND if k2 not in best); best.append(nxt[1])
        out(f'      taking waves in turn: {" + ".join(best)}: {nxt[0]:.2f}')
open(os.path.expanduser(f'~/series/why/why1-{HYP}.out'), 'w').write('\n'.join(lines) + '\n')
