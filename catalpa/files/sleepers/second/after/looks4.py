#!/usr/bin/env python3
"""looks4.py: is Leipzig the only one?  A look at the SCALE of every station's daily mean temperatures, decade by decade from 1781 to 2025, against two long
records (Hohenpeissenberg from 1781, Jena from 1821).  For a station and a decade: the spread (standard deviation) of its daily means over the spread of the
reference's on the same days.  A station by the sea or on a mountain has its own ratio; what tells a fault of scale is a CHANGE of the ratio within one
station.  So each ratio is given over the station's own middle ratio (the median of its decades), and a decade is marked where that lies outside 0.92 to 1.08
against BOTH references (against one, where only one has the days).  Made after the checker's report 131 and my looks3; not named in any sheet; a look at the
records' soundness, not at the weather."""
import os, sys, datetime as dt
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/swithin3/src')); sys.path.insert(0, os.path.expanduser('~/swithin2/src'))
import numpy as np, sw3, sw2
ids, _, Te = sw3.load_dwd(sw3.EARLY); ids2, st, _, Tl = sw2.load_all(); assert list(ids) == list(ids2)
T = np.concatenate([Te, Tl], axis=1); d0 = dt.date(1781, 1, 1); ND = T.shape[1]; assert ND == (dt.date(2025, 12, 31) - d0).days + 1
yr = np.array([(d0 + dt.timedelta(int(i))).year for i in range(ND)]); names = [st[s][0].split('(')[0].strip() for s in ids]
ref = {nm: T[[k for k, n in enumerate(names) if n.startswith(nm)][0]] for nm in ('Hohenpeißenberg', 'Jena')}
decs = list(range(1781, 2021, 10)); P = print
P('looks4.py: the scale of each station\'s daily mean temperatures, decade by decade (a decade: ten years from 1781, 1791, ...; the last from 2011 to 2025)')
flagged = []; allr = []
for k, nm in enumerate(names):
    rows = {}
    for rn, ra in ref.items():
        if nm.startswith(rn): continue
        for a in decs:
            b = a + 9 if a < 2011 else 2025; sel = (yr >= a) & (yr <= b) & ~np.isnan(T[k]) & ~np.isnan(ra)
            if sel.sum() >= 1500: rows[rn, a] = T[k][sel].std() / ra[sel].std()
    out = []
    for a in decs:
        rel = []
        for rn in ref:
            vals = [v for (r_, a_), v in rows.items() if r_ == rn]
            if (rn, a) in rows and len(vals) >= 3: rel.append(rows[rn, a] / np.median(vals))
        if rel:
            mark = all(r < 0.92 or r > 1.08 for r in rel); out.append((a, rel, mark)); allr += rel
            if mark: flagged.append((nm, a, rel))
    if out: P('   %-22s ' % nm + ' '.join('%d:%s%s' % (a, '/'.join('%.2f' % r for r in rel), '*' if mark else '') for a, rel, mark in out))
allr = np.array(allr)
P('IN ALL: %d station-decades with a ratio; of the %d ratios %d lie within 0.95 to 1.05 of the station\'s own middle and %d within 0.92 to 1.08' % (sum(1 for _ in allr) // 1, len(allr), int(np.sum((allr > 0.95) & (allr < 1.05))), int(np.sum((allr > 0.92) & (allr < 1.08)))))
P('MARKED (outside 0.92 to 1.08 against every reference that has the days): ' + ('; '.join('%s %d (%s)' % (nm, a, ', '.join('%.2f' % r for r in rel)) for nm, a, rel in flagged) if flagged else 'none'))
