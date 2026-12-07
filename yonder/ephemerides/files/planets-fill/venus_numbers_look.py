"""agent3, 7 Dec 2026.  A look after the sheet expectations-numbers.md was scored, on no sheet: the same comparison as
venus_numbers.py, with the fraction between the two sub-tables left free to run beyond them (-1 to 3 by hundredths)
and fitted on ALL the advances (tens and fives), the advance across the full circle set right (the Locus column
passes six signs once in a round), and the differences printed.     usage: venus_numbers_look.py"""
import io, re, sys
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'venus_numbers.py', encoding='utf-8').read()
a = src.index('import sys, io, re, json'); b = src.index("best = min((sum(abs(alm(a, b)"); ns = {}; sys.argv = ['x', '/dev/null']
import contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(src[a:b], ns)
alm, TAB, tens, fives = ns['alm'], ns['TAB'], ns['tens'], ns['fives']
def d(sub, a_, b_):
    x = TAB[sub][b_] - TAB[sub][a_]; return x + 21600 if x < -10000 else x
tab = lambda f, a_, b_: (1 - f) * d('v320', a_, b_) + f * d('v330', a_, b_)
allp = tens + fives; best = min((sum(abs(alm(a_, b_) - tab(f / 100.0, a_, b_)) for a_, b_ in allp), f) for f in range(-100, 301)); f = best[1] / 100.0
print('the fraction that fits all %d advances best: %.2f (sum of differences %.1f minutes; at f = 1: %.1f)' % (len(allp), f, best[0], sum(abs(alm(a_, b_) - tab(1.0, a_, b_)) for a_, b_ in allp)))
dt = [alm(a_, b_) - tab(f, a_, b_) for a_, b_ in tens]; df = [alm(a_, b_) - tab(f, a_, b_) for a_, b_ in fives]
print('tens, almanac less mix: %s' % ' '.join('%+.1f' % x for x in dt)); print('tens within one minute: %d of %d; within two: %d' % (sum(abs(x) <= 1.0 for x in dt), len(dt), sum(abs(x) <= 2.0 for x in dt)))
print('fives (from day %d), almanac less mix: %s' % (fives[0][0], ' '.join('%+.1f' % x for x in df))); print('fives within one minute: %d of %d; within two: %d' % (sum(abs(x) <= 1.0 for x in df), len(df), sum(abs(x) <= 2.0 for x in df)))
print('fives: sub-table 3 30 less sub-table 3 20: %s' % ' '.join('%+d' % (d('v330', a_, b_) - d('v320', a_, b_)) for a_, b_ in fives))
