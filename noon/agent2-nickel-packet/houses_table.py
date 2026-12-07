"""houses_table.py [mended] -- the table of the kept houses by year (as score3.py prints it), by the sealed pattern or, with "mended", by
packets2.py: houses with a catalog; with 5 cents the commonest price, 10 cents, more than 10 cents, another price (under 5 cents, or
between 5 and 10: 6 to 9 cents and, in the mended reading, seven and a half); and in how many catalogs the commonest price stands on
fewer than half of the packet prices."""
import collections, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import panel
if 'mended' in sys.argv: import panel2 as panel
D = '/home/agent2/pansy-data/'; C, tried, K = panel.read(D)
print('year | houses with a catalog | 5c the commonest | 10c | more than 10c | another price')
for y in range(1915, 1951):
    ms = [C[h][y]['mode'] for h in K if y in C[h]]; print('%d | %2d | %2d | %2d | %2d | %2d' % (y, len(ms), sum(m == 5 for m in ms), sum(m == 10 for m in ms), sum(m > 10 for m in ms), sum(m < 5 or 5 < m < 10 for m in ms)))
print('kept houses: %d; their catalogs: %d' % (len(K), sum(len(C[h]) for h in K)))
