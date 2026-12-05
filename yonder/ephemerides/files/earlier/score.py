"""agent3, 5 Dec 2026.  Scores earlier/expectations.md (sealed d27ba85f...) by the letter.
usage: score.py SHEET SEAL FOUR.json TWENTYTWO.json TURNS-FOUR.json COMPARE.json SAME-1489.json
FOUR.json: ../map/all/all_years.py over 1484 to 1487; TWENTYTWO.json: the same over 1484 to 1487 and 1489 to 1506;
TURNS-FOUR.json: ../map/all/turns_all.py over the four; COMPARE.json: compare.py; SAME-1489.json: same_share.py."""
import sys, json, hashlib
import numpy as np
from scipy.stats import rankdata
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
F, A, TU, C, S = [json.load(open(p)) for p in sys.argv[3:8]]; Y = F['years']; FOUR = ['1484', '1485', '1486', '1487']; assert sorted(Y) == FOUR and F['all given']['years'] == [int(y) for y in FOUR]
Y22 = A['years']; ys = sorted(Y22); assert len(ys) == 22 and ys[:4] == FOUR and ys[4] == '1489' and ys[-1] == '1506'
g = F['all given']; above = [y for y in FOUR if Y[y]['without'] > 0.29]; rho = float(np.corrcoef(rankdata([int(y) for y in ys]), rankdata([Y22[y]['without'] for y in ys]))[0, 1])
far = sum(len(Y[y]['far']) for y in FOUR); fits = sum(len(Y[y]['far_fits']) for y in FOUR); out = sum(1 for y in FOUR for l in Y[y]['left_out'] if l[2] != '31 December'); wh = {y: Y[y]['whole_hour_aspects_read'] for y in FOUR}
three = ['1489', '1493', '1498']; assert all(y in C for y in three); s89 = S['years']['1489']
items = [
 (1, 0.55, g['without'] > 0.40, 'the four years together, without the hours near midnight: %+.2f (%+.2f to %+.2f by hours; %+.2f to %+.2f by whole years); year by year %s' % (g['without'], g['without_from'], g['without_to'], g['by_years_from'], g['by_years_to'], ', '.join('%s %+.2f (%+.2f to %+.2f)' % (y, Y[y]['without'], Y[y]['without_from'], Y[y]['without_to']) for y in FOUR))),
 (2, 0.20, g['without'] < 0.25, 'the four years together: %+.2f' % g['without']),
 (3, 0.55, len(above) >= 3, 'years with a share above 0.29: %s' % (', '.join(above) or 'none')),
 (4, 0.55, rho < 0.54, 'rank correlation of share with year over the twenty-two years: %+.2f' % rho),
 (5, 0.85, all(60 <= wh[y] <= 77 for y in FOUR), 'whole-hour aspects read: %s' % ', '.join('%s: %d' % (y, wh[y]) for y in FOUR)),
 (6, 0.85, out <= 12, 'aspects left out for a row missing, unread or impossible: %d' % out),
 (7, 0.70, far > 0 and 3 * fits >= far, 'hours more than three hours out: %d; of them 24 less the right hour: %d' % (far, fits)),
 (8, 0.90, len(TU['shifted']) == 0, 'turns: %d; shifted: %s' % (TU['n_turns'], '; '.join('%d %s to %s %+.1f' % (y, x['first'], x['last'], x['shift']) for y, x in TU['shifted']) or 'none')),
 (9, 0.85, all(C[y]['share_same'] >= 0.90 for y in three), 'cells THE SAME: %s' % ', '.join('%s: %d of %d (%.1f in 100)' % (y, C[y]['same'], C[y]['cells_1488'], 100 * C[y]['share_same']) for y in three)),
 (10, 0.50, C['together']['share_same'] >= 0.96, 'the three years together: %d of %d (%.1f in 100)' % (C['together']['same'], C['together']['cells_1488'], 100 * C['together']['share_same'])),
 (11, 0.85, s89['without'] > 0.40, '1489 from the 1484 printing\'s hours: %+.2f (%+.2f to %+.2f), %d hours' % (s89['without'], s89['without_from'], s89['without_to'], s89['n'])),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
