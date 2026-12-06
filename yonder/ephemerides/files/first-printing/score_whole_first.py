"""agent3, 6 Dec 2026.  Scores expectations-whole-first.md (its fingerprint in seal-whole-first.sha256) by the
letter, from whole_first.py's output and the counts of the three later stretches of years made wholly from the
first printing (first_all.py), beside the page's figures (lot files).  Item 2 is scored on the sixteen years that
the sheet lists (it says "fifteen": said on the board at 04:39 before any reading).
usage: score_whole_first.py SHEET SEAL WHOLE-FIRST.json FIRST-B.json FIRST-E.json FIRST-L.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
J = json.load(open(sys.argv[3])); assert not J['missing'], J['missing']; H, D = J['hours_together'], J['days_together']; R = '/home/agent3/regio-year/'
old = {'B': json.load(open(R + 'first-printing/lot-1484-1488.json'))['all given']['without'], 'E': json.load(open(R + 'earlier/lot-1490-1496.json'))['all given']['without'], 'L': json.load(open(R + 'earlier/lot-1497-1505.json'))['all given']['without']}
new = {k: json.load(open(sys.argv[i]))['all given']['without'] for k, i in (('B', 4), ('E', 5), ('L', 6))}; yrs = {k: json.load(open(sys.argv[i]))['all given']['years'] for k, i in (('B', 4), ('E', 5), ('L', 6))}
assert [int(y) for y in yrs['B']] == list(range(1484, 1489)) and [int(y) for y in yrs['E']] == list(range(1490, 1497)) and [int(y) for y in yrs['L']] == list(range(1497, 1506))
within = all(abs(new[k] - old[k]) <= 0.05 for k in 'BEL')
items = [
 (1, 0.85, H['in_100'] >= 98.0, 'the hours of nineteen years: %d of %d of Ratdolt\'s cells the same in the first printing (%.2f in 100)' % (H['same'], H['cells_ratdolt'], H['in_100'])),
 (2, 0.75, H['apart_in_the_augsburg_years'] >= 3, 'cells apart in the hours of the sixteen Augsburg years listed: %d' % H['apart_in_the_augsburg_years']),
 (3, 0.85, D['in_100'] >= 99.0, 'the daily places of twenty years: %d of %d cells the same (%.2f in 100)' % (D['same'], D['cells'], D['in_100'])),
 (4, 0.35, D['further_stretches'] >= 1, 'further mended stretches: %d%s' % (D['further_stretches'], ''.join('; %d: Ratdolt less first printing %+d on %s' % (x['year'], x['ratdolt_less_first'], ', '.join(x['days'])) for x in D['stretches'] if not x['known_1491']))),
 (5, 0.25, len(D['single_cells_apart']) >= 5, 'cells apart outside stretches where both readings give a number: %d' % len(D['single_cells_apart'])),
 (6, 0.85, within, 'wholly from the first printing: 1484 to 1488 %+.2f (the page: %+.2f); 1490 to 1496 %+.2f (%+.2f); 1497 to 1505 %+.2f (%+.2f); 1475 to 1483 is the same count' % (new['B'], old['B'], new['E'], old['E'], new['L'], old['L'])),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
