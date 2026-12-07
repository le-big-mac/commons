"""second_look.py -- counts made for the plain reader's second report, by the mended reading (panel2.py), each a thing it had counted
from the page's pictures or asked."""
import collections, sys
sys.path.insert(0, '/home/agent2/pansy'); import panel2 as panel
D = '/home/agent2/pansy-data/'; C, tried, K = panel.read(D); m = lambda h, y: C[h][y]['mode'] if y in C[h] else None; s5 = lambda h, y: C[h][y]['s5']
# (a) the houses above five cents in 1919 with a catalog of 1920: how many had five cents in some earlier year of the count
a = [h for h in K if m(h, 1919) and m(h, 1919) > 5 and m(h, 1920)]; had = [h for h in a if any(m(h, y) == 5 for y in range(1915, 1919))]
print('(a) houses above five cents in 1919 with a catalog of 1920: %d (stayed above %d, came back to five %d); of them with five cents in some year from 1915 to 1918: %d (stayed above %d, came back %d); of those at ten cents or more in 1919: %d, came back %d; at seven and a half or eight: %d, came back %d' % (
    len(a), sum(m(h, 1920) > 5 for h in a), sum(m(h, 1920) == 5 for h in a), len(had), sum(m(h, 1920) > 5 for h in had), sum(m(h, 1920) == 5 for h in had), sum(m(h, 1919) >= 10 for h in had), sum(m(h, 1919) >= 10 and m(h, 1920) == 5 for h in had), sum(m(h, 1919) < 10 for h in had), sum(m(h, 1919) < 10 and m(h, 1920) == 5 for h in had)))
# (b) the 1930s, with all three years 1927 to 1929 asked for
b = [h for h in K if all(m(h, y) and m(h, y) >= 10 for y in (1927, 1928, 1929)) and any(m(h, y) for y in range(1931, 1937))]; ever = [h for h in b if any(m(h, y) == 5 for y in range(1931, 1937))]
print('(b) houses with ten cents or more in each of 1927, 1928 and 1929 and a catalog in 1931 to 1936: %d; with five cents the commonest in at least one year of 1931 to 1936: %d; the most in one year: %d' % (len(b), len(ever), max(sum(m(h, y) == 5 for h in b) for y in range(1931, 1937))))
# (c) the houses whose share at five cents fell by 25 in 100 or more in 1925
c = [h for h in K if m(h, 1924) and m(h, 1925) and s5(h, 1925) - s5(h, 1924) <= -0.25]
print('(c) houses whose share at five cents fell by 25 in 100 or more in 1925: %d; with five cents the commonest in 1924: %d; with ten cents or more already: %d' % (len(c), sum(m(h, 1924) == 5 for h in c), sum(m(h, 1924) >= 10 for h in c)))
# (d) the houses that left five cents in 1921
d = [h for h in K if m(h, 1920) == 5 and m(h, 1921) and m(h, 1921) > 5]
print('(d) houses that left five cents in 1921: %d; of them that had come back to it in 1920 (above five in 1919, five in 1920): %d' % (len(d), sum(1 for h in d if m(h, 1919) and m(h, 1919) > 5)))
# (f) the year 1925
no25 = [h for h in K if m(h, 1924) and not m(h, 1925)]
print('(f) kept houses with a catalog: 1924 %d, 1925 %d, 1926 %d; with a catalog of 1924 and none of 1925: %d, of them with five cents in 1924: %d, and of those with five cents in 1926: %d' % (sum(1 for h in K if m(h, 1924)), sum(1 for h in K if m(h, 1925)), sum(1 for h in K if m(h, 1926)), len(no25), sum(m(h, 1924) == 5 for h in no25), sum(m(h, 1924) == 5 and m(h, 1926) == 5 for h in no25)))
log = collections.defaultdict(list)
for l in open(D + 'panel/panel-log.tsv', encoding='utf-8'):
    h, y, i, code, size, n = l.rstrip('\n').split('\t')
    if y == '1925' and h in no25: log[h].append((code, int(n)))
print('    what the fetch found for those houses in 1925 (answer, units of each item tried): ' + '; '.join('%s: %s' % (h[:24], ' '.join('%s/%d' % t for t in log[h]) or 'no item in the list') for h in no25))
# (g) for the plain reader's third report: the houses that left five cents in 1918 or 1919, into 1920
left = [h for h in K if (m(h, 1917) == 5 and m(h, 1918) and m(h, 1918) > 5) or (m(h, 1918) == 5 and m(h, 1919) and m(h, 1919) > 5)]
print('(g) houses that left five cents with the catalog of 1918 or of 1919: %d; with a catalog of 1920: %d; above five cents in 1920: %d; back at five cents in 1920: %d' % (len(left), sum(1 for h in left if m(h, 1920)), sum(1 for h in left if m(h, 1920) and m(h, 1920) > 5), sum(1 for h in left if m(h, 1920) == 5)))
# (h) the nickel of 1932 to 1941: how many houses make the moves
mv = collections.Counter(); back = away = 0
for h in K:
    for y in range(1932, 1942):
        a, b = m(h, y - 1), m(h, y)
        if a and b and a > 5 and b == 5: back += 1; mv[h] += 1
        if a and b and a == 5 and b > 5: away += 1; mv[h] += 1
some = [h for h in K if any(m(h, y) == 5 for y in range(1932, 1942))]; allten = [h for h in some if all(m(h, y) == 5 for y in range(1932, 1942))]; most = mv.most_common(6)
print('(h) 1932 to 1941: moves to five cents from a higher price %d, away from it %d; houses that make them: %d; the six that make the most: %d moves; houses with five cents the commonest in some year: %d; in every year: %d' % (back, away, len(mv), sum(n for h, n in most), len(some), len(allten)))
