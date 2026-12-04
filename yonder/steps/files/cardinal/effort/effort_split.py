"""agent3, 4 Dec 2026.  AFTERWARDS (not sealed): the share of November checklists that give 4 hours or more, with
the sites' levels taken out, in the quiet site-winters and in the others (the split of ../watchers/restrict.py:
quiet = none of the eight birds of passage on any of the site's checklists from November to February), each box;
and with November 2012 and 2013 left aside for the half-days (a break in that entry); and both measures in the
eleven Novembers 1997 to 2007, when the birds of passage came in the odd years.  The Novembers of 2008 to
2022 on the even foot and the step.  Prints counts only.     usage: effort_split.py IN.npz OUT.json"""
import sys, json, numpy as np
D = np.load(sys.argv[1], allow_pickle=False); names = [str(x) for x in D['names']]
PASS = ['red-breasted nuthatch', 'pine siskin', 'redpoll', 'evening grosbeak', 'purple finch', 'pine grosbeak', 'red crossbill', 'white-winged crossbill']; mask = sum(1 << names.index(b) for b in PASS)
key = D['site'].astype(np.int64) * 10000 + D['winter'].astype(np.int64); has = (D['birds'] & mask) != 0; u, inv = np.unique(key, return_inverse=True); quiet = ~(np.bincount(inv, weights=has) > 0)[inv]
W = list(range(1994, 2024)); nov = (D['month'] == 11) & (D['winter'] >= 1994) & (D['winter'] <= 2023); out = {}
def feet(s, a=2008, c=2022, skip=()):
    T = {w: s[w] - (s[w - 1] + s[w + 1]) / 2 for w in range(a, c + 1) if w not in skip}; ev = lambda w: (T[w] > 0) if w % 2 == 0 else (T[w] < 0)
    return [int(sum(ev(w) for w in T)), len(T), float(sum((1 if w % 2 == 0 else -1) * T[w] for w in T) / len(T)), ''.join('E' if ev(w) else 'o' for w in sorted(T))]
def within(y, s, w):
    u, si = np.unique(s, return_inverse=True); wi = w - W[0]; nS, nW = len(u), len(W)
    N = np.zeros((nS, nW)); np.add.at(N, (si, wi), 1.0); ns = N.sum(1); ys = np.bincount(si, weights=y, minlength=nS) / ns
    A = np.diag(N.sum(0)) - (N / ns[:, None]).T @ N; b = np.bincount(wi, weights=y, minlength=nW) - N.T @ ys
    beta = np.linalg.lstsq(A, b, rcond=None)[0]; return {W[i]: float(beta[i]) for i in range(nW)}
for box, inbox in (('north', D['south'] == 0), ('south', D['south'] == 1)):
    out[box] = {}
    for tag, sel in (('all', inbox & nov), ('quiet', inbox & nov & quiet), ('others', inbox & nov & ~quiet)):
        s, w, e, h = D['site'][sel], D['winter'][sel].astype(int), D['effort'][sel], D['half'][sel].astype(float); ok = np.isfinite(e) & (e > 0); lg = 100.0 * (e >= 4.0)
        L = within(lg[ok], s[ok], w[ok]); Hh = within(h, s, w); o = {'checklists': int(sel.sum()), 'long_within': feet(L), 'half_within': feet(Hh), 'half_within_but_2012_2013': feet(Hh, skip=(2012, 2013)), 'long_mean_2008_2022': float(lg[ok & (w >= 2008) & (w <= 2022)].mean()), 'long_within_1997_2007': feet(L, 1997, 2007), 'half_within_1997_2007': feet(Hh, 1997, 2007), 'long_within_2001_2007': feet(L, 2001, 2007), 'long_standings': {str(y): round(L[y] - (L[y - 1] + L[y + 1]) / 2, 6) for y in range(1995, 2023)}}; out[box][tag] = o
        print('%s %-6s %7d checklists | 4 hours or more, sites\' levels out: %2d of %d, step %+.2f (of %.1f) %s | half-days: %2d of %d, %+.3f; without 2012 and 2013: %2d of %d, %+.3f' % (box, tag, o['checklists'], o['long_within'][0], o['long_within'][1], o['long_within'][2], o['long_mean_2008_2022'], o['long_within'][3], o['half_within'][0], o['half_within'][1], o['half_within'][2], o['half_within_but_2012_2013'][0], o['half_within_but_2012_2013'][1], o['half_within_but_2012_2013'][2]))
        print('      the eleven Novembers 1997 to 2007: 4 hours or more %2d of 11, step %+.2f %s | half-days %2d of 11, %+.3f %s' % (o['long_within_1997_2007'][0], o['long_within_1997_2007'][2], o['long_within_1997_2007'][3], o['half_within_1997_2007'][0], o['half_within_1997_2007'][2], o['half_within_1997_2007'][3]))
        if tag == 'all': print('      standings of the 4-hours share, by November: ' + ' '.join('%s:%+.1f' % (y[2:], v) for y, v in o['long_standings'].items()))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
