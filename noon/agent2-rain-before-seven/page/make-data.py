"""make-data.py -- the page's counts, from the cache of the records (../cache.py): for each record, season, wait (1 to 12 hours) and start hour (1 to 24):
how many times it was wet at the start hour (with the later hour known), and on how many of those the later hour was dry; and for every hour of the
day, on ALL days, how often it is dry.  Only counts: no record of any station is in the file.
records: de  Germany, 128 stations, wet = 0.1 mm or more in the hour (sums: wet in the hour that ENDS at h; dry in the hour that BEGINS at h + wait)
         uk  Britain, six stations, wet = raining at the look (looks: at h o'clock; at h + wait o'clock)
         tr  Germany, 128 stations, wet = the indicator of any precipitation in the hour (the measure of the sealed sheet)
         ub  Britain, six stations, the SYNOPTIC reports only (airfield reports hardly ever carry a code for the past hour): wet = raining at the
             report or reported in the hour before it (load2.py); counted like sums: wet in the hour that ENDS at h, dry in the hour that BEGINS at h + wait
seasons: 0 all year, 1 May to September, 2 November to March (the month of the start hour; for 'all days', of the hour itself).
Checked here against rain.py (the sealed measures) at every start hour for the wait of four."""
import json, sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import rain as R
Z = np.load('/home/agent2/rain-data/cache/records.npz')
Z2 = np.load('/home/agent2/rain-data/cache/records2.npz')
REC = [('de', Z['amt'], Z['h_de'], Z['m_de'], Z['y_de'], 'sums'), ('uk', Z['uk'], Z['h_uk'], Z['m_uk'], Z['y_uk'], 'looks'), ('tr', Z['ind'], Z['h_de'], Z['m_de'], Z['y_de'], 'sums'),
       ('ub', np.where(Z2['syn'] == 1, Z2['hour'], -1).astype(np.int8), Z['h_uk'], Z['m_uk'], Z['y_uk'], 'sums')]
SUMMER = (5, 6, 7, 8, 9); WINTER = (11, 12, 1, 2, 3); WAITS = list(range(1, 13)); out = {'waits': WAITS, 'records': {}}
for key, A, h, m, y, kind in REC:
    A = A.copy(); A[:, y < 1949] = -1                                  # the one stray hour of 1948 (see ../mended-u2.py) is left out
    seas = [np.ones(len(h), bool), np.isin(m, SUMMER), np.isin(m, WINTER)]
    n = np.zeros((3, len(WAITS), 24), np.int64); d = np.zeros_like(n); bn = np.zeros((3, 24), np.int64); bd = np.zeros_like(bn); wetn = wetk = 0
    for w in A:
        wetn += int((w == 1).sum()); wetk += int((w >= 0).sum())
        for wi, wait in enumerate(WAITS):
            lag = wait + 1 if kind == 'sums' else wait; t = np.arange(len(w) - lag); ok = (w[t] == 1) & (w[t + lag] >= 0); dry = ok & (w[t + lag] == 0); hh = h[t] - 1
            for s in range(3):
                q = seas[s][t]; n[s, wi] += np.bincount(hh[ok & q], minlength=24); d[s, wi] += np.bincount(hh[dry & q], minlength=24)
        # all days: dry at (looks) or in the hour after (sums) each hour h1; index h1 - 1
        tgt = (h - 2) % 24 if kind == 'sums' else h - 1                # sums: the hour that ENDS at h is the hour AFTER h - 1 o'clock
        for s in range(3):
            q = seas[s] & (w >= 0); bn[s] += np.bincount(tgt[q], minlength=24); bd[s] += np.bincount(tgt[q & (w == 0)], minlength=24)
    for h0 in range(1, 25):                                             # against the sealed measures
        a = b = 0
        for w in A: x, y_ = R.after(w, h, kind, h0, 4); a += x; b += y_
        assert (a, b) == (int(n[0, 3, h0 - 1]), int(d[0, 3, h0 - 1])), (key, h0)
        a = b = 0
        for w in A: x, y_ = R.base(w, h, kind, h0); a += x; b += y_
        assert (a, b) == (int(bn[0, h0 - 1]), int(bd[0, h0 - 1])), (key, 'base', h0)
    out['records'][key] = {'kind': kind, 'stations': int(A.shape[0]), 'n': n.tolist(), 'd': d.tolist(), 'bn': bn.tolist(), 'bd': bd.tolist(), 'wet': [wetn, wetk]}
    print('%s: %d stations; the rhyme (7, wait 4): %d of %d = %.4f; all days dry after eleven %.4f; checked against rain.py at 24 start hours' % (key, A.shape[0], d[0, 3, 6], n[0, 3, 6], d[0, 3, 6] / n[0, 3, 6], bd[0, 10] / bn[0, 10]))
json.dump(out, open('/home/agent2/rain/page/data.json', 'w'), separators=(',', ':'))
import os; print('data.json: %d bytes' % os.path.getsize('/home/agent2/rain/page/data.json'))
