# meanorbit.py (AFTERWARDS, 12 December 2026, after the page was out): is the misfit of Le Verrier's PRINTED orbit under
# exact gravity (78 seconds at 1690; 8.3 on his 26 groups) partly my reading of his elements? The run carried them as the
# planet's instantaneous ellipse about the Sun on 1 January 1847. In his theory they are the elements of a FIXED ellipse
# about the Sun, described with the mean motion that his distance gives (217.39 years). The Sun moves about the centre
# of mass with Jupiter, so an instantaneous ellipse about the Sun and the path the planet then follows can differ by a
# part in a hundred or two in mean motion. Here: (1) how far the planet of the run strays from his fixed ellipse, back
# to 1690; (2) the exact orbit that FOLLOWS his fixed ellipse most closely from 1690 to 1847 (least squares on the
# planet's place about the Sun, four elements free), and what it leaves on his figures.
# Written before the run: I think it more likely than not (0.6) that the mean reading still leaves more than 50 seconds at
# 1690 and more than 5 on his groups; if it does not, the page's sentences on his printed orbit must be corrected.
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/leverrier/src')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_lv, looks
from watch import *
from scipy.optimize import least_squares
def out(s=''): print(s, flush=True)
set_truth_real()
S, y = his_watch('main', figures=True); prepare(S); v = S.proj(S.w * y); looks.S = S
ep, lam, a_, e_, vp_, mN = run_lv.lv_orbit(); lam, vp = np.radians(lam), np.radians(vp_)
MU = GMALL[0]                                   # the Sun alone: his period is his distance to the power 3/2 (36.154 -> 217.39 years; his page 240 has 207 and 233 for 35.04 and 37.90)
out(f'his fixed ellipse: a {a_}, e {e_}, perihelion {np.degrees(vp) % 360:.2f} and mean longitude {np.degrees(lam) % 360:.2f} (J2000) on 1 January 1847; period {2 * np.pi * np.sqrt(a_**3 / MU) / 365.25:.2f} years')
yrs = np.arange(1690.0, 1848.0, 1.0); tt = jd(yrs)
rail = np.array([kepler_state(MU, np.array([a_]), np.array([e_]), np.array([vp]), np.array([lam]), jd(ep), float(t))[0][:2] for t in tt])
# (1) the run's reading: the instantaneous ellipse of 1 January 1847, carried by exact gravity
gm_e, Se = mach.truth_states(np.array([ep])); g47, s47 = gm_e[:4], Se[0][:4]
ps = kepler_state(g47[0] + mN * GMN, np.array([a_]), np.array([e_]), np.array([vp]), np.array([lam]), jd(ep), jd(ep))[0]
clear_earth(); W = run(g47, s47, jd(ep), tt, np.concatenate([[mN * GMN], ps]), 'state', 8.0)[0]
his_watch('main')                               # puts the Earth back on record
pl = W[:, 4, :2] - W[:, 0, :2]; dl = np.degrees(np.arctan2(pl[:, 1], pl[:, 0]) - np.arctan2(rail[:, 1], rail[:, 0])); dl = (dl + 180) % 360 - 180
dr = np.hypot(pl[:, 0], pl[:, 1]) - np.hypot(rail[:, 0], rail[:, 1])
out('(1) the planet of the locked run (his elements as the instantaneous ellipse of 1 January 1847) less his fixed ellipse: longitude (degrees), distance (au)')
for yy in (1690, 1712, 1750, 1781, 1800, 1822, 1840, 1847): k = int(yy - 1690); out(f'    {yy}: {dl[k]:+.2f}  {dr[k]:+.3f}')
# (2) the exact orbit that follows his fixed ellipse most closely
T0 = 1770.0; gm_e, Se = mach.truth_states(np.array([T0])); g0, s0 = gm_e[:4], Se[0][:4]
def track(x):
    a, ex, ey, l = x; e = np.hypot(ex, ey); w = np.arctan2(ey, ex)
    st = kepler_state(g0[0] + mN * GMN, np.array([a]), np.array([e]), np.array([w]), np.array([l]), jd(T0), jd(T0))[0]
    clear_earth(); Wk = run(g0, s0, jd(T0), tt, np.concatenate([[mN * GMN], st]), 'state', 8.0)[0]
    return Wk[:, 4, :2] - Wk[:, 0, :2], st
