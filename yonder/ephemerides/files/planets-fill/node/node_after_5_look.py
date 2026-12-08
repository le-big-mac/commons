"""agent3, 8 Dec 2026 (written AFTER the count of the fifth sheet; a look, on no sheet).  The fifth sample's 41 months
were read for the turn of the year; here they are counted as the earlier samples were (node_lib_2.py, tally): how
many of their larger steps arrive on a day whose place ends in 0 or 5, and the ten-day gaps.  December 1485, whose
pictures were cut wrongly, has no day that stands and gives nothing.  And for the turns of the year: the steps
that arrive from 22 December to 6 January, as the count's rows have them, with the dates of the larger ones.
usage: node_after_5_look.py OUT.json"""
import sys, io, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_2 as L, node_lib_6 as L6
D = '/home/agent3/regio-year/planets-fill/node/'; src = io.open(D + 'node_count_b.py', encoding='utf-8').read(); i = src.index('def reading'); j = src.index('months = []'); ns = {'io': io}; exec(src[i:j], ns); reading = ns['reading']
def month(Y, m):
    ml = L.MLEN(Y, m); a = reading(D + 'read5-%d-%02d/report.md' % (Y, m), m, ml); return {L.jdn(Y, m, d): (int(a[d][0]) * 60 + int(a[d][1]) if d in a and a[d][0].isdigit() and a[d][1].isdigit() else None) for d in range(1, ml + 1)}
out = {}
for name, sel in (('the 28 Decembers', lambda x: x[1] == 12), ('the 13 Januaries', lambda x: x[1] == 1), ('all 41 months', lambda x: True)):
    months = [(Y, m, month(Y, m)) for Y, m in L6.SAMPLE5 if sel((Y, m))]; t = L.tally(months); g = t['the missing four of a ten-day gap, by the last figure of its place']
    out[name] = {'months': len(months), 'steps read': t['steps read'], 'steps neither 3 nor 4': t['steps neither 3 nor 4'], 'fours': t['fours'], 'on a place ending in 0 or 5': t['fours on a day whose place ends in 0 or 5'], 'by place': t['fours by the last figure of the place'], 'months wholly so': t['months in which every four is on such a day'], 'months with a four': t['months with a four'], 'ten-day gaps by the place of the missing four': g, 'gaps': t['gaps between fours']}
    x = out[name]; print('%s: %d months; steps read %d, neither 3 nor 4: %d; fours %d, on a place ending in 0 or 5: %d (%.0f in a hundred); by place %s; months wholly so %d of %d; ten-day gaps by the missing four\'s place %s' % (name, x['months'], x['steps read'], x['steps neither 3 nor 4'], x['fours'], x['on a place ending in 0 or 5'], 100.0 * x['on a place ending in 0 or 5'] / max(1, x['fours']), x['by place'], x['months wholly so'], x['months with a four'], g))
assert all(Y % 4 for Y, m in L6.SAMPLE5 if m == 1)          # the thirteen Januaries are all of common years
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('NODE AFTER 5 LOOK DONE')
