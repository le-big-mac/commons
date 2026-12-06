"""agent3, 6 Dec 2026.  Scores expectations.md (sealed c6797e6e...) from the count's output, by the letter; and says
how often eight years drawn at random from the thirty-one of 1475 to 1505 stand as far above the rest as the first
eight do (20,000 drawings, seed 1498), so that a line that came by the letter is not read for more than it is.
usage: score_moon_rough.py SHEET SEAL ROUGH.json"""
import sys, json, hashlib
import numpy as np
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); F = json.load(open(sys.argv[3])); Y = F['years']
we, te = F['wild_early']; wl, tl = F['wild_late']
items = [
 (1, 0.55, F['early_median'] > F['late_median'], 'a middling year of 1475 to 1482 has %.2f minutes of arc, one of 1483 to 1505 has %.2f' % (F['early_median'], F['late_median'])),
 (2, 0.30, F['ratio'] >= 1.3, 'the first is %.2f times the second' % F['ratio']),
 (3, 0.50, we / te > wl / tl, '%d of %d rows in 1475 to 1482 (%.2f in 100), %d of %d in 1483 to 1505 (%.2f in 100)' % (we, te, 100.0 * we / te, wl, tl, 100.0 * wl / tl)),
 (4, 0.85, 1.4 <= F['all_median'] <= 2.4, 'a middling year of the whole book has %.2f' % F['all_median']),
]
came = 0; brier = 0.0
for k, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (k, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
r = np.array([Y[str(y)]['roughness'] for y in range(1475, 1506)]); obs = float(np.median(r[:8]) - np.median(r[8:])); rng = np.random.default_rng(1498); n = 0
for _ in range(20000):
    k = rng.permutation(31); n += (np.median(r[k[:8]]) - np.median(r[k[8:]])) >= obs
print('how much the letter is worth: the first eight years stand %.2f minutes of arc above the rest; eight years drawn at random from the thirty-one do as much in %d of 20,000 drawings (%.0f in 100). The years\' figures scatter by %.2f among themselves.' % (obs, n, 100.0 * n / 20000, float(np.std(r, ddof=1))))
