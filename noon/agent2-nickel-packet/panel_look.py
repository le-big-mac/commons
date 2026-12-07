"""panel_look.py [mended] -- looks at the panel made AFTER sheet 3 was scored (on no sheet).  With "mended" the catalogs are read by
packets2.py (which also reads the seven-and-a-half-cent packets of 1919).
(1) Year on year at the SAME houses: of the kept houses with a catalog in both of two successive years, how many kept five cents as
    their commonest price, how many LEFT it for a higher one (ten cents or more, or a price between five and ten), how many CAME BACK
    to it from a higher one, how many stayed above it; "other" is to or from a commonest price under five cents.  Beside these, as on
    sheet 3: five cents to ten or more, and ten or more to five.  This takes out the coming and going of houses.
(3) The 1930s at the houses that had left five cents (sheet 3's line 4), year by year.
(2) The houses that change with the catalog of 1918, 1919 and 1925 (sheet 3's "change": from 5 cents to 10 or more): the share of
    their units at 5 cents and at 10 cents in the year before, the year of the change and the two after, and each catalog's units."""
import collections, sys
sys.path.insert(0, '/home/agent2/pansy'); import panel
if 'mended' in sys.argv: import panel2 as panel          # the mended pattern (packets2.py), which also reads the seven-and-a-half-cent packets of 1919
D = '/home/agent2/pansy-data/'; C, tried, K = panel.read(D); cl = lambda m: 'n' if m == 5 else 'hi' if m >= 10 else 'o'
c4 = lambda m: 'lo' if m < 5 else 'n' if m == 5 else 'mid' if m < 10 else 'hi'; up = lambda a: a in ('mid', 'hi')
print('year | houses with a catalog in this year and the one before | kept 5c | LEFT 5c for a higher price | CAME BACK to 5c from a higher price | stayed above 5c | other | 5c -> 10c or more | 10c or more -> 5c')
for y in range(1916, 1951):
    t = collections.Counter()
    for h in K:
        if y in C[h] and y - 1 in C[h]:
            a, b = c4(C[h][y - 1]['mode']), c4(C[h][y]['mode']); t['both'] += 1; t['keep'] += a == 'n' and b == 'n'; t['left'] += a == 'n' and up(b); t['back'] += up(a) and b == 'n'; t['above'] += up(a) and up(b); t['n-hi'] += a == 'n' and b == 'hi'; t['hi-n'] += a == 'hi' and b == 'n'
    print('%d | %2d | %2d | %2d | %2d | %2d | %2d | %2d | %2d' % (y, t['both'], t['keep'], t['left'], t['back'], t['above'], t['both'] - t['keep'] - t['left'] - t['back'] - t['above'], t['n-hi'], t['hi-n']))
def before(h, y, k): return next((z for z in range(y - 1, y - k - 1, -1) if z in C[h]), None)
ch = {}
for h in K:
    for y in range(1916, 1927):
        if y in C[h] and C[h][y]['mode'] >= 10:
            p = before(h, y, 3)
            if p is not None and C[h][p]['mode'] == 5: ch[h] = y; break
f = lambda h, y: ('%3.0f/%3.0f (%4d)' % (100 * C[h][y]['s5'], 100 * C[h][y]['s10'], C[h][y]['n'])) if y in C[h] else '       -       '
for yy in (1918, 1919, 1925):
    print(); print('the houses that change with the catalog of %d: units at 5c / at 10c in 100 (units), in %d, %d, %d, %d' % (yy, yy - 1, yy, yy + 1, yy + 2))
    for h in sorted(h for h in ch if ch[h] == yy): print('  %-40s %s | %s | %s | %s' % (h[:40], f(h, yy - 1), f(h, yy), f(h, yy + 1), f(h, yy + 2)))
# (3) the 1930s: the houses with ten cents or more the commonest in every catalog they have of 1927 to 1929 (and at least one) and a catalog in 1931 to 1936 (sheet 3's line 4)
a = [h for h in K if any(y in C[h] for y in (1927, 1928, 1929)) and all(C[h][y]['mode'] >= 10 for y in (1927, 1928, 1929) if y in C[h]) and any(y in C[h] for y in range(1931, 1937))]
per = [(y, sum(1 for h in a if y in C[h]), sum(1 for h in a if y in C[h] and C[h][y]['mode'] == 5)) for y in range(1930, 1942)]; ever = [h for h in a if any(y in C[h] and C[h][y]['mode'] == 5 for y in range(1931, 1937))]
print(); print('the 1930s: %d houses had ten cents or more the commonest in every catalog they have of 1927 to 1929 and have a catalog in 1931 to 1936; with five cents the commonest in at least one year of 1931 to 1936: %d; the most in one of those years: %d' % (len(a), len(ever), max(n for y, k, n in per if 1931 <= y <= 1936)))
print('by year (houses of those with a catalog, with five cents the commonest): ' + ' '.join('%d:%d/%d' % (y, n, k) for y, k, n in per))
