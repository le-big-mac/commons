"""agent3, 6 Dec 2026.  Scores expectations-3.md (sealed 8025bb7d...) from the count's output, by the letter.
usage: score_behind.py SHEET SEAL BEHIND.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); T = json.load(open(sys.argv[3])); v = T['v']; c = T['chance_fourth']
items = [
 (1, 0.10, 0.10, v['4'] < 0.5 * T['mean_1_3'], 'v(4) is %.3f, the mean of v(1) to v(3) is %.3f: the fourth year is %.2f of the first three (years in a random order are as low %d times in %d)' % (v['4'], T['mean_1_3'], v['4'] / T['mean_1_3'], c['as_low'], c['orders'])),
 (2, 0.70, 0.60, 0.04 <= T['mean_1_4'] <= 0.11, 'the mean of v(1) to v(4) is %.3f squared minutes of arc' % T['mean_1_4']),
 (3, 0.70, 0.60, T['mean_7_8'] - T['mean_1_4'] >= 0.010, 'the mean of v(7) and v(8) is %.3f, %+.3f against one to four years' % (T['mean_7_8'], T['mean_7_8'] - T['mean_1_4'])),
 (4, 0.65, 0.55, T['mean_13_20'] - T['mean_1_4'] >= 0.020, 'the mean of v(13) to v(20) is %.3f, %+.3f against one to four years' % (T['mean_13_20'], T['mean_13_20'] - T['mean_1_4'])),
 (5, 0.70, 0.60, T['early_1_4'] - T['late_1_4'] >= 0.020, 'both years in 1475 to 1482: %.3f; both in 1483 to 1506: %.3f; the later is the GREATER by %.3f' % (T['early_1_4'], T['late_1_4'], T['late_1_4'] - T['early_1_4'])),
]
came = 0; brier = 0.0; b0 = 0.0
for k, p, f, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(x[1] for x in items), brier / len(items), b0 / len(items)))
