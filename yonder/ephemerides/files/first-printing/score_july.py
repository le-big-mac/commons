"""agent3, 6 Dec 2026.  Scores expectations-july.md (its fingerprint in seal-july.sha256) by the letter, from
july.py's output.     usage: score_july.py SHEET SEAL JULY.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
J = json.load(open(sys.argv[3])); mf = J['middle_abs_left_first']
items = [
 (1, 0.85, J['six_days_10_above'] >= 5, 'of the six days 19, 20, 21, 22, 29, 30 the first printing stands exactly 10 above on %d' % J['six_days_10_above']),
 (2, 0.85, J['rest_days_same'] >= 19, 'of the twenty days 1 to 18, 23, 31 the Moon is the same on %d' % J['rest_days_same']),
 (3, 0.85, mf is not None and J['middle_abs_left_augsburg'] < mf, 'middle of the left-overs without their signs on the eleven days: Augsburg %.1f, first printing %s (less the month\'s level, not the sealed count: %.1f and %s)' % (J['middle_abs_left_augsburg'], 'not to be had' if mf is None else '%.1f' % mf, J['middle_abs_left_less_level_augsburg'], 'not to be had' if J['middle_abs_left_less_level_first'] is None else '%.1f' % J['middle_abs_left_less_level_first'])),
 (4, 0.85, J['readers_alike_days'] >= 30, 'the two readers give the same Moon on %d of 31 days' % J['readers_alike_days']),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
