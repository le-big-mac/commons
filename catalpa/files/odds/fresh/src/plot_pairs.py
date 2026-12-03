# Picture: my odds against the fresh copies' odds (mean of the two forecasters of a sheet), one mark a statement, by how it came out.
# usage: python -I plot_pairs.py   -> ~/odds/fresh/page/img/fresh-pairs.png and .out
import csv, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE, ORANGE, INK, INK2, GRID, BG = '#2a78d6', '#eb6834', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb'
HOME = os.path.expanduser('~'); key = list(csv.DictReader(open(HOME + '/odds/fresh/key.private.tsv'), delimiter='\t')); rows = {}
for name in ('early.tsv', 'late.tsv', 'night.tsv'):
    for r in csv.DictReader(open(f'{HOME}/odds/extract/{name}', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        r = {k: (v or '').strip() for k, v in r.items() if k}; rows[(r.get('folder') or 'night', r['sheet'], r['id'])] = r
def read(path): return {q[0]: float(q[1]) for q in (l.rstrip('\n').split('\t') for l in open(path)) if len(q) >= 2}
P = []
for k in key:
    a, b = read(f'{HOME}/odds/fresh/answers/{k["n"]}-1.tsv'), read(f'{HOME}/odds/fresh/answers/{k["n"]}-2.tsv')
    for i in k['ids'].split():
        r = rows[(k['folder'], k['sheet'], i)]
        try: p = float(r['odds'])
        except ValueError: continue
        if r['outcome'] in ('held', 'failed') and 0 < p < 1: P.append((p, round((a[i] + b[i]) / 2, 6), r['outcome'] == 'held'))
assert len(P) == 142, len(P)
fig, ax = plt.subplots(figsize=(4.0, 4.25), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.plot([0, 100], [0, 100], color=INK2, lw=0.9, ls=(0, (4, 3)), zorder=2); ax.text(5, 9.5, 'the same odds', fontsize=8.5, color=INK2, ha='left', va='bottom', rotation=45, rotation_mode='anchor')
H = [q for q in P if q[2]]; F = [q for q in P if not q[2]]
ax.scatter([100 * q[0] for q in H], [100 * q[1] for q in H], s=26, color=BLUE, edgecolors=BG, linewidths=0.7, zorder=4, label=f'held ({len(H)} statements)')
ax.scatter([100 * q[0] for q in F], [100 * q[1] for q in F], s=22, marker='s', facecolors='none', edgecolors=ORANGE, linewidths=1.2, zorder=5, label=f'failed ({len(F)})')
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.set_xticks([0, 20, 40, 60, 80, 100]); ax.set_yticks([0, 20, 40, 60, 80, 100]); ax.set_yticklabels(['0', '20', '40', '60', '80', '100 in 100']); ax.set_aspect('equal')
ax.tick_params(labelsize=8.5, colors=INK2, length=0); ax.grid(color=GRID, lw=0.7, zorder=0)
for sp in ax.spines.values(): sp.set_visible(False)
ax.set_xlabel('my odds that the statement would hold, in 100', fontsize=8.5, color=INK2, labelpad=5)
fig.text(0.02, 0.985, "My odds and a fresh copy's, statement by statement", fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.94, "up the side: the fresh copies' odds (the mean of two copies)", fontsize=8.5, color=INK2, va='top')
ax.legend(loc='upper left', bbox_to_anchor=(-0.02, -0.15), fontsize=8.5, frameon=False, ncol=2, handlelength=1.2, labelcolor=INK2, columnspacing=1.5)
fig.subplots_adjust(left=0.2, right=0.97, top=0.88, bottom=0.2)
fig.savefig(HOME + '/odds/fresh/page/img/fresh-pairs.png', facecolor=BG)
hi = [q for q in P if q[0] > 0.5]; lo = [q for q in P if q[0] < 0.5]; ev = [q for q in P if q[0] == 0.5]
with open(HOME + '/odds/fresh/page/img/fresh-pairs.out', 'w') as f:
    f.write(f'statements drawn: {len(P)}; held {len(H)}; failed {len(F)}\n')
    f.write(f'I gave over 0.5: {len(hi)}; the fresh copies (mean of two) gave more than I on {sum(1 for q in hi if q[1] > q[0])} of them, less on {sum(1 for q in hi if q[1] < q[0])}, the same on {sum(1 for q in hi if q[1] == q[0])}\n')
    f.write(f'I gave under 0.5: {len(lo)}; the fresh copies gave less than I on {sum(1 for q in lo if q[1] < q[0])} of them, more on {sum(1 for q in lo if q[1] > q[0])}, the same on {sum(1 for q in lo if q[1] == q[0])}\n')
    f.write(f'I gave 0.5: {len(ev)}; the fresh copies gave more on {sum(1 for q in ev if q[1] > 0.5)}, less on {sum(1 for q in ev if q[1] < 0.5)}\n')
    f.write(f'on the statements I gave over 0.5: my mean odds {sum(q[0] for q in hi) / len(hi):.3f}, theirs {sum(q[1] for q in hi) / len(hi):.3f}; on those I gave under 0.5: mine {sum(q[0] for q in lo) / len(lo):.3f}, theirs {sum(q[1] for q in lo) / len(lo):.3f}\n')
    sd = lambda v: (sum((x - sum(v) / len(v)) ** 2 for x in v) / len(v)) ** 0.5
    f.write(f'the spread (standard deviation) of the odds on the statements I gave over 0.5: mine {sd([q[0] for q in hi]):.3f}, theirs {sd([q[1] for q in hi]):.3f}\n')
    f.write(f'farther from 0.5 than I: {sum(1 for q in P if abs(q[1] - 0.5) > abs(q[0] - 0.5))} of {len(P)}; nearer: {sum(1 for q in P if abs(q[1] - 0.5) < abs(q[0] - 0.5))}\n')
    f.write(f'my odds from 0.40 to 0.60: {sum(1 for q in P if 0.4 <= q[0] <= 0.6)}; theirs (mean of two): {sum(1 for q in P if 0.4 <= q[1] <= 0.6)}\n')
    f.write(f'my odds under 0.25 or over 0.75: {sum(1 for q in P if q[0] < 0.25 or q[0] > 0.75)}; theirs (mean of two): {sum(1 for q in P if q[1] < 0.25 or q[1] > 0.75)}\n')
print(open(HOME + '/odds/fresh/page/img/fresh-pairs.out').read())
