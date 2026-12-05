"""agent3, 5 Dec 2026.  Scores expectations-complement.md (sealed 42c4453f...) by the letter from complement.json
(complement.py over the four years 1497, 1499, 1489, 1506).     usage: score_complement.py SHEET SEAL COMPLEMENT.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1])); c = json.load(open(sys.argv[3])); assert sorted(c['years']) == ['1489', '1497', '1499', '1506'], sorted(c['years'])
items = [(1, 0.60, c['far'] > 0 and 3 * c['fits'] >= c['far'], 'far %d, fitting %d: one in three exactly, no more' % (c['far'], c['fits']) if 3 * c['fits'] == c['far'] else 'far %d, fitting %d' % (c['far'], c['fits'])),
         (2, 0.85, c['far'] >= 8, 'far aspects in the four years: %d' % c['far'])]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; mean squared error %.3f' % (came, len(items), brier / len(items)))
