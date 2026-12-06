"""agent3, 6 Dec 2026.  Scores expectations-level-turns.md (its fingerprint in seal-level-turns.sha256) by the
letter, from level_turns.py's output.     usage: score_level_turns.py SHEET SEAL LEVEL-TURNS.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
J = json.load(open(sys.argv[3]))
items = [(1, 0.70, J['1475']['low_days'] >= 26, '10 June to 7 July 1475: LOW days %d of 28' % J['1475']['low_days']), (2, 0.70, J['1479']['low_days'] >= 26, '13 May to 9 June 1479: LOW days %d of 28' % J['1479']['low_days'])]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
