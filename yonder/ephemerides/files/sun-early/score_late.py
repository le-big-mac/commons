"""agent3, 6 Dec 2026.  Scores expectations-late.md (sealed c158016f...) from late_all.py's output, by the letter.
usage: score_late.py SHEET SEAL LATE.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); T = json.load(open(sys.argv[3])); Y = T['years']; o = T['tenth_days_1486_1506']
bad = [y for y in Y if Y[y]['same'] / Y[y]['common'] < 0.97 or Y[y]['unread'] > 6]; low = [y for y in Y if Y[y]['share'] < 0.90]; notbest = [y for y in Y if Y[y]['share'] <= Y[y]['best_other']]
items = [
 (1, 0.95, 0.70, not bad, ('every year within the line' if not bad else 'outside the line: ' + ', '.join(bad)) + '; unread cells in all: %d; common days apart in all: %d' % (sum(Y[y]['unread'] for y in Y), sum(Y[y]['common'] - Y[y]['same'] for y in Y))),
 (2, 0.70, 0.60, T['years_090'] >= 18, '0.90 or more in %d of 20 years (below: %s)' % (T['years_090'], ', '.join('%s %.3f' % (y, Y[y]['share']) for y in low) or 'none')),
 (3, 0.85, 0.75, T['years_best'] == 20, 'the ending 4 is the best in %d of 20 years%s' % (T['years_best'], (' (not in ' + ', '.join(notbest) + ')') if notbest else '')),
 (4, 0.70, 0.60, T['together'] >= 0.94, 'together %d of %d days between (%.3f)' % (T['right'], T['days'], T['together'])),
 (5, 0.85, 0.75, abs(Y['1493']['share'] - 0.982) <= 0.03 and abs(Y['1498']['share'] - 0.969) <= 0.03, '1493: %.3f (Ratdolt 0.982); 1498: %.3f (Ratdolt 0.969)' % (Y['1493']['share'], Y['1498']['share'])),
 (6, 0.85, 0.75, 9.92 <= o['ge'] <= 10.08, 'the tenth days of 1486 to 1506 (%d rows): 2°%.2f′ (give or take %.2f)' % (o['rows'], o['ge'], o['ge_se'])),
 (7, 0.80, 0.70, abs(o['year_less_alfonsine_s']) <= 12, 'the year is %+.1f seconds from the Alfonsine year (give or take %.1f)' % (o['year_less_alfonsine_s'], o['year_less_alfonsine_s_se'])),
]
came = 0; brier = 0.0; b0 = 0.0
for k, p, f, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; b0 += (f - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f, first number %.2f): %s: %s' % (k, p, f, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f (by the first numbers %.3f)' % (came, len(items), sum(x[1] for x in items), brier / len(items), b0 / len(items)))
