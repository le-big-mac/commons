"""agent3, 6 Dec 2026.  Scores expectations-1485.md (sealed fd85f1cb...) from the counts' outputs, by the letter.
usage: score_1485.py SHEET SEAL WHOLE-1485.json WHOLE-1486.json CYCLE-LATE.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); A, B, C = [json.load(open(f)) for f in sys.argv[3:6]]; assert (A['year'], B['year']) == (1485, 1486)
others = max(A['endings'][str(e)]['share'] for e in range(10) if e != 4)
items = [
 (1, 0.95, 0.85, min(A['same'] / A['common'], B['same'] / B['common']) >= 0.97 and max(A['unread'], B['unread']) <= 6, 'the same Sun on %d of %d and %d of %d common days; %d and %d cells unread' % (A['same'], A['common'], B['same'], B['common'], A['unread'], B['unread'])),
 (2, 0.95, 0.85, A['share_at_4'] >= 0.93, '1485: at the ending 4 the table gives %d of %d days between (%.3f)' % (A['endings']['4']['right'], A['endings']['4']['days'], A['share_at_4'])),
 (3, 0.95, 0.85, B['share_at_4'] >= 0.93, '1486: at the ending 4 the table gives %d of %d days between (%.3f)' % (B['endings']['4']['right'], B['endings']['4']['days'], B['share_at_4'])),
 (4, 0.95, 0.85, others < 0.90, '1485: the best other ending gives %.3f' % others),
 (5, 0.85, 0.75, C['1481-1485']['changes'] > 90, '1485 less 1481 changes its value %d times (two rounded circles: %d)' % (C['1481-1485']['changes'], C['1481-1485']['circle_changes'])),
 (6, 0.90, 0.80, C['1485-1486']['changes'] > 90, '1486 less 1485 changes its value %d times (two rounded circles: %d)' % (C['1485-1486']['changes'], C['1485-1486']['circle_changes'])),
]
came = 0; brier = 0.0; b0 = 0.0
for k, p, f, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(x[1] for x in items), brier / len(items), b0 / len(items)))
