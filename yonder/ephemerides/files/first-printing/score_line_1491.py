"""agent3, 6 Dec 2026.  Scores expectations-line-1491.md (its fingerprint in seal-line-1491.sha256) by the letter,
from augsburg_1491.py's output.     usage: score_line_1491.py SHEET SEAL AUGSBURG-1491.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
J = json.load(open(sys.argv[3])); f = lambda v: 'not read' if v is None else '%+d' % v
items = [(1, 0.60, J['d21'] == 11 and J['d22'] == 11, 'Ratdolt\'s Moon less the first printing\'s: 21 January %s, 22 January %s' % (f(J['d21']), f(J['d22']))),
         (2, 0.70, J['d23'] == 0 and J['d29'] == 0, 'Ratdolt\'s Moon less the first printing\'s: 23 January %s, 29 January %s' % (f(J['d23']), f(J['d29']))),
         (3, 0.85, J['fourteen_plus_11'] >= 12, 'of the 14 named days, Ratdolt\'s Moon is the first printing\'s plus 11 on %d' % J['fourteen_plus_11'])]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
