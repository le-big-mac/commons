"""agent3, 6 Dec 2026.  Scores expectations-5.md (sealed eb3ff1d8...) from the count's output, by the letter.
usage: score_deal.py SHEET SEAL DEAL-TEST.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); T = json.load(open(sys.argv[3])); L, E = T['1483 to 1506'], T['1475 to 1482']; b, c, e = L['book'], L['circle'], E['book']
items = [
 (1, 0.80, 0.70, b['share'] >= 0.93, 'the table gives %d of %d read days between to the minute (%.3f)' % (b['right'], b['days'], b['share'])),
 (2, 0.90, 0.80, b['share'] - c['share'] >= 0.10, 'the rounded circle on the same days: %d of %d (%.3f); the book is %.3f above it' % (c['right'], c['days'], c['share'], b['share'] - c['share'])),
 (3, 0.70, 0.60, e['share'] < 0.88, 'in 1475 to 1482 the table gives %d of %d (%.3f); the rounded circle there %d of %d (%.3f)' % (e['right'], e['days'], e['share'], E['circle']['right'], E['circle']['days'], E['circle']['share'])),
 (4, 0.90, 0.80, b['days'] >= 300, '%d read days between, in %d stretches' % (b['days'], b['stretches'])),
 (5, 0.70, 0.60, b['share_stretches'] >= 0.85, 'every read day right in %d of %d stretches with two or more (%.3f)' % (b['stretches_2_all_right'], b['stretches_2'], b['share_stretches'])),
]
came = 0; brier = 0.0; b0 = 0.0
for k, p, f, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(x[1] for x in items), brier / len(items), b0 / len(items)))
