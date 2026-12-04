# Picture: the pairs of spellings that follow the three words most strongly, each with the form that goes with each side and the size of its beta.
# A hollow dot marks a pair that is not in the stricter list of after_perm.out.
# usage: python -I plot_words.py   -> ~/folio/more/page/img/folio-words.png and .out   (reads ~/folio/more/score_more.out)
import os, re
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
BLUE, ORANGE, INK, INK2, GRID, BG, MID = '#2a78d6', '#eb6834', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb', '#b9b8b3'
HOME = os.path.expanduser('~'); S = open(HOME + '/folio/more/score_more.out', encoding='utf-8').read()
blk = S[S.index('the pairs that stand clear, largest first'):S.index('of the pairs that stand clear, beta above nought')]
R = [(m.group(1), m.group(2), float(m.group(3)), float(m.group(4)), float(m.group(5))) for m in re.finditer(r"^\s+(\S+?)/(\S+)\s+([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+)\);", blk, re.M)]
assert len(R) == 37, len(R); top = [r for r in R if abs(r[2]) >= 0.4]
PM = open(HOME + '/folio/more/after_perm.out', encoding='utf-8').read(); strict = set(re.findall(r'^\s+(\S+?/\S+)\s+[+-][\d.]+\s+[\d.]+\s+[+-][\d.]+\s+[+-][\d.]+\s+in the stricter list', PM, re.M)); assert len(strict) == 24
rh = 0.2; W, H = 4.0, 1.25 + len(top) * rh + 0.45; fig = plt.figure(figsize=(W, H), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')
xl, x0, x1, xr = 1.2, 1.32, 2.58, 2.7; y0 = H - 1.25; sc = (x1 - x0) / 1.7
fig.text(0.02, 0.992, 'The same word, two spellings', fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.992 - 0.21 / H, 'the pairs that follow the three words most closely', fontsize=8.5, color=INK2, va='top')
ax.add_patch(Rectangle((xl - 0.72, y0 + 0.47), 0.1, 0.1, facecolor=BLUE, edgecolor='none')); ax.text(xl, y0 + 0.52, 'goes with', fontsize=8.5, color=INK2, ha='right', va='center'); ax.text(xl, y0 + 0.34, 'do, go, heere', fontsize=8.5, color=INK2, ha='right', va='center')
ax.add_patch(Rectangle((xr, y0 + 0.47), 0.1, 0.1, facecolor=ORANGE, edgecolor='none')); ax.text(xr + 0.15, y0 + 0.52, 'goes with', fontsize=8.5, color=INK2, ha='left', va='center'); ax.text(xr, y0 + 0.34, 'doe, goe, here', fontsize=8.5, color=INK2, ha='left', va='center')
for v in (0, 0.5, 1.0, 1.5): ax.plot([x0 + v * sc] * 2, [y0 + 0.08, y0 - len(top) * rh], color=GRID, lw=0.7, zorder=0); ax.text(x0 + v * sc, y0 + 0.12, f'{v:g}', fontsize=8.5, color=INK2, ha='center', va='bottom')
rec = []
for j, (a, b, beta, lo, hi) in enumerate(top):
    y = y0 - (j + 0.5) * rh; left, right = (a, b) if beta > 0 else (b, a); m = abs(beta); l2, h2 = sorted((abs(lo), abs(hi)))
    ax.text(xl, y, left, fontsize=8.5, color=INK, ha='right', va='center'); ax.text(xr, y, right, fontsize=8.5, color=INK, ha='left', va='center')
    ok = f'{a}/{b}' in strict; ax.plot([x0 + l2 * sc, x0 + h2 * sc], [y, y], color=MID, lw=1.2, solid_capstyle='butt', zorder=2)
    ax.plot([x0 + m * sc], [y], marker='o', ms=4.5 if ok else 4.2, color=INK2 if ok else BG, markeredgecolor=BG if ok else INK2, markeredgewidth=0.8 if ok else 1.1, zorder=3)
    rec.append(f'{left:10s} | {right:10s}  {m:.3f} ({l2:.3f} to {h2:.3f}){"" if ok else "   hollow: not in the stricter list"}')
ax.text(0.08, y0 - len(top) * rh - 0.12, 'how closely the pair follows the three words: 0 not at all, about 1', fontsize=8.5, color=INK2, ha='left', va='top')
ax.text(0.08, y0 - len(top) * rh - 0.3, 'wholly. The bar is the range. Hollow dots fail a stricter test.', fontsize=8.5, color=INK2, ha='left', va='top')
fig.savefig(HOME + '/folio/more/page/img/folio-words.png', facecolor=BG)
open(HOME + '/folio/more/page/img/folio-words.out', 'w').write(f'pairs drawn: {len(top)} of the {len(R)} that stand clear (beta 0.4 or more in size); the form with the do-go-heere hand | the form with the doe-goe-here hand, beta in size (range)\n' + '\n'.join(rec) + '\n')
print(open(HOME + '/folio/more/page/img/folio-words.out').read())
