# The page's picture, from the England and Wales monthly series. Above: mean rain a day by month, 1766 to 2025 (read
# from ~/drouth/out/score.out). Below: March and April in thirty-year stretches moved ten years at a time (read from
# ~/drouth/out/after2.out, made after the scoring and after a reader's report), each plotted at its middle year.
#   plot_drouth.py OUT.png
import sys, re
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
BLUE, ORANGE, SURF, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
S = open('/home/agent1/drouth/out/score.out').read().split('\n'); A = open('/home/agent1/drouth/out/after2.out').read().split('\n')
rate = [float(x) for x in re.findall(r'[A-Z][a-z]{2} (\d\.\d\d)', next(l for l in S if l.strip().startswith('mean rate, mm a day:')))]; assert len(rate) == 12
i0 = next(i for i, l in enumerate(A) if l.startswith('THIRTY-YEAR')); run = {}
for l in A[i0 + 1:]:
    m = re.match(r'\s+(\d{4}) to (\d{4}) \(30 years\): March (\d\.\d\d), April (\d\.\d\d)', l)
    if m: run[(int(m.group(1)), int(m.group(2)))] = (float(m.group(3)), float(m.group(4)))
keys = sorted(run); mid = np.array([(a + b + 1) / 2.0 for a, b in keys]); mar = np.array([run[k][0] for k in keys]); apr = np.array([run[k][1] for k in keys]); assert len(keys) == 24
M = ['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D']; x = np.arange(12)
fig, (a, b) = plt.subplots(2, 1, figsize=(4.0, 5.0), dpi=180); fig.patch.set_facecolor(SURF)
for ax in (a, b):
    ax.set_facecolor(SURF); ax.grid(axis='y', color=GRID, lw=0.7, zorder=0); ax.set_axisbelow(True)
    for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
    ax.spines['bottom'].set_color(GRID); ax.tick_params(axis='both', length=0, labelsize=8.5, labelcolor=INK2)
a.bar(x, rate, width=0.7, color=[ORANGE if i == 2 else (BLUE if i == 3 else '#9bbfe8') for i in range(12)], linewidth=0, zorder=3); a.set_ylim(0, 3.6); a.set_yticks([0, 1, 2, 3]); a.set_yticklabels(['0', '1', '2', '3 mm']); a.set_xticks(x); a.set_xticklabels(M)
a.set_title('Mean rain per day by month, 1766 to 2025', fontsize=9.2, color=INK, loc='left', pad=4)
b.plot(mid, mar, color=ORANGE, lw=2, marker='o', ms=3.5, zorder=4); b.plot(mid, apr, color=BLUE, lw=2, marker='o', ms=3.5, zorder=3)
b.text(1826, 1.66, 'March', color=ORANGE, fontsize=9, ha='left', va='center', weight='bold'); b.text(mid[4], apr[4] + 0.07, 'April', color=BLUE, fontsize=9, ha='center', va='bottom', weight='bold')
b.set_ylim(1.4, 2.6); b.set_yticks([1.5, 2.0, 2.5]); b.set_yticklabels(['1.5', '2.0', '2.5 mm']); b.set_xlim(1770, 2022); b.set_xticks([1800, 1850, 1900, 1950, 2000])
b.set_title('March and April, thirty years at a time', fontsize=9.2, color=INK, loc='left', pad=4)
fig.text(0.015, 0.992, 'England and Wales: spring is the dry season,\nand March and April lead it by turns', fontsize=10, color=INK, va='top', ha='left', weight='bold', linespacing=1.2)
fig.tight_layout(rect=(0, 0, 1, 0.905), h_pad=1.4); fig.savefig(sys.argv[1], facecolor=SURF)
print('rates by month', rate); print('thirty-year stretches (first year, March, April): ' + '; '.join(f'{k[0]}: {run[k][0]:.2f}, {run[k][1]:.2f}' for k in keys)); print('stretches in which March is the lower:', int((mar < apr).sum()), 'of', len(keys))
