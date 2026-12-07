#!/usr/bin/env python3
# The two pictures of the fireballs page (7 December 2026).  Each writes its numbers to a file beside it, which the page's program reads.
import sys, os, json, math, datetime
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.expanduser('~/fireball/sheet')); sys.path.insert(0, os.path.expanduser('~/fireball/dir')); import score_fire2 as F, score_dir as D
BLUE, ORANGE, BG, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9.5, 'font.family': 'DejaVu Sans', 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2, 'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG})
P = os.path.expanduser('~/fireball/page/img/')
rv = [r for r in D.parse(json.load(open(os.path.expanduser('~/fireball/data/fireball-vel.json'), encoding='utf-8'))) if r[2] is not None]; n = len(rv)
alt = np.array([F.sun(r[0], r[2], r[3])[1] for r in rv]); a = np.abs(alt); cuts = [0, 6, 18, 30, 50, 90]
# an even world at the falls' own places and dates, the hour drawn evenly
g = np.random.default_rng(51); T = 300; E = np.zeros((n, 5))
for i, r_ in enumerate(rv):
    d0 = r_[0].replace(hour=0, minute=0, second=0); hs = np.array([abs(F.sun(d0 + datetime.timedelta(seconds=float(s)), r_[2], r_[3])[1]) for s in g.uniform(0, 86400, T)])
    E[i] = [((hs >= lo) & (hs < hi)).mean() for lo, hi in zip(cuts[:-1], cuts[1:])]
M = np.array([(a >= lo) & (a < hi) for lo, hi in zip(cuts[:-1], cuts[1:])]).T; gg = np.random.default_rng(52); ratio = M.sum(0) / E.sum(0); bs = np.array([(lambda ii: M[ii].sum(0) / E[ii].sum(0))(gg.integers(0, n, n)) for _ in range(2000)]); lo, hi = np.percentile(bs, [2.5, 97.5], axis=0)
lab = ['0 to 6', '6 to 18', '18 to 30', '30 to 50', '50 to 90']
with open(P + 'fire-sun.out', 'w', encoding='utf-8') as o:
    o.write(f'{n} falls with a place; for each band of the Sun\'s distance from the horizon (above or below): falls counted, an even world\'s number at the falls\' own places and dates (the hour drawn evenly), the one over the other, range (the falls drawn again 2,000 times)\n')
    for k in range(5): o.write(f'{lab[k]} degrees | {int(M[:, k].sum())} | {E[:, k].sum():.1f} | {ratio[k]:.2f} | {lo[k]:.2f} to {hi[k]:.2f}\n')
fig, ax = plt.subplots(figsize=(4.0, 3.5), dpi=180)
ax.bar(range(5), ratio * 100, width=0.72, color=BLUE, zorder=3); ax.errorbar(range(5), ratio * 100, yerr=[(ratio - lo) * 100, (hi - ratio) * 100], fmt='none', ecolor=INK, elinewidth=0.9, capsize=2.5, zorder=4)
ax.axhline(100, color=INK2, lw=0.9, ls=(0, (4, 3)), zorder=2); ax.text(-0.44, 103, 'an even spread: 100', ha='left', va='bottom', color=INK2, fontsize=9.5)
for k in range(5): ax.text(k, 6, f'{ratio[k] * 100:.0f}', ha='center', va='bottom', color='white', fontsize=10.5, fontweight='bold', zorder=5)
ax.set_xticks(range(5)); ax.set_xticklabels([f'{l}\n({int(M[:, k].sum())})' for k, l in enumerate(lab)]); ax.set_xlabel('the Sun\'s distance from the horizon, degrees\n(in brackets: how many fireballs)'); ax.set_ylabel('fireballs for every 100\nan even spread would give'); ax.set_ylim(0, 160); ax.set_yticks([0, 50, 100, 150])
ax.yaxis.grid(True, color=GRID, lw=0.7, zorder=1); ax.set_axisbelow(True)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.tight_layout(pad=0.6); fig.savefig(P + 'fire-sun.png'); plt.close(fig)
# ---- where they came from
ev = [r for r in rv if r[4] is not None]; S = np.array([D.sun_local(r[0], r[2], r[3]) for r in ev]); R = np.array([D.radiant_local(r[2], r[3], r[4]) for r in ev]); day = S[:, 0] >= 0; d = np.abs((R[:, 1] - S[:, 1] + 180.0) % 360.0 - 180.0); dd = np.where(day, d, 180.0 - d)
hd = np.histogram(dd[day], np.arange(0, 181, 30.0))[0]; hn = np.histogram(dd[~day], np.arange(0, 181, 30.0))[0]
with open(P + 'fire-dir.out', 'w', encoding='utf-8') as o:
    o.write(f'{len(ev)} falls with a place and a velocity; by daylight {int(day.sum())}, in the dark {int((~day).sum())}; the azimuth of the radiant from the Sun\'s (by day) or from that of the point opposite the Sun (by night), in steps of 30 degrees from 0 to 180\n')
    o.write('by day | ' + ' '.join(str(int(v)) for v in hd) + f' | within 90 degrees {int(hd[:3].sum())} of {int(day.sum())}\n'); o.write('by night | ' + ' '.join(str(int(v)) for v in hn) + f' | within 90 degrees {int(hn[:3].sum())} of {int((~day).sum())}\n')
fig, axs = plt.subplots(2, 1, figsize=(4.0, 4.4), dpi=180, sharex=True)
for ax, h, col, ttl, m, side in ((axs[0], hd, ORANGE, f'By day: {int(day.sum())} fireballs. 0 is where the Sun stood', int(day.sum()), ('the Sun\'s half', 'the other half')), (axs[1], hn, BLUE, f'By night: {int((~day).sum())}. 0 is opposite where the Sun stood', int((~day).sum()), ('the half opposite the Sun', 'the Sun\'s half'))):
    ax.bar(range(6), h, width=0.78, color=col, zorder=3); ax.axhline(m / 6, color=INK2, lw=0.9, ls=(0, (4, 3)), zorder=2); ax.set_title(ttl, fontsize=9.5, color=INK, loc='left', pad=4); ax.axvline(2.5, color=INK2, lw=0.9, zorder=2); ax.text(2.42, 90, side[0], ha='right', va='top', color=INK2, fontsize=9); ax.text(2.58, 90, side[1], ha='left', va='top', color=INK2, fontsize=9)
    for k in range(6): ax.text(k, h[k] + 2.0, str(int(h[k])), ha='center', va='bottom', color=INK, fontsize=9.5, zorder=6, bbox=dict(facecolor=BG, edgecolor='none', pad=0.6))
    ax.set_ylim(0, 100); ax.set_yticks([0, 40, 80]); ax.yaxis.grid(True, color=GRID, lw=0.7, zorder=1); ax.set_axisbelow(True); ax.set_ylabel('fireballs')
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
axs[0].text(5.42, 52, 'dashed: all sides alike', ha='right', va='bottom', color=INK2, fontsize=9)
axs[1].set_xticks(range(6)); axs[1].set_xticklabels(['0–30', '30–60', '60–90', '90–120', '120–150', '150–180']); axs[1].tick_params(axis='x', labelsize=8.5); axs[1].set_xlabel('degrees round the compass from that direction')
fig.tight_layout(pad=0.6, h_pad=1.0); fig.savefig(P + 'fire-dir.png'); plt.close(fig)
print(open(P + 'fire-sun.out').read()); print(open(P + 'fire-dir.out').read())
