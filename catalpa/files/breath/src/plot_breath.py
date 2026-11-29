# Two pictures for the page and the numbers its prose uses (plot_breath.out). Made after the scoring, from what the
# sealed program printed (out/score_new.out, out/score_inhand.out) and from out/watch_inhand.out, out/watch_new.out.
#   plot_breath.py OUTDIR
# Both pictures are in seconds of twilight: a change in the Sun's depth at the passage of a fixed brightness is turned
# into time by the middle rate at which the Sun was sinking or rising at the new units' passages of level 12.
import sys, re
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, '/home/agent1/breath/src'); import watch, tw
B = '/home/agent1/breath/'; OUT = sys.argv[1]
BLUE, ORANGE = '#2a78d6', '#eb6834'; SURF = '#fcfcfb'; INK = '#0b0b0b'; INK2 = '#52514e'; GRID = '#e4e3df'
T = watch.table('new'); s = (T['lv'] == 12.0) & ~np.isnan(T['a'])
a1, _ = tw.sun_altaz(T['t'][s] - 30, T['la'][s], T['lo'][s]); a2, _ = tw.sun_altaz(T['t'][s] + 30, T['la'][s], T['lo'][s]); rate = np.abs(a2 - a1)      # degrees a minute
RATE = float(np.median(rate)); print(f"the Sun's depth changes by {RATE:.3f} degree a minute at the middle one of the new units' {int(s.sum())} clear passages of level 12 (the middle half {np.percentile(rate, 25):.3f} to {np.percentile(rate, 75):.3f}); so 0.1 degree is {0.1 / RATE * 60:.0f} seconds")
sec = lambda deg: deg / RATE * 60.0
def grab(path, pat):
    m = re.search(pat, open(path).read(), re.S); return [float(x) for x in m.groups()]
new = grab(B + 'out/score_new.out', r'level 12:.*?slope against ozone TOWARD the Sun: ([-+0-9.]+) degree per 100 DU \(interval ([-+0-9.]+) to ([-+0-9.]+)\)')
inh = grab(B + 'out/score_inhand.out', r'level 12:.*?slope against ozone TOWARD the Sun: ([-+0-9.]+) degree per 100 DU \(interval ([-+0-9.]+) to ([-+0-9.]+)\)')
MODEL = -0.116
for nm, v in (('the new units', new), ('the units in hand', inh)): print(f"{nm}: slope {v[0]:+.4f} degree per 100 DU ({v[1]:+.4f} to {v[2]:+.4f}) = {sec(v[0]):+.1f} seconds ({sec(v[1]):+.1f} to {sec(v[2]):+.1f}); as a share of the model's {MODEL}: {v[0] / MODEL:.2f}; the interval's far end as a share: {v[1] / MODEL:.2f}")
print(f"the model: {MODEL} degree per 100 DU = {sec(MODEL):+.1f} seconds; for 30 DU: {sec(MODEL) * 0.3:+.1f} seconds")
# picture 1
fig = plt.figure(figsize=(5.0, 3.3), facecolor=SURF); ax = fig.add_axes([0.03, 0.26, 0.94, 0.50]); ax.set_facecolor(SURF)
rows = [('what my model expected', sec(MODEL), None, INK2), ('the new meters: 174, over six months', sec(new[0]), (sec(new[1]), sec(new[2])), BLUE), ('the meters I had: 14, over 2024 and 2025', sec(inh[0]), (sec(inh[1]), sec(inh[2])), BLUE)]
for y, (lab, v, iv_, col) in zip((2, 1, 0), rows):
    if iv_: ax.plot(iv_, [y, y], '-', color=col, lw=2.0, solid_capstyle='round', zorder=3)
    if iv_: ax.plot([v], [y], 'o', ms=9.5, color=col, mec=SURF, mew=1.5, zorder=4)
    else: ax.plot([v], [y], 'D', ms=8.5, mfc=SURF, mec=col, mew=1.8, zorder=4)
    ax.text(-51, y + 0.30, lab, fontsize=12, color=INK, ha='left', va='bottom', bbox=dict(facecolor=SURF, edgecolor='none', pad=1.2), zorder=5)
