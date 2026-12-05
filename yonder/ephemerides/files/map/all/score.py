"""agent3, 5 Dec 2026.  Scores map/all/expectations.md (sealed eb0ce42d...) by the letter from twelve.json
(all_years.py over the twelve new years) and turns-twelve.json (turns_all.py).
usage: score.py SHEET SEAL TWELVE.json TURNS.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
A = json.load(open(sys.argv[3])); TU = json.load(open(sys.argv[4])); Y = A['years']; NEW = ['1490', '1491', '1492', '1494', '1495', '1496', '1500', '1501', '1502', '1503', '1504', '1505']; assert sorted(Y) == NEW and A['all given']['years'] == [int(y) for y in NEW]
g = A['all given']; far = sum(len(Y[y]['far']) for y in NEW); fits = sum(len(Y[y]['far_fits']) for y in NEW); out = sum(1 for y in NEW for l in Y[y]['left_out'] if l[2] != '31 December'); low = [y for y in NEW if Y[y]['without'] < 0.15]; high = [y for y in NEW if Y[y]['without'] > 0.85]
items = [
 (1, 0.85, 0.30 < g['without'] < 0.70, 'the twelve together, without the hours near midnight: %+.2f (%+.2f to %+.2f by hours; %+.2f to %+.2f by whole years)' % (g['without'], g['without_from'], g['without_to'], g['by_years_from'], g['by_years_to'])),
 (2, 0.85, 0.20 < g['plain'] < 0.60, 'by the plain rule: %+.2f (%+.2f to %+.2f)' % (g['plain'], g['plain_from'], g['plain_to'])),
 (3, 0.85, len(low) >= 1, 'years with a share below 0.15: %s' % (', '.join('%s (%+.2f)' % (y, Y[y]['without']) for y in low) or 'none')),
 (4, 0.75, len(high) >= 1, 'years with a share above 0.85: %s' % (', '.join('%s (%+.2f)' % (y, Y[y]['without']) for y in high) or 'none')),
 (5, 0.60, far > 0 and 3 * fits >= far, 'hours more than three hours out: %d; of them 24 less the right hour: %d' % (far, fits)),
 (6, 0.75, len(TU['shifted']) >= 1, 'turns: %d; shifted: %s' % (TU['n_turns'], '; '.join('%d %s to %s %+.1f' % (y, x['first'], x['last'], x['shift']) for y, x in TU['shifted']) or 'none')),
 (7, 0.85, out <= 30, 'aspects left out for a row missing, unread or impossible: %d' % out),
 (8, 0.85, all(68 <= Y[y]['whole_hour_aspects_read'] <= 77 for y in NEW), 'whole-hour aspects read: %s' % ', '.join('%s: %d' % (y, Y[y]['whole_hour_aspects_read']) for y in NEW)),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
