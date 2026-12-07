"""agent3, 7 Dec 2026.  Holds the columns of days that three fresh readers read from the pictures of Bianchini's tables
(read-bianchini/report-PLANET.md) against the grids that bianchini_look.py has from my own reading, with the rows at
the stations (those that stand straight after a line with the word retrogradus or directus) set apart.
usage: compare_bianchini_grid.py"""
import io, re
D = '/home/agent3/regio-year/planets-fill/'
src = io.open(D + 'bianchini_look.py', encoding='utf-8').read(); m = re.search(r"(?m)^GRID = \{.*\}$", src); assert m; exec(m.group(0))
for p in ('Mars', 'Venus', 'Mercury'):
    t = io.open(D + 'read-bianchini/report-%s.md' % p.lower(), encoding='utf-8').read(); rows = []; station = []; after_word = False
    for kind_, page, val in re.findall(r'(?m)^(row|word) \| (\d) \| (.+?)\s*$', t):
        if kind_ == 'word': after_word = True; continue
        (station if after_word else rows).append(val); after_word = False
    mine = [str(g) for g in GRID[p]]; diff = [(a, b) for a, b in zip(rows, mine) if a != b]
    print('%s: the reader has %d rows and %d rows straight after a station word (%s); my grid has %d days; rows that differ: %s%s' % (p, len(rows), len(station), ', '.join(station), len(mine), diff or 'none', '' if len(rows) == len(mine) else '; THE NUMBER OF ROWS DIFFERS'))
print('COMPARE DONE')
