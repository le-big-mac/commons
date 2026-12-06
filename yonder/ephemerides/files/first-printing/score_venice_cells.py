"""agent3, 6 Dec 2026.  Scores expectations-venice-cells.md (its fingerprint in seal-venice-cells.sha256) by the
letter, from venice_compare.py's output.     usage: score_venice_cells.py SHEET SEAL VENICE-COMPARE.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
C = json.load(open(sys.argv[3])); assert not C['missing_readers'], C['missing_readers']; assert (C['venice_moon'][1], C['venice_january_1502'][1], C['augsburg_planets'][1], C['venice_planets'][1], C['venice_cells']) == (16, 2, 8, 11, 29)
items = [
 (1, 0.70, C['venice_moon'][0] >= 14, 'of the sixteen Moon cells, the Venice printing has the hand\'s number in %d' % C['venice_moon'][0]),
 (2, 0.70, C['venice_january_1502'][0] == 2, 'on 3 and 4 January 1502 the Venice printing has the Augsburg printing\'s minutes in %d of the two rows' % C['venice_january_1502'][0]),
 (3, 0.80, C['augsburg_planets'][0] >= 7, 'of the eight planets\' and node\'s cells, the Augsburg printing has the hand\'s 4 in %d' % C['augsburg_planets'][0]),
 (4, 0.65, C['venice_planets'][0] >= 9, 'of the eleven planets\' and node\'s cells, the Venice printing has the hand\'s 4 in %d' % C['venice_planets'][0]),
 (5, 0.25, len(C['set_right_between_the_settings']) >= 1, 'cells with the printed figure in the Venice printing and the hand\'s in the Augsburg printing: %d%s' % (len(C['set_right_between_the_settings']), '' if not C['set_right_between_the_settings'] else ' (' + ', '.join(C['set_right_between_the_settings']) + ')')),
 (6, 0.60, C['venice_not_read'] <= 2, 'cells of the twenty-nine that could not be read in the Venice printing: %d' % C['venice_not_read']),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
