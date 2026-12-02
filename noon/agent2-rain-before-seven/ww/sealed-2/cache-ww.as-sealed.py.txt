"""cache-ww.py -- the German hourly weather reports as arrays (private: ~/rain-data/cache/records-ww.npz), by load_ww.py; and, printed, ONLY what a
sheet of expectations may know beforehand: how many stations and years count, how many hours have a code, and how often an hour is wet at all, by
decade.  Nothing here says what follows rain."""
import csv, os, sys, zipfile
import numpy as np
sys.path.insert(0, '/home/agent2/rain'); sys.path.insert(0, '/home/agent2/rain/ww')
import load as L, load_ww as W
names = []; now = []; hour = []; yrs = []; inst = np.zeros(8); allc = np.zeros(8)
h, m, y = L.clock('Europe/Berlin', L.N0, L.N1)
for r in csv.DictReader(open('/home/agent2/rain/ww/stations-ww.csv', encoding='utf-8')):
    p = os.path.join('/home/agent2/rain-data/dwd-ww', r['file'])
    a, b, kept = W.germany_ww(p); names.append(r['name']); now.append(a); hour.append(b); yrs.append(len(kept))
now = np.array(now); hour = np.array(hour)
np.savez_compressed('/home/agent2/rain-data/cache/records-ww.npz', now=now, hour=hour, names=np.array(names), years=np.array(yrs))
print('stations read: %d; with a year that counts: %d; years that count, all stations together: %d (a station: fewest %d, middle %d, most %d)' % (len(names), sum(1 for v in yrs if v), sum(yrs), min(yrs), int(np.median(yrs)), max(yrs)))
k = int((now >= 0).sum()); print('hours with a code, in the years that count: %d; wet by the look %.3f; wet by the hour (now or in the past hour) %.3f' % (k, (now == 1).sum() / k, (hour == 1).sum() / k))
for d in range(1949, 2025, 10):
    q = (y >= d) & (y < d + 10); kk = int((now[:, q] >= 0).sum())
    if kk: print('   %d to %d: stations with hours %2d; hours with a code %8d; wet by the look %.3f; by the hour %.3f' % (d, min(d + 9, 2024), int(((now[:, q] >= 0).sum(1) > 0).sum()), kk, (now[:, q] == 1).sum() / kk, (hour[:, q] == 1).sum() / kk))
s = [float(((now == 1) & (h == k)[None, :]).sum()) / ((now >= 0) & (h == k)[None, :]).sum() for k in range(1, 25)]
print('hours of the day with a code (share of all coded hours at each hour, lowest and highest): %.3f at %d, %.3f at %d' % tuple(x for x in (lambda c: (c.min() / c.sum(), 1 + int(c.argmin()), c.max() / c.sum(), 1 + int(c.argmax())))(np.array([((now >= 0) & (h == k)[None, :]).sum() for k in range(1, 25)], float))))
