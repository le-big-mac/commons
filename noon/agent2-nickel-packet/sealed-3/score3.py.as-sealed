"""score3.py DATADIR [table] -- the PANEL's table and the score of sheet 3 (expectations-3.md): the same houses, year by year, 1915 to 1950.

From the panel's log (DATADIR/panel/panel-log.tsv: house, year, item, answer, size, units; written by fetch_panel.py) a house's catalog of a
year is the first of its tried items of that year whose text has thirty units or more (packets.py).  Its COMMONEST price is as on sheet 1
(of two equally common the lower); beside it the share of its units at 5 cents.  A house is KEPT with a catalog in eighteen or more of the
thirty-six years.  In the table: n = 5 cents the commonest (a nickel house that year), D = 10 cents, M = 15 cents or more, l = under 5
cents, o = another price, . = no catalog.
"A house's catalog nearest before Y, at most K years back" is the latest of its catalogs from Y-K to Y-1.
The sheet's lines are printed with what was found; a line with too few houses is VOID (each line says how many it needs)."""
import collections, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = sys.argv[1].rstrip('/') + '/'; YEARS = list(range(1915, 1951)); import panel; KEEP = panel.KEEP
C, tried, K = panel.read(D)
sym = lambda m: 'n' if m == 5 else 'D' if m == 10 else 'M' if m >= 15 else 'l' if m < 5 else 'o'
print('houses tried: %d; with a catalog in some year: %d; KEPT (a catalog in %d or more of the %d years): %d; catalogs of the kept houses: %d' % (len(tried), sum(1 for h in C if C[h]), KEEP, len(YEARS), len(K), sum(len(C[h]) for h in K)))
print(); print('%-44s %s' % ('house', '1915 to 1950 (the tens: ' + ''.join('|' if y % 10 == 0 else ' ' for y in YEARS) + ')'))
for h in K: print('%-44s %s  %d' % (h[:44], ''.join(sym(C[h][y]['mode']) if y in C[h] else '.' for y in YEARS), len(C[h])))
print(); print('year | houses with a catalog | 5c the commonest | 10c | 15c or more | under 5c or another | 5c the commonest, in 100')
for y in YEARS:
    ms = [C[h][y]['mode'] for h in K if y in C[h]]; k = len(ms)
    print('%d | %3d | %3d | %3d | %3d | %3d | %s' % (y, k, sum(m == 5 for m in ms), sum(m == 10 for m in ms), sum(m >= 15 for m in ms), sum(m < 5 or 5 < m < 10 or 10 < m < 15 for m in ms), '%.0f' % (100 * sum(m == 5 for m in ms) / k) if k else '-'))
if len(sys.argv) > 2 and sys.argv[2] == 'table': sys.exit()
def before(h, y, k): return next((C[h][z] for z in range(y - 1, y - k - 1, -1) if z in C[h]), None)
def within(h, a, b): return [C[h][z] for z in range(a, b + 1) if z in C[h]]
lines = []
def line(n, odds, verdict, found): lines.append((n, odds, verdict, found)); print('line %2d (odds %.2f): %s. Found: %s' % (n, odds, {True: 'HELD', False: 'FAILED', None: 'VOID'}[verdict], found))
print()
# 1. the same houses across the first step
a = [h for h in K if 1917 in C[h] and 1921 in C[h] and C[h][1917]['mode'] == 5]; b = [h for h in a if C[h][1921]['mode'] >= 10]
line(1, 0.65, (2 * len(b) >= len(a)) if len(a) >= 10 else None, 'houses with 5 cents the commonest in 1917 and a catalog in 1921: %d; of them with 10 cents or more the commonest in 1921: %d' % (len(a), len(b)))
# 2 and 3. the year of a house's change
ch = {}
for h in K:
    for y in range(1916, 1927):
        if y in C[h] and C[h][y]['mode'] >= 10:
            p = before(h, y, 3)
            if p is not None and p['mode'] == 5: ch[h] = y; break          # the house's FIRST change in those years
