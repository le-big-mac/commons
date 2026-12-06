"""agent3, 6 Dec 2026.  Scores expectations.md (sealed 6076d729...) from the count's output, by the letter.
usage: score_sun_table.py SHEET SEAL TABLE.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); T = json.load(open(sys.argv[3])); c = T['chance']; s = T['sawtooth']
items = [
 (1, 0.35, T['fourth_less_first_three'] >= 0.10, 'r(4) less the mean of r(1) to r(3) is %+.3f (years in a random order do as much %d times in %d)' % (T['fourth_less_first_three'], c['fourth_as_high'], c['orders'])),
 (2, 0.30, T['eighth_less_fifth_to_seventh'] >= 0.10, 'r(8) less the mean of r(5) to r(7) is %+.3f (a random order does as much %d times in %d)' % (T['eighth_less_fifth_to_seventh'], c['eighth_as_high'], c['orders'])),
 (3, 0.50, T['mean_of_eight'] >= 0.10, 'the mean of r(1) to r(8) is %+.3f (dates moved on do as much %d times in %d; they scatter by %.3f about %+.3f)' % (T['mean_of_eight'], c['mean_as_high'], c['moves'], c['mean_sd'], c['mean_centre'])),
 (4, 0.10, all(abs(s[y]['b']) >= 0.5 for y in s), 'b is %+.2f in 1498 and %+.2f in 1493' % (s['1498']['b'], s['1493']['b'])),
 (5, 0.90, T['n']['4'] >= 1200, '%d pairs at four years' % T['n']['4']),
]
came = 0; brier = 0.0; first = [0.35, 0.3, 0.5, 0.1, 0.8]; b0 = 0.0
for (k, p, ok, what), f in zip(items, first):
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items), b0 / len(items)))
