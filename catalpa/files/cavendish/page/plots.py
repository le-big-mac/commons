# plots.py: the pictures of the page on Cavendish's sums, from the typed readings (~/cavendish/data) by the replay's own reader.
# Run: ~/ipd/.venv/bin/python -I -B plots.py > ../plots.out
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, importlib.util
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.expanduser; IMG = H('~/cavendishpage/img/')
spec = importlib.util.spec_from_file_location('cav_replay', H('~/cavendish/src/replay.py')); RP = importlib.util.module_from_spec(spec); sys.modules['cav_replay'] = RP; spec.loader.exec_module(RP)
BLUE, ORANGE, BG, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG})

# (1) one experiment as it was watched: experiment XVII, 30 May 1798. Standing readings, then the turning points of the arm
# joined, with each point of rest he printed. The time of a turning point is not printed: it is put halfway between the
# two printed "middles of the vibration" about it (the first and last of a block one half-vibration outside the nearest).
E = RP.read_exp(17); mids = RP.middles(E)
fig, ax = plt.subplots(figsize=(4.0, 3.3), dpi=200)
hrs = lambda s: s / 3600.0
bounds = []; out = []
for bi, b in enumerate(E['blocks']):
    its = b['items']
    rest = [(hrs(it['t']), it['v']) for it in its if it['k'] == 'REST']
    if rest:
        ax.plot([r[0] for r in rest], [r[1] for r in rest], '-', color=BLUE, lw=2, zorder=3)
        ax.plot([r[0] for r in rest], [r[1] for r in rest], 'o', color=BLUE, ms=3.2, zorder=3)
        bounds.append((rest[0][0], rest[-1][0]))
        out.append('block %d (%s): %d standing readings from %.2f to %.2f' % (bi, b['state'], len(rest), rest[0][1], rest[-1][1]))
    ms = [m for m in mids if m['block'] == bi]
    if ms:
        T = (ms[-1]['printed'] - ms[0]['printed']) / (len(ms) - 1)
        xs = [it for it in its if it['k'] == 'X']
        assert len(xs) == len(ms) + 1
        tx = [ms[0]['printed'] - T / 2] + [(a['printed'] + c['printed']) / 2 for a, c in zip(ms, ms[1:])] + [ms[-1]['printed'] + T / 2]
        ax.plot([hrs(t) for t in tx], [x['v'] for x in xs], '-', color=BLUE, lw=1.4, zorder=2)
        ax.plot([hrs(t) for t in tx], [x['v'] for x in xs], 'o', color=BLUE, ms=3.2, zorder=3)
        rr = [(hrs(t), x['R']) for t, x in zip(tx, xs) if 'R' in x]
        ax.plot([r[0] for r in rr], [r[1] for r in rr], '-', color=ORANGE, lw=1.2, zorder=4)
        ax.plot([r[0] for r in rr], [r[1] for r in rr], 'o', color=ORANGE, ms=4.2, mec=BG, mew=0.8, zorder=5)
        bounds.append((hrs(tx[0]), hrs(tx[-1])))
        out.append('block %d (%s): %d turning points from %.2f to %.2f, %d points of rest from %.2f to %.2f, a vibration %.0f s'
                   % (bi, b['state'], len(xs), xs[0]['v'], xs[-1]['v'], len(rr), rr[0][1], rr[-1][1], T))
# the two moves: between the end of one block's readings and the first turning point of the next (the moment is not printed)
moves = [(bounds[0][1] + bounds[1][0]) / 2, (bounds[1][1] + bounds[2][0]) / 2]
for mv in moves:
    ax.plot([mv, mv], [11.5, 30.5], color=INK2, lw=1, ls=(0, (3, 3)), zorder=1)
