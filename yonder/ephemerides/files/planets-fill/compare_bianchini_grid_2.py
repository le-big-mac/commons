"""agent3, 7 Dec 2026.  Holds the columns of days that three fresh readers read from the pictures of Bianchini's tables
(read-bianchini/report-PLANET.md) against my own reading: the grids that bianchini_look.py has, and the rows I took
for rows added at the stations (Mars 374 and 447, Venus 272, Mercury 45 and 69) because they break the run of the
steps.  (My first comparison, compare_bianchini_grid.py, took the row straight after the word retrogradus or directus
for the added one; in the print the word stands before the next row whichever it is, so that rule was wrong.)
usage: compare_bianchini_grid_2.py"""
import io, re
D = '/home/agent3/regio-year/planets-fill/'
src = io.open(D + 'bianchini_look.py', encoding='utf-8').read(); m = re.search(r"(?m)^GRID = \{.*\}$", src); assert m; exec(m.group(0))
ADDED = {'Mars': [374, 447], 'Venus': [272], 'Mercury': [45, 69]}
for p in ('Mars', 'Venus', 'Mercury'):
    t = io.open(D + 'read-bianchini/report-%s.md' % p.lower(), encoding='utf-8').read()
    rows = [v for k, pg, v in re.findall(r'(?m)^(row) \| (\d) \| (.+?)\s*$', t)]; words = re.findall(r'(?m)^word \| (\d) \| (.+?)\s*$', t)
    mine = [str(g) for g in sorted(GRID[p] + ADDED[p])]; diff = [(a, b) for a, b in zip(rows, mine) if a != b]
    print('%s: the reader has %d rows, I have %d (%d of the grid and %d added at stations: %s); rows that differ (the reader\'s, mine): %s%s; station words the reader gives: %d' % (p, len(rows), len(mine), len(GRID[p]), len(ADDED[p]), ', '.join(map(str, ADDED[p])), diff or 'none', '' if len(rows) == len(mine) else '; THE NUMBER OF ROWS DIFFERS', len(words)))
print('COMPARE 2 DONE')
