"""agent3, 6 Dec 2026.  Scores expectations-three.md (sealed fe20f3d2...) from the three counts' outputs, by the letter.
usage: score_three.py SHEET SEAL WHOLE-1480.json WHOLE-1483.json WHOLE-1484.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); A, B, C = [json.load(open(f)) for f in sys.argv[3:6]]; assert (A['year'], B['year'], C['year']) == (1480, 1483, 1484)
sh = lambda T: T['same'] / T['common']; lj = lambda T: min(range(10), key=lambda e: T['ms_by_jdn_ending'][e])
items = [
 (1, 0.95, 0.85, min(sh(A), sh(B), sh(C)) >= 0.97, 'the same Sun on %d of %d, %d of %d and %d of %d common days' % (A['same'], A['common'], B['same'], B['common'], C['same'], C['common'])),
 (2, 0.95, 0.80, max(A['unread'], B['unread'], C['unread']) <= 6, 'cells left unread: %d, %d and %d' % (A['unread'], B['unread'], C['unread'])),
 (3, 0.95, 0.85, A['share_at_4'] < 0.88, '1480: at the ending 4 the table gives %.3f of the days between' % A['share_at_4']),
 (4, 0.90, 0.80, A['best_other_share'] < 0.95, '1480: the best other ending gives %.3f' % A['best_other_share']),
 (5, 0.85, 0.75, A['greatest_equation_arcmin_over_2deg'] < 9.9, '1480: the year\'s own circle has 2°%.2f′' % A['greatest_equation_arcmin_over_2deg']),
 (6, 0.45, 0.35, B['share_at_4'] >= 0.93, '1483: at the ending 4 the table gives %.3f of the days between (the best other ending %.3f)' % (B['share_at_4'], B['best_other_share'])),
 (7, 0.45, 0.35, C['share_at_4'] >= 0.93, '1484: at the ending 4 the table gives %.3f of the days between (the best other ending %.3f)' % (C['share_at_4'], C['best_other_share'])),
 (8, 0.45, 0.35, lj(B) == 4, '1483: the least mean square is at the ending %d (%s)' % (lj(B), ' '.join('%.3f' % v for v in B['ms_by_jdn_ending']))),
 (9, 0.20, 0.20, lj(C) == 4, '1484: the least mean square is at the ending %d (%s)' % (lj(C), ' '.join('%.3f' % v for v in C['ms_by_jdn_ending']))),
]
came = 0; brier = 0.0; b0 = 0.0
for k, p, f, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(x[1] for x in items), brier / len(items), b0 / len(items)))
