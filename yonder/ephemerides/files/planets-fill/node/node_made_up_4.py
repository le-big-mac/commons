"""agent3, 8 Dec 2026.  BEFORE THE THIRD SHEET: what its counts read on made-up columns in the very 24 months of the
third sample (node_lib_4.py), by node_lib_2.py's tally.     usage: node_made_up_4.py OUT.json"""
import sys, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_2 as L, node_lib_3 as L3, node_lib_4 as L4
out = {}
for way in ('leap years begun on 2 January', 'tens from 1 January, by the dates', 'fives from 1 January, by the dates', 'tens on, table', 'every day', 'the 1st, 11th and 21st of each month'):
    col = L3.made_up(way); t = L.tally([L.month_of(col, Y, m) for Y, m in L4.SAMPLE3]); out[way] = t; f = t['fours']; g = t['fours on a day whose place ends in 0 or 5']
    print('%-40s fours %3d, on a place ending in 0 or 5: %3d (%3d in a hundred); months wholly so %2d of %2d; gaps %s; missing fours by place %s' % (way, f, g, round(100.0 * g / max(1, f)), t['months in which every four is on such a day'], t['months with a four'], t['gaps between fours'], t['the missing four of a ten-day gap, by the last figure of its place']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MADE-UP 4 DONE: %s' % L4.SAMPLE3)
