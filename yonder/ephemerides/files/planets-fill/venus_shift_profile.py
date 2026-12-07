"""agent3, 7 Dec 2026.  A look after expectations-numbers-2.md was scored, on no sheet: for the two rounds of Venus
compared with Bianchini's table, how the sum of differences runs with the shift (by tenths of a day) and with the
fraction between the two sub-tables.  The same reckoning as venus_numbers_2.py (its text is run up to the fit), but a
row whose first figure (the sign) breaks the run by whole signs, in the print or in both readings, is first set right
by its neighbour, and a difference is taken modulo a sign of sixty degrees (3,600 minutes).     usage: venus_shift_profile.py N FOLDER SUBA SUBB"""
import io, sys, contextlib
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'venus_numbers_2.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, math'); b = src.index("allp = tens + fives; best = min("); ns = {}
argv = sys.argv[:]; sys.argv = ['x'] + argv[1:] + ['/dev/null']
with contextlib.redirect_stdout(io.StringIO()): exec(src[a:b], ns)
TAB = ns['TAB']; mended = []
for sub in TAB:          # a row whose first figure (the sign) breaks the run by whole signs is set right by its neighbour: Locus moves less than thirty degrees from row to row
    days = sorted(TAB[sub])
    for x, y in zip(days, days[1:]):
        k = round((TAB[sub][x] - TAB[sub][y]) / 3600.0)
        if k: TAB[sub][y] += 3600 * k; mended.append('%s day %d (%+d signs)' % (sub, y, k))
print('rows set right by whole signs: %s' % (', '.join(mended) or 'none'))
res, tens, fives = ns['res'], ns['tens'], ns['fives']; allp = tens + fives
fold = lambda x: x - 3600.0 * round(x / 3600.0)
S = lambda f, d, P: sum(abs(fold(x)) for x in res(f, d, P))
print('round %s, sub-tables %s and %s: the sum of differences in minutes over %d advances (%d tens, %d fives), by shift (across) and fraction (down):' % (argv[1], argv[3], argv[4], len(allp), len(tens), len(fives)))
shifts = [k / 10.0 for k in range(-3, 13)]; print('   f\\d  ' + ' '.join('%+5.1f' % d for d in shifts))
for f in (0.0, 0.25, 0.5, 0.75, 1.0): print('  %.2f  %s' % (f, ' '.join('%5.0f' % S(f, d, allp) for d in shifts)))
best = min((S(fi / 20.0, di / 20.0, allp), fi / 20.0, di / 20.0) for fi in range(0, 21) for di in range(-60, 61)); f, d = best[1], best[2]
rf = [fold(x) for x in res(f, d, fives)]; rt = [fold(x) for x in res(f, d, tens)]
print('best: f = %.2f, d = %+.2f, sum %.1f; fives within one minute %d of %d, within two %d; tens within one %d of %d, within two %d' % (f, d, best[0], sum(abs(x) <= 1 for x in rf), len(rf), sum(abs(x) <= 2 for x in rf), sum(abs(x) <= 1 for x in rt), len(rt), sum(abs(x) <= 2 for x in rt)))
