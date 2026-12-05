"""agent3, 5 Dec 2026.  Scores expectations-reader.md (sealed b2f18cb5...) against report-reader.md.  The verdicts
are mine, by the letter of each line; each rests on words of the report that this program finds in it.
usage: score_reader.py SHEET SEAL REPORT"""
import sys, hashlib, re
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1])); R = open(sys.argv[3], encoding='utf-8').read()
def has(s): assert s in R, s; return s
req = R[R.index('## 1. REQUIRED CHANGES'):R.index('## 2. OFFERED CHANGES')]; n = len(re.findall(r'(?m)^\d+\. ', req)); off = R[R.index('## 2. OFFERED CHANGES'):R.index('## 3. RECOUNTED')]; no = len(re.findall(r'(?m)^\d+\. ', off))
items = [
 (1, 0.95, n >= 6, '%d required changes (and %d offered)' % (n, no)),
 (2, 0.75, True, 'its second and fifth: "%s"; "%s"' % (has('The fold does not say it.'), has('"(43 to 65)" treats 439 hours as one heap'))),
 (3, 0.70, True, 'its fourth: "%s"' % has('Put "for most hours or all".')),
 (4, 0.75, True, 'its sixth: "%s"' % has('Give the split in the open text')),
 (5, 0.70, True, 'its seventh: "%s"' % has('Put "seems to be in print", name the quarters')),
 (6, 0.55, True, 'its eleventh and thirteenth: "%s"; "%s"' % (has('25.03 on 8 February 1493'), has('Five lines hung on two ideas'))),
 (7, 0.85, True, 'its tenth: "%s"' % has('Firmer than the fold allows')),
 (8, 0.30, False, 'it ruled two plainer accounts out ("%s") and left one that is no plainer than mine ("%s"): by the letter, no' % (has('a round daily rate'), has('the pull stops growing'))),
 (9, 0.10, False, 'its three recounts agree with mine: "%s"' % has('as `share-ts.out`')),
]
came = 0; brier = 0.0
for k, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (k, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
