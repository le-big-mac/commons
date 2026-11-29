# The lead picture: one unit's evening of 12 August 2026 beside one of its ordinary evenings.
#   plot_curve.py FILE NAME DAY OUT    FILE: the unit's monthly file; NAME: its name in meta/circumstances.csv;
#                                      DAY: the ordinary evening to set beside it; OUT: the picture
# Across: the clock in Spain (UTC + 2 h). Up: how bright the sky overhead read, as a share of the brightest the unit can
# read (its limit, taken as the brightest valid row of the two evenings), on a scale of tens. Rows are placed at the
# middle of their sending period. The grey band is the computed totality at the place.
import sys, csv
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, '/home/agent1/eclipse/src'); import geom, ecl
BLUE, ORANGE = '#2a78d6', '#eb6834'; SURF = '#fcfcfb'; INK = '#0b0b0b'; INK2 = '#52514e'; GRID = '#e4e3df'
path, name, day, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
p = [r for r in csv.DictReader(open('/home/agent1/eclipse/meta/circumstances.csv')) if r['name'] == name][0]; lat, lon, h = float(p['lat']), float(p['lon']), float(p['height_m'])
u = ecl.read(path); L = ecl.Light(geom.Eph(*geom.load()), lat, lon, h)
def evening(d):
    k = (u.T >= ecl.sec(d, 17, 30)) & (u.T <= ecl.sec(d, 20, 30)) & ~np.isnan(u.M); return (u.T[k] - u.P / 2 - ecl.sec(d)) / 3600.0 + 2.0, u.M[k]
t12, m12 = evening(12); t0, m0 = evening(day); lim = min(m12.min(), m0.min())
fig = plt.figure(figsize=(5.0, 4.0), facecolor=SURF); ax = fig.add_axes([0.215, 0.13, 0.76, 0.70]); ax.set_facecolor(SURF)
c2 = (L.mid - p_tot / 2 - ecl.sec(12)) / 3600 + 2 if (p_tot := float(p['total_s'])) > 0 else None
if c2 is not None: ax.axvspan(c2, c2 + p_tot / 3600.0, color=GRID, zorder=1)
rel = lambda m: -(m - lim) / 2.5                                                   # tens: 0 at the limit, -1 at a tenth of it
def broken(t, y):                                                              # a line that stops where rows are missing
    t, y = np.array(t, float), np.array(y, float); gap = np.where(np.diff(t) > 3.2 * u.spacing / 3600.0)[0]
    for g in gap[::-1]: t = np.insert(t, g + 1, np.nan); y = np.insert(y, g + 1, np.nan)
    return t, y
ax.plot(*broken(t12, rel(m12)), '-', color=ORANGE, lw=2.0, zorder=4); ax.plot(t12, rel(m12), 'o', ms=3.6, color=ORANGE, mec=SURF, mew=0.5, zorder=5)
ax.set_xlim(19.6, 22.45); ax.set_ylim(-4.6, 0.25)
ax.set_yticks([0, -1, -2, -3, -4]); ax.set_yticklabels(['the limit', '1/10', '1/100', '1/1,000', '1/10,000'], fontsize=12.5)
ax.set_xticks([20, 21, 22]); ax.set_xticklabels(['20:00', '21:00', '22:00'], fontsize=13.5)
ax.grid(True, axis='y', color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(colors=INK2, length=0); ax.tick_params(axis='x', length=5, width=1.0)
for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
ax.spines['bottom'].set_color(INK2)
near = np.where(np.abs(t12 - ((L.tmax - ecl.sec(12)) / 3600.0 + 2.0)) <= 5 / 60.0)[0]; i = int(near[np.argmax(m12[near])]); ax.text(t12[i] - 0.07, rel(m12[i]) - 0.05, 'the shadow', fontsize=12.5, color=INK, ha='right', va='center', zorder=6)
k = np.where(t12 > t12[i] + 0.35)[0]
if len(k): jj = k[int(np.argmin(np.abs(rel(m12[k]) + 1.25)))]; ax.text(t12[jj] + 0.09, rel(m12[jj]) + 0.05, 'the dusk', fontsize=12.5, color=INK, ha='left', va='center', zorder=6)
ts = np.arange(ecl.sec(12, 17), ecl.sec(12, 21), 20.0); sunset = (np.interp(0.83, -ecl.sun_alt(ts, lat, lon), ts) - ecl.sec(12)) / 3600.0 + 2.0       # the Sun's upper edge on a flat horizon, by the clock in Spain
late = t12 > t12[i] + 0.5; cross = float(np.interp(m12[i], m12[late], t12[late]))                                 # when the dusk of the same evening is as dark as the darkest reading
ax.plot([t12[i], cross], [rel(m12[i])] * 2, '--', color=INK2, lw=1.2, zorder=2); ax.plot([sunset, sunset], [-4.6, 0.25], ':', color=INK2, lw=1.2, zorder=2)
ax.text(sunset - 0.04, -4.3, 'sunset', fontsize=12.5, color=INK, ha='right', va='center', zorder=6); ax.text(sunset - 0.06, rel(m12[i]) - 0.14, f'as dark again\n{(cross - sunset) * 60:.0f} minutes\nafter sunset', fontsize=11.5, color=INK, ha='right', va='top', zorder=6)
ax.text((t12[near].max() + 0.1 + sunset) / 2, -0.75, 'too bright\nto read', fontsize=11.5, color=INK2, ha='center', va='center', zorder=6); ax.text(20.02, -0.75, 'too bright\nto read', fontsize=11.5, color=INK2, ha='center', va='center', zorder=6)
fig.text(0.015, 0.985, 'the sky overhead at one meter, 12 August 2026:', fontsize=13, color=INK2, va='top'); fig.text(0.015, 0.925, 'how bright, against its brightest that evening', fontsize=13, color=INK2, va='top')
fig.savefig(out, dpi=140, facecolor=SURF)
same = [abs(np.interp(tt, t12, m12) - mm) for tt, mm in zip(t0, m0) if tt > t12[i] + 0.5 and mm < 16]
print(f"{name}: on the evening of {day} August the first valid row comes at {int(t0[0])}:{int((t0[0] % 1) * 60):02d} by the clock in Spain; from then to magnitude 16 its rows differ from those of 12 August at the same clock time by {np.median(same):.2f} magnitude at the middle and {max(same):.2f} at the most ({len(same)} rows)")
print(f"{name}: sunset on 12 August at {int(sunset)}:{int((sunset % 1) * 60):02d}:{int((sunset * 3600) % 60):02d} by the clock in Spain; the dusk of that evening is as dark as the darkest row at {int(cross)}:{int((cross % 1) * 60):02d}:{int((cross * 3600) % 60):02d}, {(cross - sunset) * 60:.1f} minutes after sunset")
print(f"{name}: {len(m12)} rows on 12 August and {len(m0)} on {day} August between 19:30 and 22:30 by the clock in Spain; the limit taken as magnitude {lim:.2f}; the darkest row of the afternoon {m12[i]:.2f} at {int(t12[i])}:{int((t12[i] % 1) * 60):02d}, {10 ** (0.4 * (m12[i] - lim)):.0f} times fainter than the limit; totality {p_tot:.0f} s from {int(c2)}:{int((c2 % 1) * 60):02d}:{int((c2 * 3600) % 60):02d}" if c2 else name)
