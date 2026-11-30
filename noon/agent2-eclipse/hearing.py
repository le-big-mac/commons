"""hearing.py BAND [DAY ...] -- how well a band CARRIED, whatever the number of radios switched on.  In each ten minutes, for every sender that anybody heard
and every receiver that reported anything, if the middle of the path between them lies in a cell within 400 km of the eclipse's centre line and the path is
100 to 3,000 km long: of the sender's two-minute slots in those ten minutes (the slots in which anybody at all heard it), in how many did THIS receiver hear it?
The HEARING RATE of a stretch of time is the sum of slots heard over the sum of slots that could have been heard.  Printed against tau, the time since the
shadow passed the path's middle, ten minutes by ten minutes; and, for each day, CORE (|tau| <= 20 minutes) over REFERENCE (100 to 160 minutes away)."""
import collections, json, math, os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.expanduser('~/eclipse-data/wspr/')
CELLS = 'cells.json'
if sys.argv[1] == '--cells': CELLS = sys.argv[2]; del sys.argv[1:3]
cells = {(c['lat'], c['lon']): c['t'] for c in json.load(open(os.path.join(HERE, CELLS)))['cells']}
band = sys.argv[1]; days = sys.argv[2:] or ['2024-04-06', '2024-04-07', '2024-04-08', '2024-04-09', '2024-04-10']
def rate(day):
    tx = collections.defaultdict(dict); rx = collections.defaultdict(dict); heard = collections.defaultdict(dict)
    for l in open(DATA + 'tx-%s-%s.tsv' % (day, band), encoding='utf-8'):
        p = l.rstrip('\n').split('\t'); tx[p[0]][p[1]] = (int(p[2]), float(p[3]), float(p[4]))
    for l in open(DATA + 'rx-%s-%s.tsv' % (day, band), encoding='utf-8'):
        p = l.rstrip('\n').split('\t'); rx[p[0]][p[1]] = (float(p[3]), float(p[4]))
    for l in open(DATA + 'pairs-%s-%s.tsv' % (day, band), encoding='utf-8'):
        p = l.rstrip('\n').split('\t'); heard[p[0]][(p[1], p[2])] = int(p[3])
    num = collections.Counter(); den = collections.Counter(); numd = collections.Counter(); dend = collections.Counter()
    for tb in sorted(tx):
        sec = int(tb[11:13]) * 3600 + int(tb[14:16]) * 60 + 300; R = list(rx[tb].items())
        if not R: continue
        rl = np.radians(np.array([v[0] for _, v in R])); ro = np.radians(np.array([v[1] for _, v in R]))
        for ts, (slots, la, lo) in tx[tb].items():
            a, o = math.radians(la), math.radians(lo); h = np.sin((rl - a) / 2) ** 2 + np.cos(a) * np.cos(rl) * np.sin((ro - o) / 2) ** 2; dist = 2 * 6371.0 * np.arcsin(np.sqrt(h))
            ml = np.floor((la + np.degrees(rl)) / 2).astype(int); mo = np.floor((lo + np.degrees(ro)) / 2).astype(int)
            for i in np.where((dist >= 100) & (dist <= 3000))[0]:
                tc = cells.get((int(ml[i]), int(mo[i])))
                if tc is None or R[i][0] == ts: continue
                tau = int(math.floor((sec - tc) / 600.0 + 0.5)) * 10; got = min(heard[tb].get((ts, R[i][0]), 0), slots); dc = 0 if dist[i] < 500 else 1 if dist[i] < 1500 else 2
                num[tau] += got; den[tau] += slots; numd[(tau, dc)] += got; dend[(tau, dc)] += slots
    return num, den, numd, dend
res = {}
for d in days:
    num, den, numd, dend = rate(d); core = sum(num[t] for t in num if abs(t) <= 20) / max(1, sum(den[t] for t in den if abs(t) <= 20)); ref = sum(num[t] for t in num if 100 <= abs(t) <= 160) / max(1, sum(den[t] for t in den if 100 <= abs(t) <= 160))
    res[d] = {'core': core, 'ref': ref, 'curve': {t: num[t] / den[t] for t in sorted(den) if -170 <= t <= 170 and den[t] > 0}, 'possible_core': sum(den[t] for t in den if abs(t) <= 20)}
    byd = ['%s %.3f/%.3f' % (n, sum(numd[(t, k)] for t in range(-20, 21, 10)) / max(1, sum(dend[(t, k)] for t in range(-20, 21, 10))), sum(numd[(t, k)] for t in list(range(-160, -99, 10)) + list(range(100, 161, 10))) / max(1, sum(dend[(t, k)] for t in list(range(-160, -99, 10)) + list(range(100, 161, 10))))) for k, n in ((0, 'under 500 km'), (1, '500 to 1,500'), (2, '1,500 to 3,000'))]
    print('%s band %s: hearing rate in the core %.4f, in the reference %.4f, core over reference %.2f (slots that could be heard in the core: %d) | core/reference by distance: %s' % (d, band, core, ref, core / ref if ref else float('nan'), res[d]['possible_core'], '; '.join(byd)))
print('tau:      ' + ' '.join('%+5d' % t for t in range(-170, 171, 20)))
for d in days: print(d[5:] + ':    ' + ' '.join('%5.3f' % res[d]['curve'].get(t, float('nan')) for t in range(-170, 171, 20)))
json.dump(res, open(os.path.join(HERE, 'hearing-%s%s.json' % (band, '' if CELLS == 'cells.json' else '-' + CELLS.replace('.json', ''))), 'w'))
