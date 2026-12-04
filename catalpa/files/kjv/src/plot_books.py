# Picture: book by book, how many more verses in a hundred begin with And in the 1611 King James than in Geneva and than in the Bishops' Bible
# (verses whose Hebrew begins with "and", outside the pairs: the units of the second sheet).
# usage: python -I plot_books.py   -> ~/kjv/page/img/kjv-and.png and .out
# Reads the counts by book in ~/kjv/begin/after_begin3.out (part 1) and checks them against the sealed ~/kjv/begin/score_begin.out.
import os, re
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE, ORANGE, INK, INK2, GRID, BG = '#2a78d6', '#eb6834', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb'
HOME = os.path.expanduser('~'); S = open(HOME + '/kjv/begin/score_begin.out', encoding='utf-8').read(); C = open(HOME + '/kjv/begin/after_begin3.out', encoding='utf-8').read()
NAME = {'Gen': 'Genesis', 'Exod': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy', 'Josh': 'Joshua', 'Judg': 'Judges', 'Ruth': 'Ruth', '1Sam': '1 Samuel', '2Sam': '2 Samuel', '1Kgs': '1 Kings', '2Kgs': '2 Kings',
        '1Chr': '1 Chronicles', '2Chr': '2 Chronicles', 'Ezra': 'Ezra', 'Neh': 'Nehemiah', 'Esth': 'Esther', 'Job': 'Job', 'Ps': 'Psalms', 'Eccl': 'Ecclesiastes', 'Isa': 'Isaiah', 'Jer': 'Jeremiah', 'Ezek': 'Ezekiel', 'Dan': 'Daniel', 'Hos': 'Hosea', 'Amos': 'Amos', 'Zech': 'Zechariah'}
R = [(m.group(1), m.group(2), int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(6))) for m in re.finditer(r'^\s+(\S+) ([WCO]) (\d+) (\d+) (\d+) (\d+)$', C[C.index('1. BY BOOK'):C.index('2. WHERE')], re.M)]
assert len(R) == 27 and all(r[0] in NAME for r in R), len(R)
sealed = {m.group(1): (int(m.group(2)), m.group(3), m.group(4), m.group(5)) for m in re.finditer(r'^\s+(\S+)\s+[WCO]\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+[+-][\d.]+\s+[+-][\d.]+$', S, re.M)}
for bk, co, n, k, g, b in R: assert sealed[bk] == (n, f'{k / n:.3f}', f'{g / n:.3f}', f'{b / n:.3f}'), (bk, sealed[bk], n, k, g, b)        # the counts are the sealed table's
HEAD = {'W': 'The Westminster company: Genesis to 2 Kings', 'C': 'The Cambridge company: 1 Chronicles to the Song', 'O': 'The Oxford company: Isaiah to Malachi'}
rh = 0.185; gh = 0.3; top = 1.42; W = 4.0; H = top + len(R) * rh + 3 * gh + 0.5; fig = plt.figure(figsize=(W, H), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')
x0, x1, lo, hi = 1.22, 3.84, -25.0, 50.0; X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
fig.text(0.02, 0.994, 'How much oftener the King James begins with "And"', fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.994 - 0.2 / H, 'than two older Bibles do: more or fewer verses in 100', fontsize=8.5, color=INK2, va='top')
yl = H - 0.62
ax.plot([0.12], [yl], marker='o', ms=6, color=ORANGE, markeredgecolor=BG, markeredgewidth=0.6); ax.text(0.22, yl, 'than the Geneva Bible (1560)', fontsize=8.5, color=INK2, va='center')
ax.plot([0.12], [yl - 0.2], marker='o', ms=7.5, color='none', markeredgecolor=INK, markeredgewidth=0.9); ax.text(0.22, yl - 0.2, "than the Bishops' Bible (1568), which it revised", fontsize=8.5, color=INK2, va='center')
ax.plot([0.06, 0.18], [yl - 0.4, yl - 0.4], color=BLUE, lw=1.6, solid_capstyle='butt'); ax.text(0.22, yl - 0.4, 'no difference: as many as that Bible', fontsize=8.5, color=INK2, va='center')
y = H - top; ybot = y - len(R) * rh - 3 * gh
for v in (-25, 25, 50): ax.plot([X(v)] * 2, [y + 0.02, ybot], color=GRID, lw=0.7, zorder=0)
for v in (-25, 0, 25, 50): ax.text(X(v), y + 0.05, f'{v:+d}' if v else '0', fontsize=8.5, color=INK2, ha='center', va='bottom')
ax.plot([X(0)] * 2, [y + 0.02, ybot], color=BLUE, lw=1.4, zorder=1)
rec = []; last = None
for bk, co, n, k, g, b in R:
    if co != last: y -= gh; ax.text(0.06, y + 0.07, HEAD[co], fontsize=8.5, color=INK, ha='left', va='center', bbox=dict(facecolor=BG, edgecolor='none', pad=1.2), zorder=6); last = co; rec.append(HEAD[co])
    yy = y - rh / 2; y -= rh; dg = 100 * (k - g) / n; db = 100 * (k - b) / n
    ax.text(x0 - 0.1, yy, NAME[bk], fontsize=8.5, color=INK2, ha='right', va='center')
    ax.plot([X(dg)], [yy], marker='o', ms=6, color=ORANGE, markeredgecolor=BG, markeredgewidth=0.6, zorder=3); ax.plot([X(db)], [yy], marker='o', ms=7.5, color='none', markeredgecolor=INK, markeredgewidth=0.9, zorder=4)
    rec.append(f'   {NAME[bk]:14s} {n:5d} verses; begin with And: King James {k}, Geneva {g}, the Bishops\' {b}; the King James has {dg:+.1f} in a hundred against Geneva and {db:+.1f} against the Bishops\'')
ax.text(0.06, ybot - 0.1, 'Each row is a book with 40 such verses or more. A mark on', fontsize=8.5, color=INK2, ha='left', va='top')
ax.text(0.06, ybot - 0.27, 'the blue line: the King James has as many as that Bible.', fontsize=8.5, color=INK2, ha='left', va='top')
fig.savefig(HOME + '/kjv/page/img/kjv-and.png', facecolor=BG)
open(HOME + '/kjv/page/img/kjv-and.out', 'w').write('books drawn: ' + str(len(R)) + ' (those with 40 units or more); the counts are those of the sealed score_begin.out\n' + '\n'.join(rec) + '\n')
print(open(HOME + '/kjv/page/img/kjv-and.out').read())
