"""agent3, 5 Dec 2026.  Scores second-year/expectations.md (sealed cfdc9e65...) by the letter, from errors.json
(count.py), aspects-count.json (../aspects.py), ways.json (ways.py) and merge.out (../merge.py).  An entry of the
aspects that the two readers give differently counts once (the larger of: entries of the first not in the second,
entries of the second not in the first).     usage: score.py SHEET SEAL ERRORS ASPECTS-COUNT WAYS MERGE.out APART.json"""
import sys, json, hashlib, re, itertools, statistics as st
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
e = json.load(open(sys.argv[3])); a = json.load(open(sys.argv[4])); w = json.load(open(sys.argv[5])); mo = open(sys.argv[6]).read(); ap = json.load(open(sys.argv[7]))['rows']
m = re.search(r'cells compared: (\d+); the same in both readings: (\d+)', mo); cells, same = int(m.group(1)), int(m.group(2)); assert cells == 1460
one = sum(1 for r in ap if r['what'] == 'aspect' and r['in'] == 'the first reading only'); two = sum(1 for r in ap if r['what'] == 'aspect' and r['in'] == 'the second reading only'); asp_apart = max(one, two)
W = [o for o in a['rows'] if o['sign'] in ('star', 'square', 'triangle') and o.get('left') is not None]; left_out = [(o['key'], o['sign']) for o in a['rows'] if o.get('left') is None]; N = len(W); printed = [o['printed'] for o in W]
OH, OC, RH = w["the table's own time; the Sun held"], w["the table's own time; the Sun carried"], w['the two rules; the Sun held']; assert len(OH['left']) == N == len(OC['left'])
hrs = [((l + p) / 60.0) if (l + p) / 60.0 < 12.0 else ((l + p) / 60.0 - 24.0) for l, p in zip(OC['left'], printed)]; pts = list(zip(hrs, OC['left']))
slope = st.median((q[1] - p[1]) / (q[0] - p[0]) for p, q in itertools.combinations(pts, 2) if q[0] != p[0]); far = sorted(round(x) for x in OH['left'] if abs(x) > 100)
f, S, SF = e['moon_fit'], e['sun'], e['sun_fit']; syz = a['new_and_full']
items = [
 (1, 0.75, OH['median_distance'] < OC['median_distance'], 'median distance from the median: the Sun held %.1f, carried %.1f' % (OH['median_distance'], OC['median_distance'])),
 (2, 0.70, 3.0 < slope < 6.0, 'slope %+.2f minutes an hour' % slope),
 (3, 0.65, abs(OH['median']) < 8.0, 'median %+.1f' % OH['median']),
 (4, 0.55, OH['within_30_of_nought'] >= 0.70 * N, '%d of %d within 30 minutes of nought (%.0f in 100)' % (OH['within_30_of_nought'], N, 100.0 * OH['within_30_of_nought'] / N)),
 (5, 0.60, OH['within_30_of_nought'] > RH['within_30_of_nought'], 'within 30 of nought: the table\'s own time %d, the two rules %d' % (OH['within_30_of_nought'], RH['within_30_of_nought'])),
 (6, 0.75, len(far) >= 4, 'more than 100 minutes from nought: %d %s' % (len(far), far)),
 (7, 0.85, 30.0 < f['twice_a_month'] < 50.0, 'twice a month %.1f' % f['twice_a_month']),
 (8, 0.85, f['at_first_octant'] < 0, 'at the first octant %+.1f' % f['at_first_octant']),
 (9, 0.85, 5.0 < f['yearly'] < 20.0, 'the Moon\'s yearly wave %.1f' % f['yearly']),
 (10, 0.85, 12.0 < SF['yearly'] < 18.0, 'the Sun\'s yearly wave %.1f' % SF['yearly']),
 (11, 0.85, 6.0 < SF['constant'] < 12.0, 'the Sun\'s constant %+.1f' % SF['constant']),
 (12, 0.85, 4.0 < syz['median'] < 12.0, 'new and full Moons: %d, median left-over %+.1f' % (syz['n'], syz['median'])),
 (13, 0.85, cells - same <= 10, 'cells apart: %d of %d' % (cells - same, cells)),
 (14, 0.85, asp_apart <= 3, 'aspect entries apart: %d (in the first reading only %d, in the second only %d)' % (asp_apart, one, two)),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f; whole-hour aspects that went on: %d (aspects left out because a noon of their four is missing or flagged: %s); days counted %d, flagged %s' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items), N, left_out or 'none', e['days_counted'], e['flagged'] or 'none'))
