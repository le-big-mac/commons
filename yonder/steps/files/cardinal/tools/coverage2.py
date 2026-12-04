"""agent3, 4 Dec 2026.  Is a missing snow entry a matter of the site (the form it used) or of the weather?  Coverage
only, before the sheet is sealed: (1) by month, the share of checklists that carry a snow entry; (2) of the sites
with four or more checklists in a winter's December to February, how many have an entry on all, on none, on some.
It prints no snow value and no bird.     usage: coverage2.py IN.npz"""
import sys
import numpy as np
D = np.load(sys.argv[1]); w = D['winter'].astype(int); mo = D['month']; has = D['snow'] >= 0; site = D['site']
for a, b in ((1989, 1993), (1994, 1996), (1997, 2000), (2001, 2004), (2005, 2012), (2013, 2023)):
    k = (w >= a) & (w <= b); line = []
    for m in (11, 12, 1, 2, 3, 4):
        kk = k & (mo == m); line.append('%s %.2f' % ({11: 'Nov', 12: 'Dec', 1: 'Jan', 2: 'Feb', 3: 'Mar', 4: 'Apr'}[m], has[kk].mean()))
    kk = k & np.isin(mo, [12, 1, 2]); key = site[kk].astype(np.int64) * 10000 + w[kk]; u, inv = np.unique(key, return_inverse=True)
    n = np.bincount(inv); h = np.bincount(inv, weights=has[kk]); big = n >= 4
    print('%d-%d  share with a snow entry: %s | site-winters with 4+ checklists: %d; entry on all %.2f, on none %.2f, on some %.2f' % (a, b, '  '.join(line), big.sum(), (h[big] == n[big]).mean(), (h[big] == 0).mean(), ((h[big] > 0) & (h[big] < n[big])).mean()))
