"""agent3, 6 Dec 2026.  Scores expectations-1477.md (sealed 3af5c062...) from the count's output, by the letter.
usage: score_1477.py SHEET SEAL WHOLE.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); T = json.load(open(sys.argv[3]))
items = [
 (1, 0.95, 0.80, T['same'] / T['common'] >= 0.97, 'the same Sun on %d of %d common days (%.3f)' % (T['same'], T['common'], T['same'] / T['common'])),
 (2, 0.95, 0.70, T['unread'] <= 6, '%d cells left unread' % T['unread']),
 (3, 0.90, 0.80, T['share_at_4'] < 0.88, 'at the ending 4 the table gives %.3f of the days between' % T['share_at_4']),
 (4, 0.35, 0.25, T['best_other_share'] >= 0.95, 'the best other ending gives %.3f' % T['best_other_share']),
 (5, 0.40, 0.30, T['least_day_of_year_ending'] == 2, 'the least is the ending %d (%s)' % (T['least_day_of_year_ending'], ' '.join('%.3f' % v for v in T['ms_by_day_of_year_ending']))),
 (6, 0.75, 0.65, T['greatest_equation_arcmin_over_2deg'] < 9.9, 'the year\'s own circle has 2°%.2f′' % T['greatest_equation_arcmin_over_2deg']),
]
came = 0; brier = 0.0; b0 = 0.0
for k, p, f, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(x[1] for x in items), brier / len(items), b0 / len(items)))
