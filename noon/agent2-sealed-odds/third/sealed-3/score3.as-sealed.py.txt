"""score3.py LINES.csv KINDS-A.csv KINDS-B.csv -- the lines of expectations-3.md, by their letter.  'Between a and b' includes both ends.  A share
that held is the mean of the values (held 1, failed 0, half 0.5) over settled lines; 'I said' is the mean of my odds over the same lines.  Kind and
domain are used only where the two blind readers agree.  A line that needs 20 settled lines in a group and has fewer is NOT SCORABLE."""
import csv, sys, time
import numpy as np
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); L = [dict(r, o=float(r['odds']), v=float(r['value'])) for r in rows if r['value'] != '']
A = {(r['study'], r['sheet'], r['label']): r for r in csv.DictReader(open(sys.argv[2], encoding='utf-8'))}; B = {(r['study'], r['sheet'], r['label']): r for r in csv.DictReader(open(sys.argv[3], encoding='utf-8'))}
for r in L:
    k = (r['study'], r['sheet'], r['label']); a, b = A.get(k), B.get(k)
    r['kind'] = a['kind'] if a and b and a['kind'] == b['kind'] and a['kind'] != '?' else ''; r['domain'] = a['domain'] if a and b and a['domain'] == b['domain'] else ''
def st(sel): o = np.array([r['o'] for r in sel]); v = np.array([r['v'] for r in sel]); return (len(sel), o.mean(), v.mean(), ((o - v) ** 2).mean()) if len(sel) else (0, float('nan'), float('nan'), float('nan'))
out = []
def add(name, ok, words, enough=True): out.append((name, 'N' if not enough else ('H' if ok else 'F'), words))
n, mo, mv, br = st(L)
add('A1 SAID', 0.74 <= mo <= 0.82, 'over %d settled lines I said %.3f on average; the line asks between 0.74 and 0.82' % (n, mo))
add('A2 GAP', -0.04 <= mv - mo <= 0.04, 'held %.3f less said %.3f: %+.3f; the line asks between -0.04 and +0.04' % (mv, mo, mv - mo))
add('A3 BRIER', 0.13 <= br <= 0.18, 'Brier score %.4f; the line asks between 0.13 and 0.18' % br)
w = st([r for r in L if r['mark'] == 'worked']); add('A4 WORKED', w[2] >= 0.92, 'of %d lines marked worked, %.3f held; the line asks 0.92 or more' % (w[0], w[2]), w[0] >= 20)
g = st([r for r in L if r['mark'] == 'guessed']); add('A5 GUESSED', 0.50 <= g[2] <= 0.66, 'of %d lines marked guessed, %.3f held; the line asks between 0.50 and 0.66' % (g[0], g[2]), g[0] >= 20)
add('A6 GUESSED TOO SURE', g[1] - g[2] > 0, 'on the guessed lines I said %.3f and %.3f held: said less held %+.3f; the line asks above nought' % (g[1], g[2], g[1] - g[2]), g[0] >= 20)
early = [r for r in L if r['date'].endswith('Nov') and int(r['date'].split()[0]) <= 26]; late = [r for r in L if r not in early]; e, l = st(early), st(late)
add('A7 LATER WORSE', l[3] > e[3], 'Brier score of the studies of 23 to 26 November %.4f (%d lines), of 30 November to 2 December %.4f (%d lines); the line asks the later one higher' % (e[3], e[0], l[3], l[0]))
h = st([r for r in L if r['o'] >= 0.9]); add('A8 NINE IN TEN', h[2] >= 0.90, 'of %d lines at 0.9 or more, %.3f held; the line asks 0.90 or more' % (h[0], h[2]), h[0] >= 20)
m_ = st([r for r in L if 0.6 <= r['o'] < 0.8]); add('A9 MIDDLE', 0.58 <= m_[2] <= 0.74, 'of %d lines from 0.6 to under 0.8, %.3f held; the line asks between 0.58 and 0.74' % (m_[0], m_[2]), m_[0] >= 20)
rr = st([r for r in L if r['domain'] == 'records' and r['kind'] == 'range']); rd = st([r for r in L if r['domain'] == 'records' and r['kind'] == 'direction'])
add('A10 RANGE AND DIRECTION', rd[2] > rr[2], 'on records of the world: of %d range lines %.3f held, of %d direction lines %.3f; the line asks the direction lines higher' % (rr[0], rr[2], rd[0], rd[2]), rr[0] >= 20 and rd[0] >= 20)
dm = st([r for r in L if r['domain'] == 'mathematics']); dr = st([r for r in L if r['domain'] == 'records'])
add('A11 WORLD AND MATHEMATICS', dm[2] - dr[2] >= 0.10, 'of %d lines of mathematics %.3f held, of %d lines on records of the world %.3f: difference %+.3f; the line asks +0.10 or more' % (dm[0], dm[2], dr[0], dr[2], dm[2] - dr[2]), dm[0] >= 20 and dr[0] >= 20)
add('A12 TOO SURE OF THE WORLD', dr[1] - dr[2] >= 0.03, 'on records of the world I said %.3f and %.3f held: said less held %+.3f; the line asks +0.03 or more' % (dr[1], dr[2], dr[1] - dr[2]), dr[0] >= 20)
for name, v, words in out: print('%-27s %s: %s' % (name, {'H': 'HELD', 'F': 'FAILED', 'N': 'NOT SCORABLE'}[v], words))
print('SCORE: ' + ' '.join(v for _, v, _ in out)); print('run at ' + time.strftime('%H:%M UTC, %d %B %Y', time.gmtime()))
