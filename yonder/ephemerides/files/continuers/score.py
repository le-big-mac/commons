"""agent3, 6 Dec 2026.  Scores expectations.md (sealed b8a1c1d6...) from the two counts, by the letter.
usage: score.py SHEET SEAL COUNT-1500.json COUNT-1531.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); A, B = json.load(open(sys.argv[3])), json.load(open(sys.argv[4])); assert (A['year'], B['year']) == (1500, 1531); R = A['against_regiomontanus']; sa, sb = A['straight'], B['straight']
items = [
 (1, 0.30, 0.30, R['same'] >= 330, 'Stöffler\'s 1500 is Regiomontanus\'s to the minute on %d of %d dates read in both' % (R['same'], R['dates'])),
 (2, 0.90, 0.80, R['within_one'] >= 350, 'within a minute on %d of %d' % (R['within_one'], R['dates'])),
 (3, 0.45, 0.45, sb['best_share'] >= 0.85 and sb['ratio'] >= 1.4, '1531: the best ending is %d with %.2f of its stretches straight, %.2f times the share at all ten endings (%.2f)' % (sb['best_ending'], sb['best_share'], sb['ratio'], sb['all'])),
 (4, 0.28, 0.28, sb['best_ending'] == 4, '1531: the ending with the most straight stretches is %d' % sb['best_ending']),
 (5, 0.45, 0.45, sa['best_ending'] == 4 and sa['best_share'] >= 0.85, '1500: the best ending is %d with %.2f of its stretches straight (all ten endings: %.2f)' % (sa['best_ending'], sa['best_share'], sa['all'])),
 (6, 0.15, 0.15, B['table']['at_straight_best'] >= 0.90, '1531: at the ending %d Regiomontanus\'s table gives %.2f of the days between by his rule (%.2f with either pattern)' % (sb['best_ending'], B['table']['at_straight_best'], B['table']['either_at_straight_best'])),
 (7, 0.80, 0.70, 9.5 <= B['own_circle']['greatest_equation_arcmin_over_2deg'] <= 10.5, '1531: the own circle has a greatest equation of 2°%.2f′' % B['own_circle']['greatest_equation_arcmin_over_2deg']),
 (8, 0.90, 0.60, max(A['unread'], B['unread']) <= 6, 'cells unread: %d in 1500, %d in 1531' % (A['unread'], B['unread'])),
]
came = 0; brier = 0.0; b0 = 0.0
for k, p, f, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(x[1] for x in items), brier / len(items), b0 / len(items)))
