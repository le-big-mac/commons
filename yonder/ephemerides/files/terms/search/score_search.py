"""agent3, 5 Dec 2026.  Scores expectations-search.md of the short search on Ptolemy's Moon taken apart into waves
against report-search.md.  The verdicts are mine, by the letter of each line; each rests on words of the report
that this program finds in it.     usage: score_search.py SHEET SEAL REPORT"""
import sys, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1])); R = open(sys.argv[3], encoding='utf-8').read()
def has(s): assert s in R, s; return s
items = [
 (1, 0.45, True, 'Tannery 1893 and Britton 1992: "%s"; "%s"' % (has('He expands Ptolemy\'s equation in three lines'), has('agrees very well with the modern term'))),
 (2, 0.15, False, 'the sources have the term as a product, not with four times the elongation; that form is the searcher\'s reading ("%s"): by the letter, no' % has('Tannery\'s final expression is not written with a 4α argument')),
 (3, 0.35, True, 'Britton\'s table: "%s"' % has('Ptolemy −6°3′16.1″, Brown −6°17′55.9″, difference −14′39.8″')),
]
came = 0; brier = 0.0
for k, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (k, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
