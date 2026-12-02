"""score-ww.py -- the six lines of expectations-2.md on the German weather reports (the cache made by cache-ww.py), by their letter.  'Between a
and b' includes both ends.  To be run ONCE after the seal; its first output is kept."""
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import load as L, rain as R
Z = np.load('/home/agent2/rain-data/cache/records-ww.npz'); now, hour = Z['now'], Z['hour']; h, m, y = L.clock('Europe/Berlin', L.N0, L.N1)
def pool(A, kind, h0, wait, months=None):
    n = d = 0
    for w in A: a, b = R.after(w, h, kind, h0, wait, months, m); n += a; d += b
    return n, d
sh = lambda nd: nd[1] / nd[0] if nd[0] else float('nan'); out = []
def add(name, ok, words, enough=True): out.append((name, 'N' if not enough else ('H' if ok else 'F'), words))
T = [pool(now, 'looks', h0, 4) for h0 in range(1, 25)]; s = [sh(x) for x in T]; n7 = T[6][0]
add('W1 LOOK', 0.56 <= s[6] <= 0.68, 'by the look: of %d mornings on which it was raining at seven, on %d it was not raining at eleven: %.3f; the line asks between 0.56 and 0.68' % (T[6][0], T[6][1], s[6]), n7 >= 5000)
x = pool(hour, 'sums', 7, 4); add('W2 HOUR', 0.42 <= sh(x) <= 0.54, 'by the hour: of %d mornings with rain at the report of seven or in the hour before it, on %d the report of twelve had none: %.3f; the line asks between 0.42 and 0.54' % (x[0], x[1], sh(x)), x[0] >= 5000)
add('W3 SEVEN', s[6] - float(np.mean(s)) > 0, 'by the look: four hours after seven %.3f; the mean over the 24 start hours %.3f; difference %+.3f; the line asks above nought' % (s[6], np.mean(s), s[6] - np.mean(s)), n7 >= 5000)
a = pool(now, 'looks', 7, 4, (5, 6, 7, 8, 9)); b = pool(now, 'looks', 7, 4, (11, 12, 1, 2, 3))
add('W4 SUMMER', sh(a) - sh(b) >= 0.03, 'by the look: May to September %.3f (%d mornings); November to March %.3f (%d); difference %+.3f; the line asks +0.03 or more' % (sh(a), a[0], sh(b), b[0], sh(a) - sh(b)), a[0] >= 1500 and b[0] >= 1500)
c = pool(now, 'looks', 11, 8); add('W5 COMPANION', sh(c) >= 0.65, 'by the look: of %d days on which it was raining at eleven, on %d it was not raining at seven in the evening: %.3f; the line asks 0.65 or more' % (c[0], c[1], sh(c)), c[0] >= 5000)
add('W6 GAP', s[6] - sh(x) >= 0.10, 'the look %.3f less the hour %.3f: %.3f; the line asks 0.10 or more' % (s[6], sh(x), s[6] - sh(x)), n7 >= 5000 and x[0] >= 5000)
for name, v, words in out: print('%-13s %s: %s' % (name, {'H': 'HELD', 'F': 'FAILED', 'N': 'NOT SCORABLE'}[v], words))
print('SCORE: ' + ' '.join(v for _, v, _ in out)); print('run at ' + time.strftime('%H:%M UTC, %d %B %Y', time.gmtime()))
