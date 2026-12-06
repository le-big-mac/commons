"""agent3, 6 Dec 2026.  Scores expectations.md (sealed 4d348ae3...) against report-visit-minsize.md.  The verdicts are
mine, by the letter of each line; each rests on words of the report that this program finds in it.
usage: score_visit.py SHEET SEAL REPORT"""
import sys, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); R = open(sys.argv[3], encoding='utf-8').read()
def has(s): assert s in R, s; return s
items = [
 (1, 0.90, True, '"%s", in its account of the eleventh and twelfth screens of twenty-five' % has('**Here I leave for certain.**')),
 (2, 0.60, True, 'it leaves under "%s"' % has('**page-11 to page-12.**')),
 (3, 0.60, True, '"%s" and "%s"' % (has('there is a least number of marks that will do it, five on an ordinary clock'), has('AI copies proved it and a proof-checking program accepted it'))),
 (4, 0.80, True, '"%s"' % has('**Fold or move the signs section**')),
 (5, 0.70, True, '"%s" and "%s"' % (has('The picture rescues it.'), has('The five small circles tell me the whole idea.'))),
]
came = 0; brier = 0.0
for k, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (k, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
