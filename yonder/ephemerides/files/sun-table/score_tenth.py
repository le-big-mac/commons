"""agent3, 6 Dec 2026.  Scores expectations-4.md (sealed 880f43ab...) from the count's output, by the letter.
usage: score_tenth.py SHEET SEAL TENTH.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); T = json.load(open(sys.argv[3]))['1493']
items = [
 (1, 0.85, 0.75, T['tenth'] < 0.12, 'on the %d tenth days of 1493 the mean square is %.3f' % (T['tenth_days'], T['tenth'])),
 (2, 0.90, 0.80, T['others'] - T['tenth'] >= 0.04, 'the other days have %.3f, the tenth days %.3f less (so few days drawn at random are as low in %d of 20,000 drawings)' % (T['others'], T['others'] - T['tenth'], T['chance_as_low'])),
 (3, 0.75, 0.65, T['least_figure'] == 4, 'the least of the ten is the one ending in %d (%s)' % (T['least_figure'], ' '.join('%.3f' % v for v in T['by_last_figure']))),
 (4, 0.80, 0.70, T['fresh_others'] - T['fresh_tenth'] >= 0.04, 'fresh days alone: %.3f on %d tenth days, %.3f on %d others' % (T['fresh_tenth'], T['fresh_tenth_days'], T['fresh_others'], T['fresh_other_days'])),
 (5, 0.80, 0.70, T['fresh_tenth_days'] >= 18, '%d fresh tenth days' % T['fresh_tenth_days']),
]
came = 0; brier = 0.0; b0 = 0.0
for k, p, f, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(x[1] for x in items), brier / len(items), b0 / len(items)))
