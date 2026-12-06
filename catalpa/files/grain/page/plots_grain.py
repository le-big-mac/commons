# The two pictures of the page on what turns a region's churches, each with a record of what it draws.   python -I plots_grain.py -> page/img/grain-squares.png, grain-crosses.png and .out
import sys, os, csv, math, collections, glob
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'roads')
import ostat, score_orient as so, score_roads as sr
BLUE, ORANGE, INK, INK2, GRID, BG = '#2a78d6', '#eb6834', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb'
# ---------------- 1. the 365 squares: the churches' direction against the turning of the lanes and tracks beyond the churches (the roads of line Q1)
sq = sr.read(); keys = sorted(sq); o = np.array([sq[k]['o'] for k in keys]); H = np.array([sq[k]['roads'] for k in keys]); R, rho, tot = sr.grain(H[:, (1, 3)][:, :, 1:].sum((1, 2))); ok = tot >= 200000.0; assert ok.sum() == 365 == len(keys)
r_ = float(np.corrcoef(o, rho)[0, 1]); w = R; b = (np.sum(w * o * rho) - np.sum(w * o) * np.sum(w * rho) / np.sum(w)) / (np.sum(w * o * o) - np.sum(w * o) ** 2 / np.sum(w)); assert abs(r_ - 0.516) < 0.0006 and abs(b - 1.088) < 0.0006
X0, X1, Y0, Y1 = -32.0, 32.0, -47.0, 47.0; assert o.min() > X0 and o.max() < X1 and rho.min() >= -45 and rho.max() <= 45
FH = 5.75; wax = 0.80; hax = wax * 4.0 * (Y1 - Y0) / (X1 - X0) / FH; fig = plt.figure(figsize=(4.0, FH), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.185, 0.075, wax, hax]); ax.set_facecolor(BG); assert 0.075 + hax < 0.9          # one scale for both axes
ax.plot([X0, X1], [X0, X1], color=INK2, lw=0.8, ls=(0, (3, 2)), zorder=1); ax.axhline(0, color=GRID, lw=0.6, zorder=0); ax.axvline(0, color=GRID, lw=0.6, zorder=0)
ax.scatter(o, rho, s=4 + 160 * R, color=BLUE, edgecolors=BG, linewidths=0.4, zorder=3)
BB = dict(facecolor=BG, edgecolor='none', alpha=0.85, pad=1.5); ax.text(X0 + 1.5, -37.5, 'dashed: roads turned\nexactly as the churches', fontsize=8.5, color=INK2, ha='left', va='top', linespacing=1.25, bbox=BB, zorder=6); ax.text(X0 + 1.5, Y1 - 1, 'up: which way its lanes\nand tracks run', fontsize=8.5, color=INK2, ha='left', va='top', linespacing=1.25, bbox=BB, zorder=6)
ax.set_xlim(X0, X1); ax.set_ylim(Y0, Y1); ax.set_xticks([-20, 0, 20]); ax.set_xticklabels(['20 south', 'east', '20 north'], fontsize=8.5, color=INK2); ax.set_yticks([-40, -20, 0, 20, 40]); ax.set_yticklabels(['40 south', '20 south', 'east', '20 north', '40 north'], fontsize=8.5, color=INK2); ax.tick_params(length=0)
for s_ in ('top', 'right', 'left', 'bottom'): ax.spines[s_].set_visible(False)
ax.set_xlabel('across: which way its churches point', fontsize=8.5, color=INK2, labelpad=3)
fig.text(0.02, 0.985, 'Where the churches are turned, the roads are too', fontsize=9.5, color=INK, va='top'); fig.text(0.02, 0.948, 'Each dot is a square of the map. Degrees north or south of', fontsize=8.5, color=INK2, va='top'); fig.text(0.02, 0.915, 'east. A larger dot: roads that keep more strictly to a cross.', fontsize=8.5, color=INK2, va='top')
fig.savefig(D + 'page/img/grain-squares.png', facecolor=BG); plt.close(fig)
quad = lambda a, b_: int((a & b_).sum()); rec = [f'dots drawn: {len(keys)} one-degree squares with 150 usable church outlines, a direction of their own and 200 km or more of lanes and tracks beyond the first ring (the roads of line Q1)',
       f'across: the churches\' direction o, from {o.min():+.1f} to {o.max():+.1f} degrees north of east; up: the turning of the roads\' cross, from {rho.min():+.1f} to {rho.max():+.1f}; dot area grows with the cross\'s strength ({R.min():.3f} to {R.max():.3f})',
       f'the two go together at {r_:+.3f}; the slope of the roads\' turning on the churches\', squares weighted by strength, is {b:+.3f} (sealed output: +0.516 and +1.088)',
       f'both north of east: {quad(o > 0, rho > 0)} squares; both south: {quad(o < 0, rho < 0)}; churches north and roads south: {quad(o > 0, rho < 0)}; churches south and roads north: {quad(o < 0, rho > 0)}',
       f'roads within 5 degrees of the churches: {int((np.abs(rho - o) <= 5).sum())}; within 10: {int((np.abs(rho - o) <= 10).sum())}; more than 20 apart: {int((np.abs(rho - o) > 20).sum())}',
       f'the third of squares with the strongest cross: middle distance of the roads from the churches {np.median(np.abs(rho - o)[R >= np.percentile(R, 100 * 2 / 3)]):.1f} degrees; the weakest third {np.median(np.abs(rho - o)[R <= np.percentile(R, 100 / 3)]):.1f}; squares with strength 0.15 or more that stand more than 20 degrees off: {int(((R >= 0.15) & (np.abs(rho - o) > 20)).sum())} of {int((R >= 0.15).sum())}; the strongest cross of all ({R.max():.3f}) stands {np.abs(rho - o)[np.argmax(R)]:.0f} degrees off',
       'the eight squares furthest from the dashed line (latitude, longitude of the south-west corner; churches, roads, strength): ' + '; '.join(f'{keys[i][0]} {keys[i][1]}: {o[i]:+.1f}, {rho[i]:+.1f}, {R[i]:.3f}' for i in np.argsort(-np.abs(rho - o))[:8])]
