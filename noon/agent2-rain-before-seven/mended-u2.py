"""mended-u2.py -- a small fault of load.py, found after the seal (17:02 UTC, 2 December, while drawing years again): the first hour of the array,
00:00 UTC on 1 January 1949, is hour 24 of 31 December 1948 by my naming, so its year is 1948, and the rule 'a year counts only if ...' never looks at it.
At Heathrow that one hour holds a wet report.  It can touch only counts that start at hour 24 or end there: of the sheet's lines, U2 alone (the mean
over the 24 start hours).  By the sheet's clause the line is scored again with the hour made unknown."""
import sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import rain as R
Z = np.load('/home/agent2/rain-data/cache/records.npz'); hu, yu = Z['h_uk'], Z['y_uk']
for name, w in zip(Z['uknames'], Z['uk']):
    w2 = w.copy(); n48 = int(((yu == 1948) & (w >= 0)).sum()); w2[yu == 1948] = -1
    a = [R.share(R.after(w, hu, 'looks', h, 4)) for h in range(1, 25)]; b = [R.share(R.after(w2, hu, 'looks', h, 4)) for h in range(1, 25)]
    print('%-22s hours of 1948 with a report: %d; seven less the mean of the 24 hours: as sealed %+.4f, mended %+.4f; S(7,4) as sealed %.4f, mended %.4f' % (name, n48, a[6] - np.mean(a), b[6] - np.mean(b), a[6], b[6]))
