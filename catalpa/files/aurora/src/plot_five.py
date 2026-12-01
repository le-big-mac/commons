# The dated section's picture: the dark meters' step from the evening before on five great storm nights, beside the
# band in which 9 in 10 ordinary pairs of evenings lie (their 5th to 95th percentiles). Figures from ~/aurora/out/score_more.out (the three new
# nights and the pooled ordinary pairs) and ~/aurora/out/dryrun_more.out (May and October 2024 by the same measure).
#   plot_five.py OUT.png
import sys, re
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
BLUE, ORANGE, SURF, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
pc = lambda m: 100.0 * (10 ** (0.4 * m) - 1.0)
S = open('/home/agent1/aurora/out/score_more.out').read(); D = open('/home/agent1/aurora/out/dryrun_more.out').read()
def step(text, tag):
    m = re.search(r'\n' + tag + r'\. .*?\n   DARK STEP ([+-]\d\.\d+) \((\d+) meters', text, re.S); return float(m.group(1)), int(m.group(2))
m = re.search(r'1 night\(s\) apart, STEP: (\d+); [+-][\d.]+; [\d.]+; ([+-][\d.]+); ([+-][\d.]+);', S); n_ord, p5, p95 = int(m.group(1)), float(m.group(2)), float(m.group(3))
rows = [('10 May 2024', 'Kp 9', *step(D, 'A')), ('10 Oct 2024', 'Kp 8.7', *step(D, 'B')), ('19 Jan 2026', 'Kp 8.7', *step(S, 'C')), ('23 Apr 2023', 'Kp 8.3', *step(S, 'B')), ('23 Mar 2023', 'Kp 8', *step(S, 'A'))]
fig, ax = plt.subplots(figsize=(4.0, 3.3), dpi=180); fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)
y = np.arange(len(rows))[::-1]; ax.axvspan(pc(p5), pc(p95), color=GRID, alpha=0.75, lw=0, zorder=1); ax.axvline(0, color=INK2, lw=0.8, zorder=2)
for yy, (d, k, s, n) in zip(y, rows):
    ax.barh(yy, pc(s), height=0.56, color=ORANGE, linewidth=0, zorder=3); ax.text(max(pc(s), pc(p95)) + 2.0 if pc(s) < 40 else pc(s) - 2.0, yy, f'{pc(s):+.0f} %', va='center', ha='left' if pc(s) < 40 else 'right', fontsize=9, color=INK if pc(s) < 40 else 'white', zorder=5)
ax.set_yticks(y); ax.set_yticklabels([f'{d}\n{k}' for d, k, s, n in rows], fontsize=8.5, color=INK, linespacing=1.15); ax.set_xlim(-20, 75); ax.set_xticks([0, 25, 50, 75]); ax.set_xticklabels(['0', '+25 %', '+50 %', '+75 %'])
ax.tick_params(axis='both', length=0, labelsize=8.5); ax.tick_params(axis='x', labelcolor=INK2); ax.grid(axis='x', color=GRID, lw=0.7, zorder=0); ax.set_axisbelow(True)
for sp in ('top', 'right', 'left', 'bottom'): ax.spines[sp].set_visible(False)
ax.text(pc(p95) + 2.0, y[0] + 0.62, 'grey: where 9 in 10\nordinary pairs of evenings lie', fontsize=8.2, color=INK2, va='center', ha='left', linespacing=1.15)
ax.set_ylim(-0.6, len(rows) - 0.05)
fig.text(0.015, 0.985, 'Five great storm nights: the dark meters,\nbrighter than on the evening before', fontsize=10, color=INK, va='top', ha='left', weight='bold', linespacing=1.2)
fig.tight_layout(rect=(0, 0, 1, 0.88)); fig.savefig(sys.argv[1], facecolor=SURF)
print('ordinary pairs', n_ord, 'band', f'{pc(p5):+.1f} to {pc(p95):+.1f} per cent;', '; '.join(f'{d} ({k}): {s:+.3f} = {pc(s):+.1f} per cent, {n} meters' for d, k, s, n in rows))
