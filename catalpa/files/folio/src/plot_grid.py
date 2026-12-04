# Pictures: each page of the First Folio as a square, coloured by which spellings it uses (the share of "doe, goe, here" among its tokens of the three words); a row is a gathering of twelve pages.
# usage: python -I plot_grid.py   -> ~/folio/page/img/folio-histories.png, folio-book.png and their .out records   (reads ~/folio/out/page_index.csv, written by after_folio.py)
import csv, os, collections
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
BLUE, ORANGE, INK, INK2, GRID, BG, MID = '#2a78d6', '#eb6834', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb', '#d6d5d0'
HOME = os.path.expanduser('~'); R = list(csv.DictReader(open(HOME + '/folio/out/page_index.csv')))
def rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
def colour(x):
    a, m, b = rgb(BLUE), rgb(MID), rgb(ORANGE)
    return tuple(a[i] + (m[i] - a[i]) * x / 0.5 for i in range(3)) if x <= 0.5 else tuple(m[i] + (b[i] - m[i]) * (x - 0.5) / 0.5 for i in range(3))
G = collections.OrderedDict()
for r in R: G.setdefault(r['gathering'], []).append(r)
reg = [(g, v) for g, v in G.items() if len(v) == 12]
sec = lambda v: collections.Counter(r['section'] for r in v if r['section']).most_common(1)[0][0]
PLAY = {'jn': 'King John', 'r2': 'Richard II', '1h4': '1 Henry IV', '2h4': '2 Henry IV', 'h5': 'Henry V', '1h6': '1 Henry VI', '2h6': '2 Henry VI', '3h6': '3 Henry VI', 'r3': 'Richard III', 'h8': 'Henry VIII'}
def cells(ax, rows, x0, y0, c, gap, mid):
    n_blank = 0
    for j, (g, v) in enumerate(rows):
        for k, r in enumerate(v):
            x = x0 + k * c + (mid if k >= 6 else 0); y = y0 - (j + 1) * c
            if int(r['tokens']) < 4: ax.add_patch(Rectangle((x + gap / 2, y + gap / 2), c - gap, c - gap, facecolor=BG, edgecolor=GRID, lw=0.6)); n_blank += 1
            else: ax.add_patch(Rectangle((x + gap / 2, y + gap / 2), c - gap, c - gap, facecolor=colour(float(r['doe_goe_here'])), edgecolor='none'))
    return n_blank
def legend(ax, x, y, w, h):
    for i in range(50): ax.add_patch(Rectangle((x + w * i / 50, y), w / 50 + 0.002, h, facecolor=colour(i / 49), edgecolor='none'))
    ax.text(x, y - 0.06, 'do, go, heere', fontsize=8.5, color=INK2, ha='left', va='top'); ax.text(x + w, y - 0.06, 'doe, goe, here', fontsize=8.5, color=INK2, ha='right', va='top')
# 1. the histories
rows = [(g, v) for g, v in reg if sec(v) == 'histories']; c = 0.2; W, Hh = 4.0, 0.95 + len(rows) * c + 0.75
fig = plt.figure(figsize=(W, Hh), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, Hh); ax.axis('off')
x0 = 0.42; y0 = Hh - 0.95; mid = 0.1
nb = cells(ax, rows, x0, y0, c, 0.025, mid)
ax.plot([x0 + 6 * c + mid / 2] * 2, [y0 + 0.04, y0 - len(rows) * c - 0.04], color=INK, lw=1.0)
fig.text(0.02, 0.992, 'The history plays, page by page', fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.992 - 0.21 / Hh, 'each row a gathering of twelve pages; the line is its middle', fontsize=8.5, color=INK2, va='top')
ax.text(x0 + 3 * c, y0 + 0.07, 'pages 1 to 6', fontsize=8.5, color=INK2, ha='center', va='bottom'); ax.text(x0 + 9 * c + mid, y0 + 0.07, 'pages 7 to 12', fontsize=8.5, color=INK2, ha='center', va='bottom')
seen = set()
for j, (g, v) in enumerate(rows):
    ax.text(x0 - 0.07, y0 - (j + 0.5) * c, g, fontsize=8.5, color=INK2, ha='right', va='center')
    for r in v:
        if r['play'] in PLAY and r['play'] not in seen and int(r['page_in_gathering']) <= 12:
            new = [p for p in dict.fromkeys(q['play'] for q in v) if p in PLAY and p not in seen]
            ax.text(x0 + 12 * c + mid + 0.08, y0 - (j + 0.5) * c, ' / '.join(PLAY[p] for p in new) if len(new) == 1 else PLAY[new[-1]], fontsize=8.5, color=INK2, ha='left', va='center'); seen.update(new); break
legend(ax, x0, 0.42, 12 * c + mid, 0.09)
ax.text(x0, 0.12, 'blank: fewer than four of the words on the page', fontsize=8.5, color=INK2, ha='left', va='center')
fig.savefig(HOME + '/folio/page/img/folio-histories.png', facecolor=BG)
with open(HOME + '/folio/page/img/folio-histories.out', 'w') as f:
    f.write(f'gatherings drawn: {len(rows)} ({" ".join(g for g, _ in rows)}); pages {12 * len(rows)}; blank (fewer than four tokens) {nb}\n')
    for g, v in rows: f.write(f'{g}: ' + ' '.join('..' if int(r['tokens']) < 4 else f'{round(100 * float(r["doe_goe_here"])):d}' for r in v) + '\n')
# 2. the whole book, three sections side by side
c = 0.085; secs = [('comedies', 'Comedies'), ('histories', 'Histories'), ('tragedies', 'Tragedies')]; nmax = max(sum(1 for g, v in reg if sec(v) == s) for s, _ in secs); W, Hh = 4.0, 0.8 + nmax * c + 0.86
fig = plt.figure(figsize=(W, Hh), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, Hh); ax.axis('off'); y0 = Hh - 0.8; mid = 0.05; rec = []
for i, (s, nm) in enumerate(secs):
    rows = [(g, v) for g, v in reg if sec(v) == s]; x0 = 0.18 + i * 1.28; nb = cells(ax, rows, x0, y0, c, 0.012, mid)
    ax.plot([x0 + 6 * c + mid / 2] * 2, [y0 + 0.02, y0 - len(rows) * c - 0.02], color=INK, lw=0.8); ax.text(x0 + 6 * c + mid / 2, y0 + 0.06, f'{nm}', fontsize=8.5, color=INK2, ha='center', va='bottom'); rec.append(f'{nm}: {len(rows)} gatherings, {nb} blank pages')
fig.text(0.02, 0.992, 'The whole book: 71 gatherings of twelve pages', fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.992 - 0.21 / Hh, 'a row is a gathering, in book order; the line is its middle', fontsize=8.5, color=INK2, va='top')
legend(ax, 0.18, 0.60, 2.3, 0.08); ax.text(0.18, 0.16, 'blank: fewer than four of the words on the page', fontsize=8.5, color=INK2, ha='left', va='center')
fig.savefig(HOME + '/folio/page/img/folio-book.png', facecolor=BG)
open(HOME + '/folio/page/img/folio-book.out', 'w').write('\n'.join(rec) + '\n'); print('drawn'); print(open(HOME + '/folio/page/img/folio-histories.out').read()[:300]); print('\n'.join(rec))