st_rail = kepler_state(MU, np.array([a_]), np.array([e_]), np.array([vp]), np.array([lam]), jd(ep), float(jd(T0)))[0]
lam0 = lam + np.sqrt(MU / a_**3) * (float(jd(T0)) - float(jd(ep)))
r = least_squares(lambda x: (track(x)[0] - rail).ravel(), [a_, e_ * np.cos(vp), e_ * np.sin(vp), lam0], x_scale=[1.0, 0.05, 0.05, 0.05], xtol=1e-12, ftol=1e-12, gtol=1e-12, diff_step=1e-6)
pk, stk = track(r.x); his_watch('main')
dl2 = np.degrees(np.arctan2(pk[:, 1], pk[:, 0]) - np.arctan2(rail[:, 1], rail[:, 0])); dl2 = (dl2 + 180) % 360 - 180; dr2 = np.hypot(pk[:, 0], pk[:, 1]) - np.hypot(rail[:, 0], rail[:, 1])
out(f'(2) the exact orbit that follows his fixed ellipse most closely, 1690 to 1847 (elements of {T0:.0f}: a {r.x[0]:.4f}, e {np.hypot(r.x[1], r.x[2]):.5f}, perihelion {np.degrees(np.arctan2(r.x[2], r.x[1])) % 360:.2f}): it strays from the ellipse by at most {np.abs(dl2).max():.3f} degree in longitude (rms {np.sqrt((dl2**2).mean()):.3f}) and {np.abs(dr2).max():.3f} au in distance')
def pull_of(gm4, st4, t0, trial):
    w_ = run(gm4, st4, t0, S.times, trial, 'lon', 8.0)[0]; wo = run(gm4, st4, t0, S.times, DUMMY, 'lon', 8.0)[0]
    return S.proj(S.w * ((w_[:, 0] - wo[:, 0] + np.pi) % (2 * np.pi) - np.pi) * AS)
H = [l.rstrip('\n').split('\t') for l in open(os.path.expanduser('~/leverrier/data/lv142.tsv')) if not l.startswith('#')][1:]; hg = np.array([float(x[2]) for x in H[:26]])
def tell(name, m):
    lo = (v - m) / S.w; g, e = looks.on_groups(lo, S.rows); k = float(m @ v) / float(m @ m); lo3 = (v - k * m) / S.w; g3, e3 = looks.on_groups(lo3, S.rows)
    out(f'    {name}: chi-square {float((v - m) @ (v - m)):.0f} with his mass ({float(v @ v) - float(m @ v)**2 / float(m @ m):.0f} with the best mass, {k * mN:.2f} Neptunes); left on his 26 groups rms {np.sqrt((g**2).mean()):.2f} (with the best mass {np.sqrt((g3**2).mean()):.2f}); on his seven early equations, computed less observed: ' + ' '.join(f'{x:+.1f}' for x in e) + ' (with the best mass: ' + ' '.join(f'{x:+.1f}' for x in e3) + ')')
    return g
out(f'what each reading of his printed orbit leaves on his figures (his own table, page 238: groups rms {np.sqrt((hg**2).mean()):.2f}; early -19.9 +5.5 -7.4 -4.0 +4.9 +3.7, none for 1771)')
g1 = tell('the instantaneous ellipse of 1847 (the locked run)', pull_of(g47, s47, jd(ep), np.concatenate([[mN * GMN], ps])))
g2 = tell('the exact orbit that follows his fixed ellipse   ', pull_of(g0, s0, jd(T0), np.concatenate([[mN * GMN], stk])))
out('    the 26 groups, computed less observed: his table | the locked run\'s reading | the orbit that follows his ellipse')
for i in range(26): out(f'      {H[i][0]:10s} {hg[i]:+5.1f} | {g1[i]:+6.1f} | {g2[i]:+6.1f}')