open(D + 'page/img/grain-squares.out', 'w').write('\n'.join(rec) + '\n'); print('\n'.join(rec))
# ---------------- 2. church by church: how far each stands from the compass cross and from the cross of its own field's roads, where the two crosses can be told apart
F = collections.defaultdict(lambda: np.zeros((4, 3, 180)))
for f in sorted(glob.glob(D + 'out/roads/*.npz')):
    if 'dev-lux' in f: continue
    z = np.load(f)
    for key, hh in zip(z['keys'].tolist(), z['H']): F[key] += hh
rows = []; seen = set()
for cn in so.COUNTRIES:
    for r in csv.DictReader(open(D + f'out/axes/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['id'] in seen or not ostat.use(r): continue
        seen.add(r['id']); key = int(math.floor(float(r['lat']) * 10)) * 100000 + int(math.floor(float(r['lon']) * 10))
        if key in F: hh = F[key][:, 1:].sum((0, 1)); Rf, rf, tf = sr.grain(hh); rows.append((float(r['az_w']), float(Rf), float(rf), float(tf)))
A = np.array(rows); az, Rf, rf, tf = (A[:, i] for i in range(4)); cc = np.abs(((az + 45.0) % 90.0) - 45.0); rr = np.abs(((az - 90.0 + rf + 45.0) % 90.0) - 45.0); k = (tf >= 20000.0) & (Rf >= 0.15) & (np.abs(rf) >= 10.0); n = int(k.sum()); assert n == 52492
E = np.arange(0, 45.1, 5.0); hc = np.histogram(cc[k], E)[0] / n * 100; hr = np.histogram(rr[k], E)[0] / n * 100; flat = 100 * 5.0 / 45.0
fig = plt.figure(figsize=(4.0, 3.45), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.12, 0.095, 0.86, 0.52]); ax.set_facecolor(BG); xm = (E[:-1] + E[1:]) / 2
ax.axhline(flat, color=INK2, lw=0.8, ls=(0, (3, 2)), zorder=1); ax.text(0.6, flat - 0.5, 'dashed: lying anyhow', fontsize=8.5, color=INK2, ha='left', va='top')
for hh, col, zo in ((hc, ORANGE, 3), (hr, BLUE, 4)): ax.plot(xm, hh, color=col, lw=2, zorder=zo); ax.plot(xm, hh, 'o', color=col, ms=6, markeredgecolor=BG, markeredgewidth=1.3, zorder=zo + 1)
ax.plot([9.5, 12.5], [hr[0] + 0.2, hr[0] + 0.2], color=BLUE, lw=2); ax.text(13.5, hr[0] + 0.2, 'from the cross of their roads', fontsize=8.5, color=INK, va='center'); ax.plot([9.5, 12.5], [hr[0] - 2.0, hr[0] - 2.0], color=ORANGE, lw=2); ax.text(13.5, hr[0] - 2.0, 'from the compass points', fontsize=8.5, color=INK, va='center')
top = max(hc.max(), hr.max()); ax.set_xlim(0, 45); ax.set_ylim(0, math.ceil(top / 5) * 5 + 1); assert top < math.ceil(top / 5) * 5 + 1; ax.set_xticks([0, 15, 30, 45]); ax.set_xticklabels(['along it', '15', '30', '45 degrees off'], fontsize=8.5, color=INK2); ax.get_xticklabels()[0].set_ha('left'); ax.get_xticklabels()[-1].set_ha('right')
yt = list(range(0, int(math.ceil(top / 5) * 5) + 1, 5)); ax.set_yticks(yt); ax.set_yticklabels([str(v) for v in yt], fontsize=8.5, color=INK2); ax.tick_params(length=0)
for s_ in ('top', 'right', 'left'): ax.spines[s_].set_visible(False)
ax.spines['bottom'].set_color(GRID); ax.yaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.text(0.02, 0.98, 'Where the roads stand off the compass, more churches', fontsize=9.5, color=INK, va='top'); fig.text(0.02, 0.925, 'lie along the roads than along the compass', fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.855, f'{n:,} churches whose map field has roads that keep to a', fontsize=8.5, color=INK2, va='top'); fig.text(0.02, 0.8, 'clear cross, 10 degrees or more off the compass. In a hundred,', fontsize=8.5, color=INK2, va='top'); fig.text(0.02, 0.745, 'how many stand so far from each (in steps of 5 degrees).', fontsize=8.5, color=INK2, va='top')
fig.savefig(D + 'page/img/grain-crosses.png', facecolor=BG); plt.close(fig)
rec = [f'churches drawn: {n} usable outlines in fields of a tenth of a degree with 20 km or more of road beyond the first ring whose fourfold strength is 0.15 or more and whose arm nearest east stands 10 degrees or more off east',
       'in a hundred, by distance from the nearer arm, in steps of 5 degrees from 0 to 45:', '   from the compass cross:  ' + ' '.join(f'{v:.1f}' for v in hc), '   from the roads\' cross:   ' + ' '.join(f'{v:.1f}' for v in hr), f'   churches lying anyhow would give {flat:.1f} in every step',
       f'mean distance from the compass cross {cc[k].mean():.2f} degrees; from the roads\' cross {rr[k].mean():.2f}; nearer to the roads\' cross {np.mean(rr[k] < cc[k]):.3f}', f'the highest point drawn {top:.1f}; frame 0 to {math.ceil(top / 5) * 5 + 1}']
open(D + 'page/img/grain-crosses.out', 'w').write('\n'.join(rec) + '\n'); print('\n'.join(rec))
