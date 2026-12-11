# plots.py: the two pictures of the Neptune page, from the runs' tables. Writes img/*.png and plots.out (every
# number drawn that the page's words lean on).
import csv, os, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from collections import defaultdict
H = os.path.expanduser; N = H('~/neptune/out/'); PG = H('~/neptunepage/img/')
BLUE, ORANGE, AQUA = '#2a78d6', '#eb6834', '#1baf7a'
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9.0, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
def load(name):
    d = defaultdict(list)
    for r in csv.DictReader(open(N + name), delimiter='\t'): d[(r['label'], float(r['shift']), r['family'])].append(r)
    return d
HI, FW, BK = load('real-hist.tsv'), load('real-fwd.tsv'), load('real-back.tsv')
off = lambda rs: np.array([float(r['off']) for r in rs if int(r['draw']) >= 0])
nn = lambda rs: float([r for r in rs if int(r['draw']) < 0][0]['off'])
out = []
# ---------- picture 1: where least squares points, the watch of 1845 ----------
LV, AD = (326 + 0 / 60) - (326 + 52 / 60), (329 + 19 / 60) - (326 + 52 / 60)      # Herschel's Outlines, article 768
rows = [('lv36', ORANGE, "Le Verrier's distance"), ('ad37', ORANGE, "Adams's distance"), ('truee', BLUE, 'the true distance,\nshape free'), ('truec', AQUA, 'the true distance,\na circle')]
fig = plt.figure(figsize=(4.0, 3.3), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.05, 0.16, 0.92, 0.80]); ax.set_facecolor(BG)
rng = np.random.default_rng(3); X0, X1 = -19.5, 9.5
ax.axvspan(-5, 5, color=GRID, alpha=0.55, lw=0); ax.axvline(0, color=INK, lw=0.8)
for k, (fam, col, lab) in enumerate(rows):
    y = len(rows) - 1 - k; o = off(HI[('main', 0.0, fam)]); inside = (o > X0) & (o < X1)
    ax.scatter(o[inside], y + rng.uniform(-0.2, 0.2, inside.sum()), s=3.2, color=col, alpha=0.45, lw=0)
    z = nn(HI[('main', 0.0, fam)]); ax.plot([z, z], [y - 0.31, y + 0.31], color=INK, lw=1.3)
    ax.text(X0 + 0.3, y + 0.36, lab.replace('\n', ' '), ha='left', va='bottom', fontsize=8.6, color=INK)
    out.append(f'picture 1, {fam}: {len(o)} drawings, {int((~inside).sum())} outside the frame ({X0} to {X1}); without noise {z:+.2f}; middle {np.median(o):+.2f}; within 5 degrees {np.mean(np.abs(o) <= 5):.3f}')
for val, y, name in ((LV, 3, 'Le Verrier, 1846'), (AD, 2, 'Adams, 1846')):
    ax.plot([val], [y - 0.42], marker='^', ms=6.5, color=INK, mec=BG, mew=0.8, clip_on=False, zorder=5)
    ax.text(val + (0.6 if val < 0 else -0.6), y - 0.47, name, ha='left' if val < 0 else 'right', va='center', fontsize=8.5, color=INK2)
    out.append(f'picture 1: {name} at {val:+.2f} degrees')
ax.text(0.15, len(rows) - 0.42, 'the planet', ha='left', va='bottom', fontsize=8.6, color=INK)
ax.text(-4.85, -0.7, 'within 5°', ha='left', va='bottom', fontsize=8.5, color=INK2)
ax.set_xlim(X0, X1); ax.set_ylim(-0.75, len(rows) - 0.05); ax.set_yticks([])
ax.set_xticks([-15, -10, -5, 0, 5]); ax.set_xticklabels(['15° behind', '10°', '5°', '0', '5° ahead'])
for s in ('top', 'left', 'right'): ax.spines[s].set_visible(False)
ax.tick_params(length=3)
fig.savefig(PG + 'neptune-1846.png', facecolor=BG); plt.close(fig)
# ---------- picture 2: the date ----------
def series(tab, lab, fam, shifts):
    ys, ms, hs, zs = [], [], [], []
    for s in shifts:
        rs = tab[(lab, float(s), fam)]; o = np.abs(off(rs)); ys.append(1847 + s); ms.append(np.median(o)); hs.append(np.mean(o <= 5)); zs.append(nn(rs))
    return np.array(ys), np.array(ms), np.array(hs), np.array(zs)
fs, bs = np.arange(0, 171, 5), np.arange(-170, 0, 5)
fig = plt.figure(figsize=(4.0, 3.2), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.10, 0.15, 0.88, 0.80]); ax.set_facecolor(BG)
CONJ = [1650.39, 1821.74, 1993.30]
for c in CONJ:      # a passing lies inside the three-year places' years when the year predicted for is between c + 5 and c + 68
    ax.axvspan(c + 5.0, c + 68.0, color=GRID, alpha=0.55, lw=0)
    if c > 1672: ax.plot([c, c], [0, 46], color=INK2, lw=0.7, ls=(0, (2, 2)))
for tab, lab, sh in ((BK, 'luck-back', bs), (FW, 'luck-fwd', fs)):
    y, m, h, z = series(tab, lab, 'lv36', sh); ax.plot(y, m, color=ORANGE, lw=2.0, solid_capstyle='round')
    y2, m2, h2, z2 = series(tab, lab, 'truec', sh); ax.plot(y2, m2, color=AQUA, lw=2.0, solid_capstyle='round')
    out.append(f'picture 2, {lab}: lv36 middle size of the miss from {m.min():.1f} to {m.max():.1f} degrees; truec from {m2.min():.1f} to {m2.max():.1f}')
y, m, h, z = series(FW, 'luck-fwd', 'lv36', [0]); ax.plot(y, m, marker='o', ms=5.5, color=ORANGE, mec=BG, mew=1.2, zorder=5)
ax.annotate('1847', (1847, m[0]), (1866, 3.4), fontsize=8.6, color=INK, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=INK2, lw=0.6, shrinkA=1, shrinkB=3))
out.append(f'picture 2: lv36 at 1847 (100 drawings): {m[0]:.1f} degrees')
ax.text(1905, 43.0, "Le Verrier's distance", color=INK, fontsize=8.6, ha='center', va='center')
ax.text(1752, 5.6, 'a circle at the\ntrue distance', color=INK, fontsize=8.6, ha='center', va='center', linespacing=1.0)
for c, t in zip(CONJ[1:], ('they pass, 1821', '1993')): ax.text(c - 2, 45.3, t, fontsize=8.5, color=INK2, ha='right', va='top', rotation=90)
ax.set_xlim(1672, 2022); ax.set_ylim(0, 46); ax.set_yticks([0, 10, 20, 30, 40]); ax.set_yticklabels(['0', '10°', '20°', '30°', '40°'])
ax.set_xticks([1700, 1750, 1800, 1850, 1900, 1950, 2000])
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.grid(axis='y', color=GRID, lw=0.6); ax.set_axisbelow(True); ax.tick_params(length=3)
ax.set_xlabel('year the planet is predicted for')
fig.savefig(PG + 'neptune-date.png', facecolor=BG); plt.close(fig)
open(H('~/neptunepage/plots.out'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
