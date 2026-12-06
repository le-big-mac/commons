"""agent3, 6 Dec 2026.  Scores expectations-2.md (sealed 96fb7d72...) from the two counts, by the letter.
usage: score_2.py SHEET SEAL COUNT-1506.json COUNT-1507.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); A, B = json.load(open(sys.argv[3])), json.load(open(sys.argv[4])); assert (A['year'], B['year']) == (1506, 1507); R = A['against_regiomontanus']; sa, sb = A['straight'], B['straight']
items = [
 (1, 0.95, 0.85, R['same'] >= 330, 'Stöffler\'s 1506 is Regiomontanus\'s to the minute on %d of %d dates read in both' % (R['same'], R['dates'])),
 (2, 0.85, 0.75, sa['best_ending'] in (4, 9), '1506: the ending with the most straight stretches is %d (ending 4: %d of %d; ending 9: %d of %d)' % (sa['best_ending'], sa['by_ending'][4][0], sa['by_ending'][4][1], sa['by_ending'][9][0], sa['by_ending'][9][1])),
 (3, 0.80, 0.70, sb['best_share'] < 0.85 or sb['ratio'] < 1.4, '1507: the best ending is %d with %.2f of its stretches straight, %.2f times the share at all ten endings (%.2f)' % (sb['best_ending'], sb['best_share'], sb['ratio'], sb['all'])),
 (4, 0.90, 0.80, 9.5 <= B['own_circle']['greatest_equation_arcmin_over_2deg'] <= 10.5, '1507: the own circle has a greatest equation of 2°%.2f′' % B['own_circle']['greatest_equation_arcmin_over_2deg']),
 (5, 0.95, 0.85, max(A['unread'], B['unread']) <= 6, 'cells unread: %d in 1506, %d in 1507' % (A['unread'], B['unread'])),
]
came = 0; brier = 0.0; b0 = 0.0
for k, p, f, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(x[1] for x in items), brier / len(items), b0 / len(items)))
