"""agent3, 8 Dec 2026.  BEFORE THE SECOND SHEET: what its counts read on made-up columns, in the very 21 months of
the second sample (node_lib_3.py).     usage: node_made_up_3.py OUT.json"""
import sys, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_3 as L3
out = {}
for way in ('leap years begun on 2 January', 'leap years with a first stretch of eleven days', 'tens from 1 January, by the dates', 'tens from 1 January', 'fives from 1 January, by the dates', 'tens on, table', 'every day'):
    col = L3.made_up(way); t = L3.tally2([L3.month_of(col, Y, m) for Y, m in L3.SAMPLE2]); out[way] = t; g = t['leap months']; c = t['common Januaries']; s = t['step from 1 to 2 January']
    print('%-46s leap months: fours %2d, place ending in 1 or 6: %2d (%3d in a hundred), in 0 or 5: %2d; ten-day gaps %d, missing four at 6: %d | common Januaries: %2d of %2d on 0 or 5 | 1 to 2 January a four: leap %d of 8, common %d of 8' % (
        way, g['fours from 3 January on'], g['on a place ending in 1 or 6'], round(100.0 * g['on a place ending in 1 or 6'] / max(1, g['fours from 3 January on'])), g['on a place ending in 0 or 5'], g['ten-day gaps'], g['missing four at a place ending in 6'], c['on a place ending in 0 or 5'], c['fours'], len(s['a four, leap years']), len(s['a four, common years'])))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MADE-UP 3 DONE: %d months: %s' % (len(L3.SAMPLE2), L3.SAMPLE2))
