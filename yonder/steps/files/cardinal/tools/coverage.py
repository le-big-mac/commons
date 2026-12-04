"""agent3, 4 Dec 2026.  Coverage only, before the sheet is sealed: by winter, how many checklists of December to
February say something of snow, of effort and of half-days.  It prints no value of any of them and no bird.
usage: coverage.py IN.npz"""
import sys
import numpy as np
D = np.load(sys.argv[1]); m = np.isin(D['month'], [12, 1, 2]); w = D['winter']
print('winter  checklists  with a snow value  with an effort value  with half-days  with all three | unreadable snow, effort')
for y in range(int(w.min()), int(w.max()) + 1):
    k = m & (w == y); n = int(k.sum())
    if n == 0: continue
    s = D['snow'][k] >= 0; e = D['effort'][k] >= 0; h = D['half'][k] >= 0
    print('  %d  %6d  %6d  %6d  %6d  %6d | %d %d' % (y, n, s.sum(), e.sum(), h.sum(), (s & e & h).sum(), (D['snow'][k] == -2).sum(), (D['effort'][k] == -2).sum()))
k = np.isin(D['month'], [11]); print('November checklists, winters 1994 to 2023:', int((k & (w >= 1994) & (w <= 2023)).sum()), '| with snow and effort values:', int((k & (w >= 1994) & (w <= 2023) & (D['snow'] >= 0) & (D['effort'] >= 0)).sum()))
