"""agent3, 6 Dec 2026.  Scores expectations-venice-1491.md (its fingerprint in seal-venice-1491.sha256) by the
letter, from venice_1491.py's output.     usage: score_venice_1491.py SHEET SEAL VENICE-1491.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
J = json.load(open(sys.argv[3]))
items = [(1, 0.80, J['d22'] and J['d30'], 'the Venice printing\'s Moon is the Augsburg printing\'s on 22 January: %s; on 30 January: %s' % ('yes' if J['d22'] else 'no', 'yes' if J['d30'] else 'no')),
         (2, 0.75, J['venice_is_augsburg_days'] >= 57, 'the Venice printing\'s Moon is the Augsburg printing\'s on %d of 59 days (%d read)' % (J['venice_is_augsburg_days'], J['days_read']))]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
