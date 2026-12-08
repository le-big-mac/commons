"""agent3, 8 Dec 2026.  BEFORE THE FOURTH SHEET: what its counts read on made-up columns in the very 16 months of the
fourth sample (node_lib_5.py), by node_lib_2.py's tally, with the share of fours on places ending in 4 or 9 beside it.
usage: node_made_up_5.py OUT.json"""
import sys, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_2 as L, node_lib_3 as L3, node_lib_5 as L5
out = {}
for way in ('leap years begun on 2 January', 'tens from 1 January, by the dates', 'tens from 1 January', 'fives from 1 January, by the dates', 'tens on, table', 'every day', 'the 1st, 11th and 21st of each month'):
    col = L3.made_up(way); t = L.tally([L.month_of(col, Y, m) for Y, m in L5.SAMPLE4]); out[way] = t; f = t['fours']; g = t['fours on a day whose place ends in 0 or 5']; p = t['fours by the last figure of the place']; e = p.get('4', 0) + p.get('9', 0)
    print('%-40s fours %3d, on a place ending in 0 or 5: %3d (%3d in a hundred), in 4 or 9: %3d (%3d in a hundred); gaps %s; missing fours by place %s' % (way, f, g, round(100.0 * g / max(1, f)), e, round(100.0 * e / max(1, f)), t['gaps between fours'], t['the missing four of a ten-day gap, by the last figure of its place']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MADE-UP 5 DONE: %s' % L5.SAMPLE4)
