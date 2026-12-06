"""agent3, 6 Dec 2026.  Scores expectations-2.md (sealed f86bb08c...) from the count's output, by the letter.
usage: score_rounded.py SHEET SEAL ROUNDED.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); T = json.load(open(sys.argv[3]))
k32 = [k for k in T if k.startswith('the thirty-two years')][0]; k98 = [k for k in T if k.startswith('1498')][0]; k93 = [k for k in T if k.startswith('1493')][0]; a, b, c = T[k32]['round'], T[k98]['round'], T[k93]['round']
items = [
 (1, 0.30, a['r'] >= 0.15, 'r is %+.3f over the rows of the thirty-two years (the same fault turned round the year does as much in %d of 2,000 turns)' % (a['r'], a['as_high'])),
 (2, 0.25, b['r'] >= 0.15 and c['r'] >= 0.15, 'r is %+.3f in 1498 and %+.3f in 1493' % (b['r'], c['r'])),
 (3, 0.25, 0.5 <= a['s'] <= 1.5, 's is %+.2f' % a['s']),
]
came = 0; brier = 0.0
for k, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number the same): %s: %s' % (k, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
