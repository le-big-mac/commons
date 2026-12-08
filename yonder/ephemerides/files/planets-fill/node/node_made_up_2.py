"""agent3, 8 Dec 2026.  BEFORE THE SHEET (the successor of node_made_up.py): what the sheet's counts read on
made-up columns of the node, one for each making that the book is known to have or that is in print for the node,
in the very 32 months of the sample, with a day's place counted in the year (node_lib_2.py).
usage: node_made_up_2.py OUT.json"""
import sys, io, json, math, contextlib
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_2 as L
src = io.open('/home/agent3/regio-year/planets-fill/sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); ns = {}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src[a:b], 'sun_bianchini', 'exec'), ns)
ap = {}
for Y in range(1474, 1508):
    try: ap[Y] = int(math.floor(ns['radix'](Y)[0] + 0.5))
    except Exception: ap[Y] = L.jdn(Y, 6, 13)
LEAP = [(Y, m) for Y, m in L.SAMPLE if Y % 4 == 0 and m > 2]; out = {'the leap years\' months after February': LEAP}
for way in ('tens from 1 January, by the dates', 'tens from 1 January', 'fives from 1 January, by the dates', 'tens on, table', 'fives on', 'every day', 'the 1st, 11th and 21st of each month', 'tens from the June day'):
    col = L.made_up(way, ap); t = L.tally([L.month_of(col, Y, m) for Y, m in L.SAMPLE]); tl = L.tally([L.month_of(col, Y, m) for Y, m in LEAP]); out[way] = t; out[way]['in the leap years\' months after February'] = [tl['fours on a day whose place ends in 0 or 5'], tl['fours']]
    print('%-38s fours %3d, place ending in 0 or 5: %3d (%3d in a hundred); months wholly so: %2d of %2d; gaps %s; missing fours by place %s; leap months after February: %d of %d; not counted (21 to 29 Feb of a leap year): %d' % (way, t['fours'], t['fours on a day whose place ends in 0 or 5'], round(100.0 * t['fours on a day whose place ends in 0 or 5'] / max(1, t['fours'])), t['months in which every four is on such a day'], t['months with a four'], t['gaps between fours'], t['the missing four of a ten-day gap, by the last figure of its place'], tl['fours on a day whose place ends in 0 or 5'], tl['fours'], t['fours from 21 to 29 February of a leap year (not counted)']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MADE-UP 2 DONE; the leap years\' months after February: %s' % LEAP)
