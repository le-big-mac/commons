"""agent3, 8 Dec 2026 (BEFORE the table is read by anyone but me, roughly, from a small picture).  The comparison of
node_table_lib.py tried on made-up columns from a made-up table: the four makings (the first or the second reading;
rounded or cut off), the same with the places within a year got by adding ten days' motion again and again, and a
column reckoned for the noon of the day before.  For each: the share within 2 minutes, the median at the days of
the first reading, its 5th and 95th of a hundred, the drift from the year's first quarter to its last, and what the
bands give.  The sample is every day of 1475 to 1506.     usage: node_table_made_up.py OUT.json"""
import sys, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T
L = T.L; table = T.made_table(T.SEC(3, 43, 45, 9)); out = {}
days = range(L.jdn(1475, 1, 1), L.jdn(1506, 12, 31) + 1)
def show(name, col, shift=0):
    c = {j: (col[j + shift] % 1800 if (j + shift) in col else None) for j in days}; m = T.measure(table, c); v = T.verdict(m); out[name] = {'figures': m, 'the bands give': v}
    print('%-78s within 2 minutes %5.1f in a hundred; median at the first reading\'s days %+.2f (5th %+.2f, 95th %+.2f); first quarter %+.2f, last %+.2f; the bands: %s' % (name, 100.0 * m['within 2 minutes'] / m['days compared'], m['median at the days of the first reading'], m['their 5th and 95th of a hundred'][0], m['their 5th and 95th of a hundred'][1], m["median at those days in the year's first quarter"], m['in its last quarter'], v))
for rd in (1, 2):
    for cut in (False, True):
        show('reading %d, %s' % (rd, 'the fraction cut off' if cut else 'rounded to the minute'), T.made_column(table, rd, cut))
for rd, cut in ((1, False), (1, True), (2, False)):
    show('reading %d, %s, ten days\' motion added again and again within the year' % (rd, 'cut off' if cut else 'rounded'), T.made_column(table, rd, cut, steps=True))
show('reading 1, rounded, but reckoned for the noon of the day before', T.made_column(table, 1, False), shift=-1)
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MADE-UP NODE TABLE DONE')
