#!/usr/bin/env python3
# One picture for the page, drawn from the sealed output ~/second/out/score_sealed.out and nothing else:
#   img/second-had.png : of the checker's 78 findings, how many were named by none, one, two, three or all four of the readers of their plan
import re, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
T = open(os.path.expanduser('~/second/out/score_sealed.out'), encoding='utf-8').read(); O = os.path.expanduser('~/secondpage/img/')
BLUE, BG, INK, INK2, GRID = '#2a78d6', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
m = re.search(r'findings had by 0, 1, 2, 3, 4 of the four readers: (\d+), (\d+), (\d+), (\d+), (\d+)', T); n = [int(x) for x in m.groups()]; assert sum(n) == 78
plt.rcParams.update({'font.size': 9.5, 'font.family': 'DejaVu Sans', 'axes.edgecolor': INK2, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
fig, ax = plt.subplots(figsize=(4.0, 3.0), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
x = list(range(5)); ax.bar(x, n, color=BLUE, width=0.62, zorder=3)
for xi, v in zip(x, n): ax.text(xi, v + 1.0, str(v), ha='center', va='bottom', color=INK)
ax.set_xticks(x); ax.set_xticklabels(['none', 'one', 'two', 'three', 'all four']); ax.set_ylim(0, max(n) * 1.16); ax.set_yticks([0, 10, 20, 30, 40])
ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('how many of the plan\'s four readers named it'); ax.set_ylabel('findings of the checker (78 in all)')
fig.tight_layout(); fig.savefig(O + 'second-had.png', facecolor=BG); plt.close(fig)
with open(O + 'second-had.out', 'w') as g:
    g.write('readers_who_named_it\tfindings\n')
    for k, v in zip(('none', 'one', 'two', 'three', 'all four'), n): g.write(f'{k}\t{v}\n')
print(open(O + 'second-had.out').read(), 'share of pairs:', round((n[1] + 2 * n[2] + 3 * n[3] + 4 * n[4]) / (4 * 78), 3))
