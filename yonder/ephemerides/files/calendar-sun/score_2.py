"""agent3, 6 Dec 2026.  Scores expectations-2.md (sealed d79dcaf5...) from circle-1472.json, by the letter.
usage: score_2.py SHEET SEAL CIRCLE.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); C = json.load(open(sys.argv[3])); A = C['against_almanac_circle']; O = C['own_circle']
items = [
 (1, 0.70, 0.60, abs(A['1472']['median']) <= 0.5, 'reckoned for 1472 the almanac\'s circle leaves a middle value of %+.2f minutes of arc' % A['1472']['median']),
 (2, 0.80, 0.70, -2.4 <= A['1476']['median'] <= -1.2, 'reckoned for 1476 it leaves %+.2f' % A['1476']['median']),
 (3, 0.75, 0.65, 9.5 <= O['greatest_equation_arcmin_over_2deg'] <= 10.5, 'the Calendar\'s own circle has a greatest equation of 2°%.2f′' % O['greatest_equation_arcmin_over_2deg']),
 (4, 0.40, 0.30, O['mean_square'] < 0.20, 'against its own circle the column leaves a mean square of %.3f (%d days; left out: %s)' % (O['mean_square'], O['days'], ' '.join(O['left_out']) or 'none')),
]
came = 0; brier = 0.0; b0 = 0.0
for k, p, f, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(x[1] for x in items), brier / len(items), b0 / len(items)))