ax.text(moves[0] + 0.03, 12.2, 'weights\nmoved over', fontsize=7.5, color=INK2, va='bottom', ha='left', linespacing=1.15)
ax.text(moves[1] + 0.03, 27.2, 'weights\nmoved back', fontsize=7.5, color=INK2, va='bottom', ha='left', linespacing=1.15)
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([], [], color=BLUE, lw=1.4, marker='o', ms=3.2, label='turning points of the arm'),
                   Line2D([], [], color=ORANGE, lw=1.2, marker='o', ms=4.2, mec=BG, mew=0.8, label='his points of rest')],
          loc='lower left', bbox_to_anchor=(0.0, 1.0), frameon=False, fontsize=8, ncol=2, handlelength=1.6, labelcolor=INK, borderaxespad=0.2, columnspacing=1.4)
ax.set_xlim(10.2, 13.5); ax.set_xticks([10.5, 11, 11.5, 12, 12.5, 13, 13.5]); ax.set_xticklabels(['10:30', '11', '11:30', 'noon', '12:30', '1', '1:30'])
ax.set_ylim(11.5, 31); ax.set_yticks([15, 20, 25, 30]); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('by the clock, 30 May 1798'); ax.set_ylabel('the arm\'s place on its scale (divisions)')
fig.tight_layout(); fig.savefig(IMG + 'cav-swing.png'); plt.close(fig)
print('picture 1 (cav-swing.png): experiment XVII as watched. ' + ' | '.join(out) + ' | moves drawn at %.2f h and %.2f h (between the blocks; the moment is not printed)' % tuple(moves))

# (2) the 29 results in the order of his table: first wire hollow, second wire filled; his printed mean, the true mean of
# his figures, the modern value
rows, brace = RP.read_table(); d = [r['dens'] for r in rows]; m = sum(d) / 29
fig, ax = plt.subplots(figsize=(4.0, 3.1), dpi=200)
ax.plot([0.3, 29.7], [5.48, 5.48], color=INK2, lw=1, ls=(0, (3, 3)), zorder=1)
ax.plot([0.3, 29.7], [m, m], color=INK, lw=1.3, zorder=1)
ax.plot([0.3, 29.7], [5.513, 5.513], color=ORANGE, lw=1.6, zorder=1)
ax.plot(range(1, 7), d[:6], 'o', color=BG, mec=BLUE, mew=1.6, ms=5.5, zorder=3)
ax.plot(range(7, 30), d[6:], 'o', color=BLUE, mec=BG, mew=0.8, ms=6, zorder=3)
ax.annotate('4.88, added up\nas 5.88', xy=(3, 4.88), xytext=(5.2, 4.83), fontsize=7.5, color=INK, va='center', ha='left', linespacing=1.15,
            arrowprops=dict(arrowstyle='-', color=INK2, lw=0.8, shrinkA=0, shrinkB=4))
ax.text(29.7, 5.535, 'today: 5.51', fontsize=7.5, color=INK, ha='right', va='bottom')
ax.text(0.4, 5.405, 'mean of his 29: 5.45', fontsize=7.5, color=INK, ha='left', va='top')
ax.text(29.7, 5.30, 'printed: 5.48', fontsize=7.5, color=INK2, ha='right', va='top')
ax.plot([24.6, 23.2], [5.305, 5.47], color=INK2, lw=0.8, zorder=2)
ax.text(1.0, 6.0, 'first wire', fontsize=8, color=INK, ha='left', va='center'); ax.text(8.5, 6.0, 'second wire', fontsize=8, color=INK, ha='left', va='center')
ax.plot([6.5, 6.5], [4.75, 6.08], color=GRID, lw=1, zorder=0)
ax.set_xlim(0, 30); ax.set_xticks([1, 5, 10, 15, 20, 25, 29]); ax.set_ylim(4.75, 6.1); ax.set_yticks([5.0, 5.5, 6.0]); ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('his 29 results, in the order of his table'); ax.set_ylabel('density of the Earth (water = 1)')
fig.tight_layout(); fig.savefig(IMG + 'cav-results.png'); plt.close(fig)
print('picture 2 (cav-results.png): the 29 printed densities in table order:', d, '| mean %.4f | printed mean 5.48 | modern 5.513 | lowest %.2f (no. %d) highest %.2f (no. %d) | above the modern value: %d of 29'
      % (m, min(d), d.index(min(d)) + 1, max(d), d.index(max(d)) + 1, sum(1 for x in d if x > 5.513)))
