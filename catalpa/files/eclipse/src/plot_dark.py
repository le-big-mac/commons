# The third picture: how dark the darkest row was, place by place, by where the place stood: in the path (long or short
# totality), on its edge, or outside with so much of the Sun's light left. Up: the darkness as minutes after an
# ordinary sunset at the same unit (score_units.csv, from the sealed measures). One mark for each place (units within
# 10 km joined; a place's figure is the middle of its units'); a bar at the middle of each group.
import csv
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE, ORANGE, VIOLET = '#2a78d6', '#eb6834', '#6250d6'; SURF = '#fcfcfb'; INK = '#0b0b0b'; INK2 = '#52514e'; GRID = '#e4e3df'
B = '/home/agent1/eclipse/'; U = [r for r in csv.DictReader(open(B + 'score_units.csv')) if r['used'] == 'yes' and r['minutes_after_sunset'] and r['unit'] not in ('stars17', 'stars433', 'stars4000')]      # found after scoring: two units not at their listed places, and one dimmed unit; the lines as scored count all three
def group(r):
    t, ll, c = float(r['totality_s']), float(r['light_left_at_max']), r['class']
    if c == 'IN': return 0 if t >= 85 else (1 if t < 75 else None)
    if c == 'EDGE': return 2
    return 3 if ll < 0.003 else (4 if ll <= 0.03 else 5)
names = ['long', 'short', 'on the\nedge', 'under\n0.3%', '0.3 to\n3%', 'over\n3%']; cols = [ORANGE, ORANGE, VIOLET, BLUE, BLUE, BLUE]
fig = plt.figure(figsize=(5.0, 4.4), facecolor=SURF); ax = fig.add_axes([0.13, 0.245, 0.85, 0.60]); ax.set_facecolor(SURF); rng = np.random.default_rng(3); said = []
for g in range(6):
    d = {}
    for r in U:
        if group(r) == g: d.setdefault(r['place'], []).append(float(r['minutes_after_sunset']))
    v = np.array(sorted(float(np.median(x)) for x in d.values()))
    if len(v) == 0: continue
    x = g + (np.linspace(-0.3, 0.3, len(v))[rng.permutation(len(v))] if len(v) > 1 else np.zeros(1))
    ax.plot(x, v, 'o', ms=7, color=cols[g], mec=SURF, mew=1.0, zorder=4, alpha=0.95); ax.plot([g - 0.33, g + 0.33], [np.median(v)] * 2, '-', color=INK, lw=2.0, zorder=5)
    ax.text(g, v.max() + 1.6, f'{np.floor(np.median(v) + 0.5):.0f}', fontsize=13, color=INK, va='bottom', ha='center', zorder=6); said.append(f'{names[g].replace(chr(10), " ")}: {len(v)} places, middle {np.median(v):.1f}, from {v.min():.1f} to {v.max():.1f}')
ax.set_xlim(-0.6, 5.75); ax.set_ylim(0, 40); ax.set_xticks(range(6)); ax.set_xticklabels(names, fontsize=11.5, color=INK); ax.set_yticks([0, 10, 20, 30, 40]); ax.set_yticklabels(['0', '10', '20', '30', '40'], fontsize=13.5)
ax.grid(True, axis='y', color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(colors=INK2, length=0); ax.tick_params(axis='x', colors=INK)
for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
ax.spines['bottom'].set_color(INK2)
fig.text(0.015, 0.985, 'how dark it got at each place: as dark as', fontsize=13, color=INK2, va='top'); fig.text(0.015, 0.934, 'so many minutes after an ordinary sunset', fontsize=13, color=INK2, va='top')
for x0, x1, txt in ((-0.35, 1.35, 'inside: total'), (2.65, 5.35, "outside: the light left")):
    ax.plot([x0, x1], [-11.2, -11.2], '-', color=INK2, lw=1.0, clip_on=False); ax.text((x0 + x1) / 2, -12.0, txt, fontsize=11.2, color=INK, ha='center', va='top', clip_on=False)
fig.savefig(B + 'img/eclipse-dark.png', dpi=140, facecolor=SURF); print('the picture of the darkest minute: img/eclipse-dark.png; minutes after an ordinary sunset, by group: ' + '; '.join(said))
