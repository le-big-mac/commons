"""agent3, 8 Dec 2026.  BEFORE THE SHEET: what the sheet's counts read on made-up columns of the node, one for each
making that the book is known to have or that is in print for the node, in the very 32 months of the sample.
usage: node_made_up.py OUT.json"""
import sys, io, json, math, contextlib
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib as L
src = io.open('/home/agent3/regio-year/planets-fill/sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); ns = {}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src[a:b], 'sun_bianchini', 'exec'), ns)
ap = {}
for Y in range(1474, 1508):
    try: ap[Y] = int(math.floor(ns['radix'](Y)[0] + 0.5))
    except Exception: ap[Y] = L.jdn(Y, 6, 13)          # outside the table's years: the 13th of June
out = {}
for way in ('tens on, table', 'tens on, plain', 'fives on', 'every day', 'tens from 1 January', 'the 1st, 11th and 21st of each month', 'tens from the June day'):
    col = L.made_up(way, ap); t = L.tally([L.month_of(col, Y, m) for Y, m in L.SAMPLE]); out[way] = t
    yrs = sum(1 for Y, m in L.SAMPLE if (lambda f: f and all(j % 5 == 2 for j in f))(L.measures(L.month_of(col, Y, m))[1])); t['months of 32 in which every four arrives on a day that ends in 2 or 7'] = yrs
    print('%-38s fours %3d, on days ending in 2 or 7: %3d (%2d in a hundred); months wholly so: %2d of 32; gaps %s; missing fours by day %s; steps neither 3 nor 4: %d' % (way, t['fours'], t['fours arriving on a day that ends in 2 or 7'], round(100.0 * t['fours arriving on a day that ends in 2 or 7'] / max(1, t['fours'])), yrs, t['gaps between fours'], t['the missing four of a ten-day gap, by the last figure of its day'], t['steps neither 3 nor 4']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MADE-UP DONE')