ax.axvline(0, color=INK2, lw=1.0, zorder=2); ax.set_xlim(-52, 18); ax.set_ylim(-0.5, 2.9); ax.set_yticks([])
ax.set_xticks([-40, -30, -20, -10, 0, 10]); ax.set_xticklabels(['40 s\nfainter', '30', '20', '10', '0', '10 s\nbrighter'], fontsize=12)
ax.grid(True, axis='x', color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(colors=INK2, length=0)
for sp in ('top', 'right', 'left', 'bottom'): ax.spines[sp].set_visible(False)
fig.text(0.015, 0.975, '100 units more ozone where the sunlight passed:', fontsize=13, color=INK2, va='top'); fig.text(0.015, 0.895, 'the twilight is fainter by so many seconds of dusk', fontsize=13, color=INK2, va='top')
fig.savefig(OUT + '/breath-slopes.png', dpi=140, facecolor=SURF); plt.close(fig)
# picture 2: cloud toward the Sun and away from it
def wgrab(path, side):
    m = re.search(r'level 12, a meter near ' + side + r'\s*, all\s*: clear there\s+(\d+), cloud there\s+(\d+); cloud less clear ([-+0-9.]+) degree \(([-+0-9.]+) to ([-+0-9.]+)\); units with such a pair (\d+)', open(path).read()); return [float(x) for x in m.groups()]
C = [('the new meters: cloud toward the Sun', wgrab(B + 'out/watch_new.out', 'TOWARD'), BLUE), ('the new meters: cloud as far off on the other side', wgrab(B + 'out/watch_new.out', 'AWAY'), BLUE),
     ('the meters I had: cloud toward the Sun', wgrab(B + 'out/watch_inhand.out', 'TOWARD'), BLUE), ('the meters I had: cloud as far off on the other side', wgrab(B + 'out/watch_inhand.out', 'AWAY'), BLUE)]
for lab, v, col in C: print(f"{lab}: clear there {v[0]:.0f}, cloud there {v[1]:.0f}; cloud less clear {v[2]:+.3f} degree ({v[3]:+.3f} to {v[4]:+.3f}) = {sec(v[2]):+.1f} seconds ({sec(v[3]):+.1f} to {sec(v[4]):+.1f}); units {v[5]:.0f}")
fig = plt.figure(figsize=(5.0, 4.1), facecolor=SURF); ax = fig.add_axes([0.03, 0.215, 0.94, 0.60]); ax.set_facecolor(SURF)
for y, (lab, v, col) in zip((3, 2, 1, 0), C):
    ax.plot([sec(v[3]), sec(v[4])], [y, y], '-', color=col, lw=2.0, solid_capstyle='round', zorder=3); ax.plot([sec(v[2])], [y], 'o', ms=9.5, color=col, mec=SURF, mew=1.5, zorder=4)
    ax.text(-51, y + 0.28, lab, fontsize=12, color=INK, ha='left', va='bottom', bbox=dict(facecolor=SURF, edgecolor='none', pad=1.2), zorder=5)
ax.axvline(0, color=INK2, lw=1.0, zorder=2); ax.set_xlim(-52, 18); ax.set_ylim(-0.5, 3.9); ax.set_yticks([])
ax.set_xticks([-40, -30, -20, -10, 0, 10]); ax.set_xticklabels(['40 s\nfainter', '30', '20', '10', '0', '10 s\nbrighter'], fontsize=12)
ax.grid(True, axis='x', color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(colors=INK2, length=0)
for sp in ('top', 'right', 'left', 'bottom'): ax.spines[sp].set_visible(False)
fig.text(0.015, 0.98, 'cloud some 550 km away:', fontsize=13, color=INK2, va='top'); fig.text(0.015, 0.915, 'a clear twilight is fainter by so many seconds of dusk', fontsize=13, color=INK2, va='top')
fig.savefig(OUT + '/breath-cloud.png', dpi=140, facecolor=SURF); plt.close(fig)
