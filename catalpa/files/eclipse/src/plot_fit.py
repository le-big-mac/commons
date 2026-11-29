# A fourth picture, for the section "On time?": one unit's readings round totality with the reckoned curve laid on them
# at the shift that fits best, and the same curve 20 seconds early and 20 seconds late.
#   plot_fit.py FILE NAME OUT
# Across: seconds from the reckoned middle of totality (each reading placed at the middle of the minute it averages).
# Up: brightness as a share of the brightest reading of that evening, on a scale of tens, as in the first picture.
# The curve is the sealed fit's own model (src/ecl.py, fit_shift with the drift): the light left, averaged over the
# unit's sending period, times a steady drift, plus a floor.
import sys, csv
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, '/home/agent1/eclipse/src'); import geom, ecl
BLUE, ORANGE = '#2a78d6', '#eb6834'; SURF = '#fcfcfb'; INK = '#0b0b0b'; INK2 = '#52514e'; GRID = '#e4e3df'
path, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
p = [r for r in csv.DictReader(open('/home/agent1/eclipse/meta/circumstances.csv')) if r['name'] == name][0]; lat, lon, h = float(p['lat']), float(p['lon']), float(p['height_m'])
u = ecl.read(path); L = ecl.Light(geom.Eph(*geom.load()), lat, lon, h); P = u.P
fit = ecl.fit_shift(L, u.T, u.M, P, trend=True); shift, rms, A, Bf, s, n = fit
k = (np.abs(u.T - L.tmax) <= 480) & ~np.isnan(u.M); t, m = u.T[k], u.M[k]
ev = (u.T >= ecl.sec(12, 17, 30)) & (u.T <= ecl.sec(12, 20, 30)) & ~np.isnan(u.M); lim = float(u.M[ev].min())
def model(tt, sh): return -2.5 * np.log10(A * L.mean(tt - sh, P) * 10 ** (-0.4 * s * (tt - L.tmax) / 60.0) + Bf)
rel = lambda mm: -(mm - lim) / 2.5
tt = np.arange(L.mid - 330, L.mid + 331, 1.0); x = tt - P / 2 - L.mid
fig = plt.figure(figsize=(5.0, 4.0), facecolor=SURF); ax = fig.add_axes([0.215, 0.20, 0.76, 0.63]); ax.set_facecolor(SURF)
ax.plot(x, rel(model(tt, shift - 20)), '--', color=INK2, lw=1.1, zorder=2); ax.plot(x, rel(model(tt, shift + 20)), '--', color=INK2, lw=1.1, zorder=2)
ax.plot(x, rel(model(tt, shift)), '-', color=BLUE, lw=2.0, zorder=3)
ax.plot(t - P / 2 - L.mid, rel(m), 'o', ms=8.5, color=ORANGE, mec=SURF, mew=1.2, zorder=5)
ax.set_xlim(-300, 300); ax.set_ylim(-2.75, 0.25); ax.set_xticks([-240, -120, 0, 120, 240]); ax.set_xticklabels(['4 minutes\nbefore', '2', 'the\nmiddle', '2', '4 minutes\nafter'], fontsize=12)
ax.set_yticks([0, -1, -2]); ax.set_yticklabels(['the limit', '1/10', '1/100'], fontsize=12.5)
ax.grid(True, axis='y', color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(colors=INK2, length=0); ax.tick_params(axis='x', length=5, width=1.0, colors=INK)
for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
ax.spines['bottom'].set_color(INK2)
ax.text(-292, -1.75, 'dots: the readings', fontsize=12, color=INK, ha='left', va='center'); ax.text(-292, -2.02, 'line: the reckoning,', fontsize=12, color=INK, ha='left', va='center'); ax.text(-292, -2.27, 'where it fits best', fontsize=12, color=INK, ha='left', va='center')
j = int(np.argmin(np.abs(x - 118))); ax.annotate('dashed: the same\n20 seconds early\nand 20 late', xy=(x[j], rel(model(tt, shift + 20))[j]), xytext=(292, -2.2), fontsize=12, color=INK, ha='right', va='center', arrowprops=dict(arrowstyle='-', color=INK2, lw=0.9))
fig.text(0.015, 0.985, 'one meter round the total eclipse: its readings', fontsize=13, color=INK2, va='top'); fig.text(0.015, 0.925, 'and the reckoned light, slid to fit', fontsize=13, color=INK2, va='top')
fig.savefig(out, dpi=140, facecolor=SURF)
res = m - model(t, shift); r20a = m - model(t, shift - 20); r20b = m - model(t, shift + 20)
print(f"{name}: {len(t)} readings within eight minutes of the maximum; sending period {P:.0f} s; best shift {shift:+.0f} s, rms {rms:.3f} magnitude; largest miss of a reading at the best shift {np.abs(res).max():.2f} magnitude; with the curve 20 s early the rms is {np.sqrt(np.mean(r20a**2)):.2f} and the largest miss {np.abs(r20a).max():.2f}; 20 s late: {np.sqrt(np.mean(r20b**2)):.2f} and {np.abs(r20b).max():.2f} (A and the floor kept as fitted)")