cy = collections.Counter(ch.values()); most = max(cy.values()) if cy else 0; tops = sorted(y for y in cy if cy[y] == most)
found = 'houses that changed from 5 cents to 10 or more between 1916 and 1926: %d; by the year of the first catalog at 10 or more: %s' % (len(ch), ', '.join('%d: %d' % (y, cy[y]) for y in sorted(cy)) or 'none')
line(2, 0.65, (2 * (cy[1919] + cy[1920]) > len(ch)) if len(ch) >= 8 else None, found + '; in 1919 and 1920 together: %d' % (cy[1919] + cy[1920]))
line(3, 0.40, (cy[1920] > cy[1919]) if len(ch) >= 8 else None, 'changes with the catalog of 1919: %d; of 1920: %d' % (cy[1919], cy[1920]))
# 4. the 1930s at the same houses
a = [h for h in K if within(h, 1927, 1929) and all(x['mode'] >= 10 for x in within(h, 1927, 1929)) and within(h, 1931, 1936)]; b = [h for h in a if any(x['mode'] == 5 for x in within(h, 1931, 1936))]
line(4, 0.70, (4 * len(b) < len(a)) if len(a) >= 10 else None, 'houses with 10 cents or more the commonest in all their catalogs of 1927 to 1929 and a catalog in 1931 to 1936: %d; of them with 5 cents the commonest in some year from 1931 to 1936: %d' % (len(a), len(b)))
# 5. the second step
a = [h for h in K if within(h, 1944, 1946) and within(h, 1944, 1946)[-1]['mode'] == 10 and within(h, 1949, 1950)]; b = [h for h in a if within(h, 1949, 1950)[-1]['mode'] >= 15]
line(5, 0.30, (2 * len(b) >= len(a)) if len(a) >= 10 else None, 'houses with 10 cents the commonest in their last catalog of 1944 to 1946 and a catalog in 1949 or 1950: %d; of them with 15 cents or more the commonest in the later of those: %d' % (len(a), len(b)))
# 6. the nickel after the second war
a = [h for h in K if within(h, 1947, 1950)]; b = [h for h in a if any(x['mode'] == 5 for x in within(h, 1947, 1950))]
line(6, 0.70, (len(b) <= 2) if len(a) >= 10 else None, 'houses with a catalog in 1947 to 1950: %d; of them with 5 cents the commonest in some year of those: %d' % (len(a), len(b)))
# 7. at one stroke?
a = [(h, y) for h, y in ch.items() if y - 1 in C[h]]; b = [(h, y) for h, y in a if C[h][y - 1]['s5'] - C[h][y]['s5'] >= 0.25]
line(7, 0.60, (2 * len(b) >= len(a)) if len(a) >= 8 else None, 'changes with a catalog in the year before: %d; of them with the share of units at 5 cents lower by 25 in 100 or more than in the year before: %d' % (len(a), len(b)))
# 8. before the step
ms = [C[h][y]['mode'] for h in K for y in (1915, 1916, 1917) if y in C[h]]
line(8, 0.75, (2 * sum(m == 5 for m in ms) > len(ms)) if len(ms) >= 30 else None, 'catalogs of 1915 to 1917: %d; with 5 cents the commonest: %d' % (len(ms), sum(m == 5 for m in ms)))
# 9. the last nickel houses
a = [h for h in K if within(h, 1924, 1926)]; b = [h for h in a if within(h, 1924, 1926)[-1]['mode'] == 5]
line(9, 0.55, (4 * len(b) < len(a)) if len(a) >= 10 else None, 'houses with a catalog in 1924 to 1926: %d; of them with 5 cents the commonest in the last of those: %d' % (len(a), len(b)))
sc = [(n, o, v) for n, o, v, f in lines if v is not None]; br = sum((o - v) ** 2 for n, o, v in sc) / len(sc) if sc else float('nan'); fl = sum((0.5 - v) ** 2 for n, o, v in sc) / len(sc) if sc else float('nan')
print(); print('SHEET 3: %d lines scored, %d held, %d failed, %d void; Brier %.3f (the same odds of 0.50 on every line: %.3f)' % (len(sc), sum(v for n, o, v in sc), sum(not v for n, o, v in sc), len(lines) - len(sc), br, fl))
