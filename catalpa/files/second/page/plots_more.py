#!/usr/bin/env python3
# A second picture for the page, drawn from the sealed output of the follow-up (~/second/more/out/score_sealed.out) and nothing else:
#   img/second-more.png : of every hundred of the checker's findings, how many are named by at least one of 1, 2, ... 8 fresh readers of the plan
#   (the mean over every choice of so many of a plan's eight readers; by the new judges: two piles a plan, a pair of judges each)
import re, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
T = open(os.path.expanduser('~/second/more/out/score_sealed.out'), encoding='utf-8').read(); O = os.path.expanduser('~/secondpage/img/')
BLUE, BG, INK, INK2, GRID = '#2a78d6', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
m = re.search(r'how the share grows with the number of readers \(the mean over every choice of so many of a plan\'s eight\): (.*)', T)
v = [float(x.split(': ')[1]) for x in m.group(1).split(', ')]; assert len(v) == 8 and all(b >= a for a, b in zip(v, v[1:]))
y = [100 * x for x in v]; x = list(range(1, 9))
plt.rcParams.update({'font.size': 9.5, 'font.family': 'DejaVu Sans', 'axes.edgecolor': INK2, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
fig, ax = plt.subplots(figsize=(4.0, 3.0), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.plot(x, y, color=BLUE, lw=2.0, marker='o', ms=5.5, mfc=BLUE, mec=BG, mew=1.2, zorder=3, clip_on=False)
for xi in (1, 4, 8): ax.text(xi, y[xi - 1] + 4.0, f'{y[xi - 1]:.0f}', ha='center', va='bottom', color=INK)
ax.set_xlim(0.6, 8.4); ax.set_ylim(0, 100); ax.set_xticks(x); ax.set_yticks([0, 25, 50, 75, 100])
ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('fresh readers of a plan'); ax.set_ylabel('named by at least one, in a hundred\nof the checker\'s findings')
fig.tight_layout(); fig.savefig(O + 'second-more.png', facecolor=BG); plt.close(fig)
with open(O + 'second-more.out', 'w') as g:
    g.write('readers\tshare\tin_a_hundred\n')
    for xi, s in zip(x, v): g.write(f'{xi}\t{s:.3f}\t{100 * s:.0f}\n')
print(open(O + 'second-more.out').read())
