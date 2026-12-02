# The picture for the section on high cloud. Above: over the ordinary pairs of evenings, a dark meter's step against
# the change in high cloud over it, in bins of a fifth of the sky (the mean of each bin's meter-pairs; bins of
# ten or more), with the fitted line. Below: the five storm nights' steps as they are and with cloud allowed for,
# beside the band in which nine in ten adjusted ordinary pairs lie. Reads ~/aurora (the sealed programs' own
# functions and the sealed run's output for the slope). Group figures only.   plot_cloud.py OUT.png
import sys, re, datetime as dt
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2, step as ST, cloudstep as CS
BLUE, ORANGE, SURF, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
pc = lambda m: 100.0 * (10 ** (0.4 * m) - 1.0)
S = open('/home/agent1/aurora/out/score_cloud.out').read(); m = re.search(r'STEP = ([+-]\d\.\d+) ([+-]\d\.\d+) x DHC', S); a, b = float(m.group(1)), float(m.group(2))
K = ST.kp_by_night(); day = lambda s: (dt.date.fromisoformat(s) - ST.E20).days
LOADS = {'spring 2023': ['2023-03', '2023-04'], 'November 2025': ['2025-11'], 'January 2026': ['2026-01'], 'spring 2024': ['2024-04', '2024-05', '2024-06'], 'autumn 2024': ['2024-09', '2024-10', '2024-11']}
EV = [('10 May 2024', '2024-05-10', 'spring 2024'), ('10 Oct 2024', '2024-10-10', 'autumn 2024'), ('19 Jan 2026', '2026-01-19', 'January 2026'), ('23 Apr 2023', '2023-04-23', 'spring 2023'), ('23 Mar 2023', '2023-03-23', 'spring 2023')]
named = {day(d) for _, d, _ in EV} | {day('2024-05-07'), day('2026-01-20'), day('2025-11-12')}
ordinary = lambda x: all(K.get(x - d, 9) < 5 for d in (0, 1)) and not any((x - d) in named for d in (0, 1)) and not any(K.get(x - d, 0) >= 7 for d in range(4))
rows = []; adj_ord = []; ev = {}
for name, months in LOADS.items():
    D, P = N2.load(months, moon=-5.0); lev = ST.levels(D, K); cloud = CS.load_cloud(months)
    for x in sorted({int(v) for un, A, C in D.values() for v in un}):
        r = [q for q in CS.pair_rows(D, P, lev, cloud, x) if CS.dark(P, lev, q[0])]
        if ordinary(x):
            rows += [(q[3], q[1]) for q in r]
            if len(r) >= 8: adj_ord.append(float(np.median([q[1] - b * q[3] for q in r])))
        for lab, d, nm in EV:
            if nm == name and day(d) == x and len(r) >= 8: ev[lab] = (float(np.median([q[1] for q in r])), float(np.median([q[1] - b * q[3] for q in r])), len(r))
rows = np.array(rows); edges = np.arange(-1.0, 1.0001, 0.2); bins = []
for lo, hi in zip(edges[:-1], edges[1:]):
    q = (rows[:, 0] >= lo) & (rows[:, 0] < hi)
    if q.sum() >= 10: bins.append(((lo + hi) / 2, float(np.mean(rows[q, 1])), int(q.sum()), float(np.median(rows[q, 1]))))
p5, p95 = np.percentile(adj_ord, 5), np.percentile(adj_ord, 95)
fig, (ax, bx) = plt.subplots(2, 1, figsize=(4.0, 5.6), dpi=180, gridspec_kw=dict(height_ratios=[1, 1.25])); fig.patch.set_facecolor(SURF)
for q in (ax, bx):
    q.set_facecolor(SURF)
    for sp in ('top', 'right', 'left'): q.spines[sp].set_visible(False)
    q.spines['bottom'].set_color(GRID); q.tick_params(axis='both', length=0, labelsize=8.5, labelcolor=INK2)
ax.grid(color=GRID, lw=0.7, zorder=0); ax.axhline(0, color=INK2, lw=0.8, zorder=2); ax.axvline(0, color=INK2, lw=0.8, zorder=2)
xx = np.array([-1.0, 1.0]); ax.plot(xx, pc(a + b * xx), color=INK2, lw=1.2, ls=(0, (4, 3)), zorder=3); ax.plot([c for c, s, n, md in bins], [pc(s) for c, s, n, md in bins], color=BLUE, lw=0, marker='o', ms=5, zorder=4)
ax.set_xlim(-1.05, 1.05); ax.set_xticks([-1, -0.5, 0, 0.5, 1]); ax.set_xticklabels(['all gone', '', 'no change', '', 'all come']); ax.set_ylim(-28, 28); ax.set_yticks([-20, -10, 0, 10, 20]); ax.set_yticklabels(['-20 %', '-10 %', '0', '+10 %', '+20 %'])
ax.set_title('A dark meter from one evening to the next:\nbrighter when high cloud has come over it', fontsize=9.2, color=INK, loc='left', pad=5, linespacing=1.15)
y = np.arange(len(EV))[::-1]; bx.axvspan(pc(p5), pc(p95), color=GRID, alpha=0.75, lw=0, zorder=1); bx.axvline(0, color=INK2, lw=0.8, zorder=2); bx.grid(axis='x', color=GRID, lw=0.7, zorder=0)
for yy, (lab, d, nm) in zip(y, EV):
    s, ad, n = ev[lab]; bx.barh(yy + 0.18, pc(s), height=0.3, color='#f3b199', linewidth=0, zorder=3); bx.barh(yy - 0.18, pc(ad), height=0.3, color=ORANGE, linewidth=0, zorder=3)
    bx.text(max(pc(ad), pc(p95)) + 2.0 if pc(ad) < 40 else pc(ad) - 2.0, yy - 0.18, f'{pc(ad):+.0f} %', va='center', ha='left' if pc(ad) < 40 else 'right', fontsize=8.5, color=INK if pc(ad) < 40 else 'white', zorder=5)
bx.set_yticks(y); bx.set_yticklabels([lab for lab, d, nm in EV], fontsize=8.5, color=INK); bx.set_xlim(-20, 80); bx.set_xticks([0, 25, 50, 75]); bx.set_xticklabels(['0', '+25 %', '+50 %', '+75 %']); bx.set_ylim(-0.6, len(EV) - 0.3)
bx.set_title('The five storm nights: as measured (pale)\nand with cloud allowed for (dark)', fontsize=9.2, color=INK, loc='left', pad=5, linespacing=1.15)
fig.tight_layout(h_pad=1.6); fig.savefig(sys.argv[1], facecolor=SURF)
print(f'slope {b:+.3f}, intercept {a:+.3f}; meter-pairs {len(rows)}; bins (middle of the change in cloud: mean step, per cent, meter-pairs, and the middle step): ' + '; '.join(f'{c:+.1f}: {s:+.3f} = {pc(s):+.0f} %, {n}, middle {md:+.3f}' for c, s, n, md in bins))
print(f'adjusted ordinary pairs {len(adj_ord)}: 5th and 95th percentiles {p5:+.3f} and {p95:+.3f} = {pc(p5):+.0f} % and {pc(p95):+.0f} %; storm nights (as measured, adjusted, meters): ' + '; '.join(f'{lab}: {s:+.3f} = {pc(s):+.0f} %, {ad:+.3f} = {pc(ad):+.0f} %, {n}' for lab, (s, ad, n) in ev.items()))
