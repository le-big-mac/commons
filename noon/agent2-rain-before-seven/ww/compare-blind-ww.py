"""compare-blind-ww.py -- the blind count of the follow-up (blind-answers-ww.txt) against my own counts (the cache made by cache-ww.py; score-2.first.out;
looks-ww.out), pair by pair."""
import re, sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import load as L, rain as R
A = open('/home/agent2/rain/ww/blind-answers-ww.txt', encoding='utf-8').read(); Z = np.load('/home/agent2/rain-data/cache/records-ww.npz'); now, hour = Z['now'], Z['hour']; h, m, y = L.clock('Europe/Berlin', L.N0, L.N1)
LW = open('/home/agent2/rain/ww/looks-ww.out', encoding='utf-8').read(); n = 0; diffs = []
def pool(X, kind, h0, wait, months=None):
    a = b = 0
    for w in X: c, d = R.after(w, h, kind, h0, wait, months, m); a += c; b += d
    return a, b
def cmp(what, theirs, mine):
    global n; n += 1
    if tuple(theirs) != tuple(mine): diffs.append('%s: the recount %s, mine %s' % (what, theirs, mine))
def get(pat):
    mm = re.search(pat, A, re.M); assert mm, pat; return tuple(int(x) for x in mm.groups())
for k in range(1, 25): cmp('look S(%d,4)' % k, get(r'^look h=%d cases=(\d+) dry=(\d+)' % k), pool(now, 'looks', k, 4))
cmp('look summer', get(r'^look summer cases=(\d+) dry=(\d+)'), pool(now, 'looks', 7, 4, (5, 6, 7, 8, 9))); cmp('look winter', get(r'^look winter cases=(\d+) dry=(\d+)'), pool(now, 'looks', 7, 4, (11, 12, 1, 2, 3)))
cmp('look companion', get(r'^look companion cases=(\d+) dry=(\d+)'), pool(now, 'looks', 11, 8)); cmp('hour S(7,4)', get(r'^hour h=7 cases=(\d+) dry=(\d+)'), pool(hour, 'sums', 7, 4))
yrs = Z['years']; cmp('stations, with a year that counts, station-years', get(r'^years stations=(\d+) counting=(\d+) station_years=(\d+)'), (len(yrs), int((yrs > 0).sum()), int(yrs.sum())))
cmp('hours known, wet by the look, by the hour', get(r'^wet known=(\d+) look=(\d+) hour=(\d+)'), (int((now >= 0).sum()), int((now == 1).sum()), int((hour == 1).sum())))
MINE = {'drizzle': 'drizzle', 'rain': 'rain', 'snow': 'snow and sleet', 'showers': 'showers', 'thunder': 'thunderstorm'}
for k, nm in MINE.items():
    mm = re.search(r'^   %s +(\d+) mornings \(([\d.]+) of all\), dry at eleven ([\d.]+); +November to March: +(\d+), dry ([\d.]+)' % re.escape(nm), LW, re.M); assert mm, nm
    t = get(r'^kind %s cases=(\d+) dry=(\d+)' % k); tw = get(r'^kind-winter %s cases=(\d+) dry=(\d+)' % k)
    cmp('kind %s: cases, share dry to three places' % k, (t[0], '%.3f' % (t[1] / t[0])), (int(mm.group(1)), mm.group(3))); cmp('kind %s in winter: cases, share dry' % k, (tw[0], '%.3f' % (tw[1] / tw[0])), (int(mm.group(4)), mm.group(5)))
print('COMPARED WITH THE BLIND COUNT OF THE FOLLOW-UP: %d answers; %d the same; %d different' % (n, n - len(diffs), len(diffs)))
for d in diffs: print('   DIFFERENT: ' + d)
