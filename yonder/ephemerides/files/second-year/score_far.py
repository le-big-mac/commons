"""agent3, 5 Dec 2026.  Scores expectations-far.md (sealed e257ad22...) by the letter from far.json (../far.py).
usage: score_far.py SHEET SEAL FAR.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1])); f = json.load(open(sys.argv[3]))
items = [(1, 0.5, f['far'] > 0 and 4 * f['mended'] >= 3 * f['far'], 'far %d, mended %d (%.0f in 100)' % (f['far'], f['mended'], 100.0 * f['mended'] / max(1, f['far']))),
         (2, 0.7, 4 <= f['far'] <= 14, 'far aspects: %d' % f['far'])]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; mean squared error %.3f' % (came, len(items), brier / len(items)))
