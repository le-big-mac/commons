# t_machg.py: a trial of machg.py before it is used. (1) With no Earth on record it must give the Neptune study's own
# numbers: Adams's 29 figures at his dates (adams_dates.out: lv36 -3.79, ad37 -4.60, truee +1.13, truec +5.37; the
# faultless watch -7.05, -7.72, -0.19, +1.15). (2) With the Earth on record, the pull of one trial planet in geocentric
# longitude from the patched machinery must equal the same reckoned here from full states of the unpatched kind
# (Uranus's x and y about the Sun with and without the planet, and the Earth's place).
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import machg
from machg import *
sys.path.insert(0, os.path.expanduser('~/neptune/src'))
from adams_dates import T0, UNIT, T_EARLY
from adams_watch import EARLY_V, MODERN_V
set_truth_real(); clear_earth()
yrs = np.array([T0 + UNIT * T_EARLY[l][0] for l in EARLY_V] + [T0 + UNIT * k for k in range(-10, 11)]); sig = np.r_[np.full(8, 7.0), np.full(21, 1.5)]
y = np.array(list(EARLY_V.values()) + list(MODERN_V.values()))
s = setting_g(yrs, sig); assert not s.geo
s.load(std_grid()); prepare(s); v = s.proj(s.w * y)
print('(1) no Earth on record: Adams\'s figures at his dates through machg (adams_dates.out has -3.79, -4.60, +1.13, +5.37 and, faultless, -7.05, -7.72, -0.19, +1.15)')
for fam in ('lv36', 'ad37', 'truee', 'truec'):
    r = search(s, v, fam, 12); r0 = search(s, s.yt, fam, 12)
    print(f'    {fam}: his figures {angdiff(r["pred"], s.true_pred):+.2f} (chi-square {r["chi2"]:.1f}); the faultless watch {angdiff(r0["pred"], s.true_pred):+.2f}')
# (2) with the Earth on record
import dates78
R = dates78.rows(); E = np.loadtxt(os.path.expanduser('~/leverrier/data/earth.tsv'), skiprows=2)
set_earth([r['jd'] for r in R], E[:, 1:3])
yrs = np.array([r['yr'] for r in R]); s = setting_g(yrs, np.full(len(R), 3.0)); assert s.geo; prepare(s)
x = (36.15, 0.11, np.radians(285.0), np.radians(318.0), 2.0)
got = model(s, *x)[0] / s.w           # projected; undo below by comparing unprojected instead
mu = s.gm4[0] + x[4] * GMN; stt = kepler_state(mu, np.array([x[0]]), np.array([x[1]]), np.array([x[2]]), np.array([x[3]]), s.t0, s.t0)[0]
import lib
clear_earth()                          # states are the same either way; ask the unpatched kind of output
W = machg.run_g(s.gm4, s.st4, s.t0, s.times, np.concatenate([[x[4] * GMN], stt]), 'state', HTRIAL)[0]; N = machg.run_g(s.gm4, s.st4, s.t0, s.times, DUMMY, 'state', HTRIAL)[0]
set_earth([r['jd'] for r in R], E[:, 1:3])
geo = lambda S: np.arctan2(S[:, 3, 1] - S[:, 0, 1] - E[:, 2], S[:, 3, 0] - S[:, 0, 0] - E[:, 1])
hel = lambda S: np.arctan2(S[:, 3, 1] - S[:, 0, 1], S[:, 3, 0] - S[:, 0, 0])
dg = ((geo(W) - geo(N) + np.pi) % (2 * np.pi) - np.pi) * AS; dh = ((hel(W) - hel(N) + np.pi) % (2 * np.pi) - np.pi) * AS
mine = s.proj(s.w * dg) / s.w
print(f'(2) the Earth on record ({len(R)} dates): a trial planet\'s pull in geocentric longitude, machg less my own from full states: largest {np.abs(got - mine).max():.2e} arcsec (the pull itself up to {np.abs(dg).max():.1f}; the same about the Sun up to {np.abs(dh).max():.1f})')
# (his printed coefficients are held to my geometry in t_coef.py, not here)
