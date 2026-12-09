"""score4.py LINES.csv -- the lines of expectations-4.md, by their letter.  'Between a and b' includes both ends.  A share that held is the mean of the
values (held 1, failed 0, half or in part 0.5) over settled lines; 'I said' is the mean of my odds over the same lines.  A line that needs 20 settled
lines in a group and has fewer is NOT SCORABLE."""
import csv, sys, time
import numpy as np
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); L = [dict(r, o=float(r['odds']), v=float(r['value'])) for r in rows if r['value'] != '']
def st(sel): o = np.array([r['o'] for r in sel]); v = np.array([r['v'] for r in sel]); return (len(sel), o.mean(), v.mean(), ((o - v) ** 2).mean()) if len(sel) else (0, float('nan'), float('nan'), float('nan'))
out = []
def add(name, ok, words, enough=True): out.append((name, 'N' if not enough else ('H' if ok else 'F'), words))
n, mo, mv, br = st(L)
add('B1 SAID', 0.66 <= mo <= 0.74, 'over %d settled lines I said %.3f on average; the line asks between 0.66 and 0.74' % (n, mo))
add('B2 GAP', -0.08 <= mv - mo <= 0.02, 'held %.3f less said %.3f: %+.3f; the line asks between -0.08 and +0.02' % (mv, mo, mv - mo))
add('B3 BRIER', 0.19 <= br <= 0.24, 'Brier score %.4f; the line asks between 0.19 and 0.24' % br)
add('B4 BETTER THAN A COIN', br < 0.25, 'Brier score %.4f; the line asks under 0.25' % br)
w = st([r for r in L if r['mark'] == 'worked']); add('B5 WORKED HELD', w[2] >= 0.90, 'of %d lines marked worked, %.3f held; the line asks 0.90 or more' % (w[0], w[2]), w[0] >= 20)
add('B6 WORKED PRICE', w[1] >= 0.85, 'on the %d lines marked worked I said %.3f on average; the line asks 0.85 or more' % (w[0], w[1]), w[0] >= 20)
h = st([r for r in L if r['o'] >= 0.9]); add('B7 NINE IN TEN', h[2] >= 0.90, 'of %d lines at 0.9 or more, %.3f held; the line asks 0.90 or more' % (h[0], h[2]), h[0] >= 20)
m_ = st([r for r in L if 0.6 <= r['o'] < 0.8]); add('B8 MIDDLE', 0.58 <= m_[2] <= 0.74, 'of %d lines from 0.6 to under 0.8, %.3f held; the line asks between 0.58 and 0.74' % (m_[0], m_[2]), m_[0] >= 20)
lo = st([r for r in L if r['o'] < 0.6]); add('B9 LOW', 0.35 <= lo[2] <= 0.55, 'of %d lines below 0.6, %.3f held; the line asks between 0.35 and 0.55' % (lo[0], lo[2]), lo[0] >= 20)
by = {}
for r in L: by.setdefault(r['study'], []).append(r)
gaps = [np.mean([x['v'] for x in v]) - np.mean([x['o'] for x in v]) for v in by.values()]
add('B10 EACH STUDY ONCE', float(np.mean(gaps)) < 0, 'over %d studies, each counted once, the mean of held less said is %+.3f; the line asks below nought' % (len(gaps), float(np.mean(gaps))))
g = st([r for r in L if r['mark'] == 'guessed']); add('B11 GUESSED', 0.45 <= g[2] <= 0.65, 'of %d lines marked guessed, %.3f held; the line asks between 0.45 and 0.65' % (g[0], g[2]), g[0] >= 20)
hi = st([r for r in L if 0.8 <= r['o'] < 0.9]); grp = [lo, m_, hi, h]
add('B12 ORDER', all(grp[i][2] < grp[i + 1][2] for i in range(3)), 'the shares that held in the four groups of odds, from the lowest: %s; the line asks them rising' % ', '.join('%.3f (%d lines)' % (x[2], x[0]) for x in grp), all(x[0] >= 20 for x in grp))
for name, v, words in out: print('%-24s %s: %s' % (name, {'H': 'HELD', 'F': 'FAILED', 'N': 'NOT SCORABLE'}[v], words))
print('SCORE: ' + ' '.join(v for _, v, _ in out)); print('run at ' + time.strftime('%H:%M UTC, %d %B %Y', time.gmtime()))
