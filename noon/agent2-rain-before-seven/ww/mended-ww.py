"""mended-ww.py -- the second sheet's lines scored again with the year 1990 left out.  The blind count found (blind-ww-report.md, points 1 and 2) that
from July 1990 the files write the code -1 where the reports of the 1980s wrote 'nothing to report' (code 0): from then on the hours that are simply
fine have no code, and the hours with a code are mostly the wet ones.  My rule about years (6,000 hours with a code) let 1990 through at 18 stations,
with its second half of the new kind.  By the sheet's clause the lines are scored twice: as sealed (score-2.first.out) and here, with 1990 unknown."""
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import load as L, rain as R
Z = np.load('/home/agent2/rain-data/cache/records-ww.npz'); h, m, y = L.clock('Europe/Berlin', L.N0, L.N1)
now = Z['now'].copy(); hour = Z['hour'].copy(); st = int(((now[:, y == 1990] >= 0).sum(1) > 0).sum()); now[:, y == 1990] = -1; hour[:, y == 1990] = -1
def pool(A, kind, h0, wait, months=None):
    n = d = 0
    for w in A: a, b = R.after(w, h, kind, h0, wait, months, m); n += a; d += b
    return n, d
sh = lambda nd: nd[1] / nd[0] if nd[0] else float('nan'); out = []
T = [pool(now, 'looks', h0, 4) for h0 in range(1, 25)]; s = [sh(x) for x in T]; x = pool(hour, 'sums', 7, 4); a = pool(now, 'looks', 7, 4, (5, 6, 7, 8, 9)); b = pool(now, 'looks', 7, 4, (11, 12, 1, 2, 3)); c = pool(now, 'looks', 11, 8)
print('1990 left out (it had counted at %d stations).' % st)
for name, ok, words in (('W1 LOOK', 0.56 <= s[6] <= 0.68, '%d of %d = %.3f (asked: 0.56 to 0.68)' % (T[6][1], T[6][0], s[6])), ('W2 HOUR', 0.42 <= sh(x) <= 0.54, '%d of %d = %.3f (asked: 0.42 to 0.54)' % (x[1], x[0], sh(x))),
                        ('W3 SEVEN', s[6] - np.mean(s) > 0, 'seven %.3f less the mean of the 24 hours %.3f: %+.3f (asked: above nought)' % (s[6], np.mean(s), s[6] - np.mean(s))),
                        ('W4 SUMMER', sh(a) - sh(b) >= 0.03, 'May to September %.3f, November to March %.3f: %+.3f (asked: +0.03 or more)' % (sh(a), sh(b), sh(a) - sh(b))),
                        ('W5 COMPANION', sh(c) >= 0.65, '%d of %d = %.3f (asked: 0.65 or more)' % (c[1], c[0], sh(c))), ('W6 GAP', s[6] - sh(x) >= 0.10, 'the look %.3f less the hour %.3f: %.3f (asked: 0.10 or more)' % (s[6], sh(x), s[6] - sh(x)))):
    out.append('H' if ok else 'F'); print('%-13s %s: %s' % (name, 'HELD' if ok else 'FAILED', words))
print('SCORE, MENDED: ' + ' '.join(out)); first = [l for l in open('/home/agent2/rain/ww/score-2.first.out') if l.startswith('SCORE: ')][0].split()[1:]
print('AS SEALED:     ' + ' '.join(first)); print('held both ways: %d; failed both ways: %d; differing: %d' % (sum(1 for p, q in zip(first, out) if p == q == 'H'), sum(1 for p, q in zip(first, out) if p == q == 'F'), sum(1 for p, q in zip(first, out) if p != q)))
