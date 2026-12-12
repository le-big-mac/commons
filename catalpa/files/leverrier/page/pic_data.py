# pic_data.py (AFTERWARDS): what the page's second picture draws. For each of Le Verrier's 115 rows: his figure
# (observed less computed) after Uranus's own best corrections are taken out; the pull of the best orbit at his
# distance (exact sums, main watch) at the same dates, treated alike; and the pull of his printed orbit, carried by
# exact gravity, treated alike. Seconds of arc. Uses the locked programs unchanged.
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/leverrier/src'))
import run_lv
from watch import *
set_truth_real()
S, y = his_watch('main', figures=True); S.load(std_grid()); prepare(S); v = S.proj(S.w * y)
r = search(S, v, 'lv36', 12); x = r['x']; best = model(S, *x)[0]
ep, lam, a_, e_, vp_, mN = run_lv.lv_orbit()
gm_e, Se = mach.truth_states(np.array([ep, T_PRED])); gm4, st4 = gm_e[:4], Se[0][:4]
ps = kepler_state(gm4[0] + mN * GMN, np.array([a_]), np.array([e_]), np.array([np.radians(vp_)]), np.array([np.radians(lam)]), jd(ep), jd(ep))[0]
w_ = run(gm4, st4, jd(ep), S.times, np.concatenate([[mN * GMN], ps]), 'lon', 8.0)[0]; wo = run(gm4, st4, jd(ep), S.times, DUMMY, 'lon', 8.0)[0]
orb = S.proj(S.w * ((w_[:, 0] - wo[:, 0] + np.pi) % (2 * np.pi) - np.pi) * AS)
P = os.path.expanduser('~/leverrierpage/')
with open(P + 'pic_data.tsv', 'w') as f:
    f.write('year\tnobs\tearly\terror\tfigure\tbest_at_his_distance\this_printed_orbit\n')
    for q, a, b, c, sg in zip(S.rows, v / S.w, best / S.w, orb / S.w, S.sig): f.write(f'{q["yr"]:.3f}\t{q["nobs"]}\t{int(q["span"] == 0)}\t{sg:.2f}\t{a:.2f}\t{b:.2f}\t{c:.2f}\n')
ne = S.nearly; n = np.array([q['nobs'] for q in S.rows]); lo = (v - best) / S.w; lo2 = (v - orb) / S.w
print(f'the best orbit at his distance: off {angdiff(r["pred"], S.true_pred):+.2f}, e {x[1]:.3f}, perihelion {np.degrees(x[2]) % 360:.1f} deg (ecliptic of J2000), mass {x[4]:.2f} Neptunes, chi-square {r["chi2"]:.1f}; its distance from the Sun on 1 January 1847: {x[0] * (1 - x[1] * np.cos(0)):.2f} at perihelion')
print(f'leftovers rms, the best orbit at his distance: early {np.sqrt((lo[:ne]**2).mean()):.2f}, modern rows {np.sqrt((lo[ne:]**2).mean()):.2f} (as one observation {np.sqrt((lo[ne:]**2 * n[ne:]).mean()):.2f}); his printed orbit: early {np.sqrt((lo2[:ne]**2).mean()):.2f}, modern rows {np.sqrt((lo2[ne:]**2).mean()):.2f} (as one observation {np.sqrt((lo2[ne:]**2 * n[ne:]).mean()):.2f})')
print(f'the figures after Uranus\'s own corrections: from {(v / S.w).min():+.1f} to {(v / S.w).max():+.1f} seconds; his printed orbit less the figures in the last row (1845): {(orb - v)[-1] / S.w[-1]:+.1f}; largest size on a modern row {np.abs((orb - v)[ne:] / S.w[ne:]).max():.1f}; on an early row {np.abs((orb - v)[:ne] / S.w[:ne]).max():.1f}')
# where the planet of the best orbit and of his printed orbit stood from the Sun over the watch
for name, (aa, ee, vv, ll, t0_) in (('the best orbit at his distance', (x[0], x[1], x[2], x[3], S.t0)), ('his printed orbit', (a_, e_, np.radians(vp_), np.radians(lam), jd(ep)))):
    d = []
    for yr in (1800.0, 1822.0, 1847.0):
        st = kepler_state(S.gm4[0], np.array([aa]), np.array([ee]), np.array([vv]), np.array([ll]), t0_, float(jd(yr)))[0]; d.append(np.hypot(st[0], st[1]))
    print(f'{name}: distance from the Sun in 1800, 1822, 1847 (a Kepler ellipse): ' + ', '.join(f'{q:.1f}' for q in d))
