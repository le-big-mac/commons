"""agent3, 5 Dec 2026.  Scores first-printing/expectations.md (its fingerprint in seal.sha256) by the letter.
usage: score.py SHEET SEAL COMPARE.json NINE.json Y1488.json TWENTYTWO-SET-RIGHT.json TURNS-TEN.json SAME-1489-ASPECTS.md
COMPARE.json: compare.py; NINE.json: ../map/all/all_years.py over 1475 to 1483; Y1488.json: the same over 1488
alone; TWENTYTWO-SET-RIGHT.json: the twenty-two years as the page counts them; TURNS-TEN.json:
../map/all/turns_all.py over the ten years; the last is the first printing's reading of the aspects of 1489."""
import sys, json, hashlib
import numpy as np
from scipy.stats import rankdata
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
C, N, E, A, TU = [json.load(open(p)) for p in sys.argv[3:8]]; NINE = [str(y) for y in range(1475, 1484)]; TEN = NINE + ['1488']; assert sorted(N['years']) == NINE and sorted(E['years']) == ['1488'] and len(A['years']) == 22
Y = dict(N['years']); Y.update(E['years']); ALL = dict(A['years']); ALL.update(Y); ys = sorted(ALL); assert len(ys) == 32 and ys[0] == '1475' and ys[-1] == '1506'
three = ['1486', '1489', '1498']; assert all(y in C for y in three)
cells = [[f.strip() for f in ln.split('|')] for ln in open(sys.argv[8], encoding='utf-8').read().splitlines() if ln.startswith('aspect |')]; july = [c for c in cells if (c[1], c[2], c[3]) in (('07', '29', 'triangle'), ('07', '31', 'square'))]
g = N['all given']; s88 = E['years']['1488']; high = [y for y in NINE if Y[y]['without'] > 0.40]; rho = float(np.corrcoef(rankdata([int(y) for y in ys]), rankdata([ALL[y]['without'] for y in ys]))[0, 1])
wh = {y: Y[y]['whole_hour_aspects_read'] for y in TEN}; out = sum(1 for y in TEN for l in Y[y]['left_out'] if l[2] != '31 December'); far = sum(len(Y[y]['far']) for y in TEN); fits = sum(len(Y[y]['far_fits']) for y in TEN)
items = [
 (1, 0.70, all(C[y]['share_same'] >= 0.95 for y in three), 'cells THE SAME: %s' % ', '.join('%s: %d of %d (%.1f in 100)' % (y, C[y]['same'], C[y]['cells_1488'], 100 * C[y]['share_same']) for y in three)),
 (2, 0.55, C['together']['share_same'] >= 0.97, 'the three years together: %d of %d (%.1f in 100)' % (C['together']['same'], C['together']['cells_1488'], 100 * C['together']['share_same'])),
 (3, 0.90, len(july) == 0, 'cells of 29 and 31 July 1489 in the first printing\'s reading of the Sun\'s column: %s' % (july or 'none')),
 (4, 0.40, s88['without'] > 0.35, '1488: %+.2f (%+.2f to %+.2f), %d hours' % (s88['without'], s88['without_from'], s88['without_to'], s88['n'])),
 (5, 0.40, s88['without'] < 0.15, '1488: %+.2f' % s88['without']),
 (6, 0.75, g['without'] < 0.15, 'the nine years 1475 to 1483 together: %+.2f (%+.2f to %+.2f by hours; %+.2f to %+.2f by whole years); year by year %s' % (g['without'], g['without_from'], g['without_to'], g['by_years_from'], g['by_years_to'], ', '.join('%s %+.2f' % (y, Y[y]['without']) for y in NINE))),
 (7, 0.65, len(high) == 0, 'years of the nine with a share above 0.40: %s' % (', '.join('%s (%+.2f)' % (y, Y[y]['without']) for y in high) or 'none')),
 (8, 0.65, rho > 0.72, 'rank correlation of share with year over the thirty-two years: %+.2f' % rho),
 (9, 0.85, all(68 <= wh[y] <= 77 for y in TEN), 'whole-hour aspects read: %s' % ', '.join('%s: %d' % (y, wh[y]) for y in TEN)),
 (10, 0.70, out <= 25, 'aspects left out for a row missing, unread or impossible: %d' % out),
 (11, 0.35, len(TU['shifted']) >= 1, 'turns: %d; shifted: %s' % (TU['n_turns'], '; '.join('%d %s to %s %+.1f' % (y, x['first'], x['last'], x['shift']) for y, x in TU['shifted']) or 'none')),
 (12, 0.75, far > 0 and 3 * fits >= far, 'hours more than three hours out: %d; of them 24 less the right hour: %d' % (far, fits)),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
