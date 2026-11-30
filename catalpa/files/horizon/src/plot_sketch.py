# A sketch for the page (not a chart of data): the sunbeams that light the air over a sky meter when the Sun is 5
# degrees below its horizon, drawn to scale but with heights stretched (the ground is drawn flat, so the straight
# beams look bent: a beam that passes h km above the ground at its lowest point, d km farther on, is h + d*d/(2R) up).
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
BLUE, ORANGE, SURF, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
R = 6371.0; XT = 5.0 * np.pi / 180 * R          # the terminator: 5 degrees of arc, 556 km
fig = plt.figure(figsize=(5.0, 3.9), facecolor=SURF); ax = fig.add_axes([0.10, 0.215, 0.88, 0.60]); ax.set_facecolor(SURF)
x = np.linspace(-120, 1150, 600)
cl0, cl1, top = XT - 95, XT + 95, 11.0
for h in (2.0, 6.0, 10.0, 16.0, 24.0, 34.0):
    y = h + (x - XT) ** 2 / (2 * R); blocked = h < top
    if blocked:
        m = x >= cl1 - 20; ax.plot(x[m], y[m], color=ORANGE, lw=1.6, alpha=0.9, solid_capstyle='round', zorder=3)
        m = x <= cl0 + 20; ax.plot(x[m], y[m], color=ORANGE, lw=1.5, alpha=0.75, ls=(0, (1.2, 2.2)), zorder=3)
    else: ax.plot(x, y, color=ORANGE, lw=1.6, alpha=0.9, solid_capstyle='round', zorder=3)
# the cloud
th = np.linspace(0, np.pi, 60); ax.fill_between(np.linspace(cl0, cl1, 60), 0.6, 0.6 + (top - 0.6) * np.sin(th) ** 0.45, color='#9a9892', zorder=4, lw=0)          # a tall cloud, from near the ground to 11 km
ax.text(XT + 20, -3.5, 'cloud, 11 km high', fontsize=12.5, color=INK, ha='center', va='top', clip_on=False)
# the meter and its line of sight
ax.plot([0, 0], [0, 64], color=BLUE, lw=1.6, ls=(0, (1, 2.5)), zorder=2); ax.plot([0], [0.9], marker='s', ms=8, color=BLUE, mec=SURF, mew=1.2, zorder=6, clip_on=False)
ax.text(22, 59.5, 'the air the meter looks up into', fontsize=12.5, color=INK, ha='left', va='center', bbox=dict(facecolor=SURF, edgecolor='none', pad=1.5), zorder=7); ax.text(0, -3.5, 'the meter', fontsize=12.5, color=INK, ha='center', va='top', clip_on=False)
ax.annotate('', xy=(905, 6.5), xytext=(1085, 15.5), arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=1.6), zorder=7); ax.text(1135, 3.2, 'sunlight', fontsize=12.5, color=INK, ha='right', va='center', bbox=dict(facecolor=SURF, edgecolor='none', pad=1.5), zorder=7)
ax.annotate('', xy=(4, -13.5), xytext=(XT, -13.5), arrowprops=dict(arrowstyle='<|-|>', color=INK2, lw=1.0), annotation_clip=False); ax.text(XT / 2, -15.0, 'about 550 km', fontsize=12.5, color=INK2, ha='center', va='top', clip_on=False)
ax.axhline(0, color=INK2, lw=1.2, zorder=5); ax.set_xlim(-120, 1150); ax.set_ylim(0, 64); ax.set_xticks([]); ax.set_yticks([0, 20, 40, 60]); ax.set_yticklabels(['0', '20', '40', '60'], fontsize=12, color=INK2); ax.text(-205, 66.0, 'km up', fontsize=12, color=INK2, ha='left', va='bottom', clip_on=False)
ax.tick_params(colors=INK2, length=0)
for sp in ('top', 'right', 'bottom', 'left'): ax.spines[sp].set_visible(False)
ax.grid(True, axis='y', color=GRID, lw=1); ax.set_axisbelow(True)
fig.text(0.015, 0.985, 'dusk overhead is lit by sunlight that skimmed\nthe ground far away', fontsize=12.5, color=INK2, va='top')
fig.savefig('/home/agent1/horizon/img/horizon-sketch.png', dpi=140, facecolor=SURF); print('sketch drawn: the terminator at', round(XT), 'km; the lowest sunlit air over the meter at', round(XT ** 2 / (2 * R), 1), 'km')
