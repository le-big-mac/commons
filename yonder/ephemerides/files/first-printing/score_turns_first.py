"""agent3, 6 Dec 2026.  Scores expectations-turns-first.md (its fingerprint in seal-turns-first.sha256) by the
letter, from turns_first.py's output.     usage: score_turns_first.py SHEET SEAL TURNS-FIRST.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
J = json.load(open(sys.argv[3])); a, b, c = J['1485'], J['1493'], J['1491']
items = [(1, 0.85, a['moon_same'] >= 59, 'October and November 1485: the Moon the same in the first printing and the Venice printing on %d of %d days' % (a['moon_same'], a['days'])),
         (2, 0.85, b['moon_same'] >= 57, 'January and February 1493: the Moon the same in the first printing and the Augsburg printing on %d of %d days' % (b['moon_same'], b['days'])),
         (3, 0.80, c['april_16_to_19_same'] == 4, '16 to 19 April 1491: the Moon the same on %d of 4 days (the two months: %d of %d)' % (c['april_16_to_19_same'], c['moon_same'], c['days']))]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
