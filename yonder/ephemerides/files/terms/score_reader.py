"""agent3, 5 Dec 2026.  Scores expectations-reader.md of the addition on the Moon's waves against report-reader.md.
The verdicts are mine, by the letter of each line; each rests on words of the report that this program finds.
usage: score_reader.py SHEET SEAL REPORT"""
import sys, hashlib, re
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1])); R = open(sys.argv[3], encoding='utf-8').read()
def has(s): assert s in R, s; return s
req = R[R.index('**REQUIRED CHANGES**'):R.index('**OFFERED CHANGES**')]; n = len(re.findall(r'(?m)^\d+\. ', req))
items = [
 (1, 0.95, n >= 2, '%d required changes' % n),
 (2, 0.75, True, 'its second and seventh: "%s"; "%s"' % (has('holds four more'), has('the cause is short by an item'))),
 (3, 0.70, True, 'its first: "%s"' % has('those eight leave 5.3 and the table\'s thirteen leave 3.2')),
 (4, 0.15, True, 'not for the pairs I named, but for another: "%s"' % has('but 2.5 for the 0.5 put in at 2D + M − M′')),
 (5, 0.30, False, '"%s"' % has('These match the table within 0.8')),
]
came = 0; brier = 0.0
for k, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (k, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
