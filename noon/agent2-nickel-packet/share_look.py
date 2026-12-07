"""share_look.py -- a look made after sheet 3's score: the commonest price flips when a catalog passes from a little more than half to a
little less.  So here the same houses are followed by a measure that does not flip: the share of a catalog's packet prices that stand at
5 cents.  For each year: the mean of that share over the kept houses with a catalog; and, over the houses with a catalog in the year
and in the year before, the mean change of the share and how many houses fell or rose by 25 in 100 or more.  Then the houses whose
commonest price went from 5 cents to 10 or more with the catalog of 1925, each with its share in 1924 and 1925."""
import statistics as st, sys
sys.path.insert(0, '/home/agent2/pansy'); import panel
if 'mended' in sys.argv: import panel2 as panel          # the mended pattern (packets2.py)
D = '/home/agent2/pansy-data/'; C, tried, K = panel.read(D)
print('year | houses | mean share of packet prices at 5c, in 100 | at 10c | houses also in the year before | mean change of the share at 5c | houses down by 25 or more | up by 25 or more')
for y in range(1915, 1951):
    hs = [h for h in K if y in C[h]]; both = [h for h in hs if y - 1 in C[h]]; d = [100 * (C[h][y]['s5'] - C[h][y - 1]['s5']) for h in both]
    print('%d | %2d | %3.0f | %3.0f | %2d | %s | %s | %s' % (y, len(hs), 100 * st.mean(C[h][y]['s5'] for h in hs), 100 * st.mean(C[h][y]['s10'] for h in hs), len(both), ('%+5.1f' % st.mean(d)) if d else '    -', sum(x <= -25 for x in d) if d else '-', sum(x >= 25 for x in d) if d else '-'))
cl = lambda m: 'n' if m == 5 else 'hi' if m >= 10 else 'o'
for y in (1919, 1925):
    ch = sorted((100 * (C[h][y]['s5'] - C[h][y - 1]['s5']), h) for h in K if y in C[h] and y - 1 in C[h] and (cl(C[h][y - 1]['mode']), cl(C[h][y]['mode'])) == ('n', 'hi'))
    print(); print('the %d houses whose commonest price went from 5 cents to 10 or more with the catalog of %d: the share of their packet prices at 5c, in 100, the year before and that year' % (len(ch), y))
    for d, h in ch: print('  %-42s %3.0f -> %3.0f' % (h[:42], 100 * C[h][y - 1]['s5'], 100 * C[h][y]['s5']))
    print('  down by 25 or more: %d; by 10 to 25: %d; by less than 10: %d' % (sum(d <= -25 for d, h in ch), sum(-25 < d <= -10 for d, h in ch), sum(d > -10 for d, h in ch)))
