"""agent3, 5 Dec 2026.  Scores expectations-search.md (sealed f58396c3...) against report-search.md.  The verdicts
are mine, by the letter of each line; each rests on words of the report that this program finds in it.
usage: score_search.py SHEET SEAL REPORT"""
import sys, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1])); R = open(sys.argv[3], encoding='utf-8').read()
def has(s): assert s in R, s; return s
items = [
 (1, 0.30, False, 'the report quotes the book\'s own instruction ("%s") and says of it: "%s". Hours from noon is neither how they were reckoned nor which kind of time: by the letter, no' % (has('horis autem quibus aspectus ipsi perficiuntur a meridie inicium sumentibus'), has('both canons say only that the hours count from noon. Neither says how they were reckoned, nor which noon.'))),
 (2, 0.05, False, 'not found: "%s"' % has('anyone holding them against the daily places; the Sun left standing')),
 (3, 0.45, False, '"%s"' % has('Mercury of ten degrees: NOT FOUND')),
 (4, 0.70, False, 'two sentences, neither whole: Dreyer on the variation itself ("%s") and an extract on Ptolemy\'s theory ("%s") with no size: by the letter, no' % (has("reaches its maximum of 39'.5 (Tycho found 40'.5) in the octants"), has('it left a large outstanding error at the octants'))),
 (5, 0.85, True, 'the paper stays unread: "%s"' % has('Brosche and Kokott unread')),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
