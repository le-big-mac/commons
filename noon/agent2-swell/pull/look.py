import gzip, sys, numpy as np, datetime as dt
P = '/home/agent2/swell-data/ndbc/51004w2022.txt.gz'
with gzip.open(P, 'rt') as fh:
    hdr = fh.readline().split()
    freqs = np.array([float(x) for x in hdr[5:]])
    T = []; E = []
    for ln in fh:
        p = ln.split()
        if len(p) != 5 + len(freqs): continue
        t = dt.datetime(int(p[0]), int(p[1]), int(p[2]), int(p[3]), int(p[4]))
        T.append(t); E.append([float(x) for x in p[5:]])
E = np.array(E); E[E >= 999] = np.nan
t0 = dt.datetime(2022, 7, 1)
hrs = np.array([(t - t0).total_seconds() / 3600 for t in T])
sel = (hrs >= 0) & (hrs < 31 * 24)
print('freqs', freqs[:16])
print('records in July', sel.sum(), 'nan in July band', np.isnan(E[sel][:, :16]).sum())
d = np.diff(hrs[sel]); print('gaps >1.5h in July:', [(T[np.where(sel)[0][i]], d[i]) for i in np.where(d > 1.5)[0]])
print('minutes used', sorted(set(t.minute for t in np.array(T)[sel])))
# 6-hourly table July 8..28 of bins 1..15
idx = np.where(sel)[0]
print('day hh ' + ' '.join('%6.4f' % f for f in freqs[1:16]))
for i in idx:
    t = T[i]
    if t.day >= 8 and t.day <= 28 and t.hour % 6 == 0:
        print('%02d %02d ' % (t.day, t.hour) + ' '.join('%6.2f' % x for x in E[i, 1:16]))
