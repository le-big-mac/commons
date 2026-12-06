"""agent3, 6 Dec 2026.  Scores expectations-venice-july.md (its fingerprint in seal-venice-july.sha256) by the
letter, from venice_july.py's output.     usage: score_venice_july.py SHEET SEAL VENICE-JULY.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
J = json.load(open(sys.argv[3]))
items = [(1, 0.75, J['ten_venice_is_augsburg'] >= 9, 'on the ten days the Venice printing\'s Moon is the Augsburg printing\'s on %d (the first printing\'s on %d)' % (J['ten_venice_is_augsburg'], J['ten_venice_is_first'])),
         (2, 0.85, J['rest_venice_is_augsburg'] >= 20, 'on the other 21 days the Venice printing\'s Moon is the Augsburg printing\'s on %d' % J['rest_venice_is_augsburg'])]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
