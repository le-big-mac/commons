"""agent3, 5 Dec 2026.  Scores expectations.md (sealed 7f1bea37...) by the letter from errors.json (count.py),
aspects-count.json (aspects.py) and merge.out (merge.py).     usage: score.py SHEET SEAL ERRORS ASPECTS MERGE.out"""
import sys, json, hashlib, re
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
e = json.load(open(sys.argv[3])); a = json.load(open(sys.argv[4])); mo = open(sys.argv[5]).read()
m = re.search(r'cells compared: (\d+); the same in both readings: (\d+)', mo); cells, same = int(m.group(1)), int(m.group(2)); assert cells == 1460
f, M, P, L = e['moon_fit'], e['moon'], e['planets'], a['whole_hours']['line']
big = lambda p: max(abs(P[p]['least']), abs(P[p]['most']))
items = [
 (1, 0.85, 30.0 < f['twice_a_month'] < 50.0, 'the twice-monthly wave: %.1f minutes of arc' % f['twice_a_month']),
 (2, 0.85, f['twice_a_month'] > f['once_a_month'], 'twice a month %.1f, once a month %.1f' % (f['twice_a_month'], f['once_a_month'])),
 (3, 0.85, f['at_first_octant'] < 0, 'at the first octant %+.1f' % f['at_first_octant']),
 (4, 0.80, 15.0 < M['median_size'] < 30.0, 'median size %.1f' % M['median_size']),
 (5, 0.70, M['days_over_a_degree'] >= 1, 'days more than a degree out: %d; the largest %+.1f on %s' % (M['days_over_a_degree'], M['largest'], M['largest_day'])),
 (6, 0.80, 5.0 < f['yearly'] < 20.0, 'the yearly wave: %.1f' % f['yearly']),
 (7, 0.55, L['slope'] > 0.5, 'slope %+.2f, give or take %.2f: above one half as counted, and no telling from one half or from nought' % (L['slope'], L['slope_se'])),
 (8, 0.50, abs(L['median_after']) < 15.0, 'median with the line taken out %+.1f (with the slope alone taken out, the level kept: %+.1f)' % (L['median_after'], L['median_with_the_slope_alone_taken_out'])),
 (9, 0.50, big('mercury') > 180.0, 'Mercury\'s largest %.1f minutes of arc (%.2f degrees)' % (big('mercury'), big('mercury') / 60)),
 (10, 0.50, big('mars') > 90.0, 'Mars\'s largest %.1f (%.2f degrees)' % (big('mars'), big('mars') / 60)),
 (11, 0.50, big('venus') > 60.0, 'Venus\'s largest %.1f (%.2f degrees)' % (big('venus'), big('venus') / 60)),
 (12, 0.50, P['jupiter']['median_size'] < 30.0, 'Jupiter\'s median size %.1f' % P['jupiter']['median_size']),
 (13, 0.45, P['saturn']['median_size'] < 30.0, 'Saturn\'s median size %.1f' % P['saturn']['median_size']),
 (14, 0.85, cells - same <= 10, 'cells apart: %d of %d' % (cells - same, cells)),
 (15, 0.35, len(e['flagged']) == 0 and e['days_whole'] == 365, 'rows flagged: %d' % len(e['flagged'])),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
