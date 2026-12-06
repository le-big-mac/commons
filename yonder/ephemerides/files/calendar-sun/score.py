"""agent3, 6 Dec 2026.  Scores expectations.md (sealed b5c22ff7...) from compare.json, by the letter.
usage: score.py SHEET SEAL COMPARE.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); C = json.load(open(sys.argv[3])); Y = C['years']; early = [str(y) for y in range(1475, 1485)]
best_early = max(early, key=lambda y: Y[y]['same']); ms = str(C['most_same']); differ = len(C['apart']) + len(C['unread'])
items = [
 (1, 0.40, 0.40, Y[best_early]['same'] >= 329, 'of 1475 to 1484 the most same dates has %s: %d of %d' % (best_early, Y[best_early]['same'], Y[best_early]['dates'])),
 (2, 0.95, 0.85, 1475 <= C['most_same'] <= 1484, 'the year with the most same dates of all thirty-two is %d (%d dates)' % (C['most_same'], C['most_same_dates'])),
 (3, 0.45, 0.35, C['most_same'] == 1475 and C['most_same_dates'] - C['next_dates'] >= 20, 'the most same dates: %d (%d); the next: %d (%d); 1475 has %d' % (C['most_same'], C['most_same_dates'], C['next'], C['next_dates'], Y['1475']['same'])),
 (4, 0.20, 0.20, C['most_same'] == 1477, 'the most same dates: %d; 1477 has %d' % (C['most_same'], Y['1477']['same'])),
 (5, 0.45, 0.45, Y[ms]['changes'] < 60, 'against %s the difference changes its value %d times through the year' % (ms, Y[ms]['changes'])),
 (6, 0.85, 0.75, C['straight']['ratio'] <= 1.3, 'straight stretches of ten days: all starting days together %.2f, the best %.2f, %.2f times that' % (C['straight']['all'], C['straight']['best'], C['straight']['ratio'])),
 (7, 0.95, 0.70, differ <= 3, 'the two readings differ in %d cells of %d (%d apart, %d with a cell unread)' % (differ, C['cells'], len(C['apart']), len(C['unread']))),
]
came = 0; brier = 0.0; b0 = 0.0
for k, p, f, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(x[1] for x in items), brier / len(items), b0 / len(items)))
