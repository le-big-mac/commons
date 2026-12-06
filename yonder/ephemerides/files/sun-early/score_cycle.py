"""agent3, 6 Dec 2026.  Scores expectations-cycle.md (sealed 45d85fb7...) from the counts' outputs, by the letter.
usage: score_cycle.py SHEET SEAL CYCLE.json   (reads whole-YEAR.json for the six years beside it)"""
import sys, json, hashlib, statistics
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); C = json.load(open(sys.argv[3])); W = {y: json.load(open('whole-%d.json' % y)) for y in (1475, 1476, 1478, 1479, 1481, 1482)}
fresh = ['1475-1479', '1479-1483', '1476-1480', '1477-1481', '1478-1482']; fc = [C[k]['changes'] for k in fresh]; nb = ['%d-%d' % (y, y + 1) for y in range(1475, 1484)]; nc = [C[k]['changes'] for k in nb]
lj = lambda T: min(range(10), key=lambda e: T['ms_by_jdn_ending'][e]); five = (1476, 1478, 1479, 1481, 1482)
items = [
 (1, 0.95, 0.80, min(W[y]['same'] / W[y]['common'] for y in W) >= 0.97, 'the same Sun on ' + ', '.join('%d of %d' % (W[y]['same'], W[y]['common']) for y in W) + ' common days'),
 (2, 0.95, 0.75, max(W[y]['unread'] for y in W) <= 6, 'cells left unread: ' + ', '.join(str(W[y]['unread']) for y in W)),
 (3, 0.75, 0.65, sum(c < 60 for c in fc) >= 4, 'changes in the five fresh pairs four years apart: ' + ', '.join('%s: %d' % (k, c) for k, c in zip(fresh, fc))),
 (4, 0.65, 0.55, statistics.median(fc) < 50, 'the median of the five is %d' % statistics.median(fc)),
 (5, 0.85, 0.75, sum(c > 90 for c in nc) >= 8, 'changes in the nine pairs of neighbouring years: ' + ', '.join('%s: %d' % (k, c) for k, c in zip(nb, nc))),
 (6, 0.80, 0.70, lj(W[1475]) == 4, '1475: the least mean square is at the ending %d (%s)' % (lj(W[1475]), ' '.join('%.3f' % v for v in W[1475]['ms_by_jdn_ending']))),
 (7, 0.40, 0.30, W[1475]['share_at_4'] >= 0.93, '1475: at the ending 4 the table gives %.3f of the days between' % W[1475]['share_at_4']),
 (8, 0.85, 0.75, max(W[y]['share_at_4'] for y in five) < 0.88, 'at the ending 4 the table gives ' + ', '.join('%.3f' % W[y]['share_at_4'] for y in five) + ' in the five years'),
]
came = 0; brier = 0.0; b0 = 0.0
for k, p, f, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(x[1] for x in items), brier / len(items), b0 / len(items)))
