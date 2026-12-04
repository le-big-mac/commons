# Picture: by stretch of books, how often the King James keeps the Bishops' Bible's word where Geneva has another: for the markers' words, and for "And" at the head of a verse.
# usage: python -I plot_stair.py   -> ~/kjv/words/page/img/kjv-keep.png and .out   (reads the rows of part 8 of ~/kjv/words/after/after4_words.out, a look made after the sealed scoring)
# Drawn again after the two readers' reports: the two dots of a row stand one above the other, each with the range it has when the row's chapters are drawn again;
# a dot is hollow if it rests on fewer than 30 verses or if more than half of its verses are one marker's.
import os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE, ORANGE, INK, INK2, GRID, BG = '#2a78d6', '#eb6834', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb'
def tint(c, f=0.55): return '#' + ''.join(f'{round(int(c[i:i + 2], 16) + f * (int(BG[i:i + 2], 16) - int(c[i:i + 2], 16))):02x}' for i in (1, 3, 5))
HOME = os.path.expanduser('~'); R = [l.rstrip('\n').split('\t') for l in open(HOME + '/kjv/words/after/after4_words.out', encoding='utf-8') if l.count('\t') == 13 and l[:2] in ('W\t', 'C\t', 'O\t')]; assert len(R) == 12, len(R)
HEAD = {'W': 'The Westminster company', 'C': 'The Cambridge company', 'O': 'The Oxford company'}
rh = 0.27; gh = 0.3; top = 1.22; off = 0.058; W = 4.0; H = top + len(R) * rh + 3 * gh + 0.86; fig = plt.figure(figsize=(W, H), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')
x0, x1 = 1.68, 3.82; X = lambda v: x0 + v / 100 * (x1 - x0)
fig.text(0.02, 0.994, "Keeping the Bishops' Bible's word", fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.994 - 0.2 / H, 'where the Geneva Bible has another; times in 100', fontsize=8.5, color=INK2, va='top')
yl = H - 0.64
ax.plot([0.12], [yl], marker='o', ms=6, color=BLUE, markeredgecolor=BG, markeredgewidth=0.6); ax.text(0.22, yl, "one of a Hebrew word's two usual English words", fontsize=8.5, color=INK2, va='center')
ax.plot([0.12], [yl - 0.2], marker='o', ms=6, color=ORANGE, markeredgecolor=BG, markeredgewidth=0.6); ax.text(0.22, yl - 0.2, '"And" at the head of a verse', fontsize=8.5, color=INK2, va='center')
y = H - top; ybot = y - len(R) * rh - 3 * gh
for v in (0, 25, 50, 75, 100): ax.plot([X(v)] * 2, [y + 0.02, ybot], color=GRID, lw=0.7, zorder=0); ax.text(X(v), y + 0.05, str(v), fontsize=8.5, color=INK2, ha='center', va='bottom')
rec = []; last = None
for co, nm, g, n, lo, hi, big, nbig, gw, nw, ga, na, alo, ahi in R:
    g, n, nbig, ga, na = int(g), int(n), int(nbig), int(ga), int(na); lo, hi, alo, ahi = float(lo), float(hi), float(alo), float(ahi)
    if co != last: y -= gh; ax.text(0.06, y + 0.07, HEAD[co], fontsize=8.5, color=INK, ha='left', va='center', bbox=dict(facecolor=BG, edgecolor='none', pad=1.2), zorder=6); last = co; rec.append(HEAD[co])
    yy = y - rh / 2; y -= rh; ax.text(x0 - 0.1, yy, nm, fontsize=8.5, color=INK2, ha='right', va='center'); notes = []
    for val, cnt, a, b, col, dy, hollow, what in ((100 * g / n, n, lo, hi, BLUE, off, n < 30 or 2 * nbig > n, 'the words'), (100 * ga / na, na, alo, ahi, ORANGE, -off, na < 30, 'And')):
        ax.plot([X(a), X(b)], [yy + dy] * 2, color=tint(col), lw=1.6, solid_capstyle='round', zorder=2)
        ax.plot([X(val)], [yy + dy], marker='o', ms=6, color=BG if hollow else col, markeredgecolor=col if hollow else BG, markeredgewidth=1.1 if hollow else 0.6, zorder=4)
        notes.append(f'{what} {val:5.1f} ({int(round(val * cnt / 100))} of {cnt}; range {a:.0f} to {b:.0f}{"; hollow" if hollow else ""}{f"; {nbig} of them {big}" if what == "the words" and 2 * nbig > n else ""})')
    rec.append(f'   {nm:26s} ' + '; '.join(notes))
for i, t in enumerate(('Each row is a stretch of books. Counted only in verses where', 'the two older Bibles differ, after the test was scored.', "Lines: the range when the row's chapters are drawn again.", 'Hollow: under 30 verses, or more than half from one word.')):
    ax.text(0.06, ybot - 0.1 - 0.17 * i, t, fontsize=8.5, color=INK2, ha='left', va='top')
fig.savefig(HOME + '/kjv/words/page/img/kjv-keep.png', facecolor=BG)
open(HOME + '/kjv/words/page/img/kjv-keep.out', 'w').write('stretches drawn: 12; times in 100 that the King James has the Bishops\' word where the Bishops\' and Geneva differ (a look made after the sealed scoring); each dot with the range it has when the row\'s chapters are drawn again\n' + '\n'.join(rec) + '\n')
print(open(HOME + '/kjv/words/page/img/kjv-keep.out').read())
