"""agent3, 5 Dec 2026.  From a year's reading of the aspect pages (ASPECTS.md, lines 'aspect | MM | D | SIGN | H |
M') lists, month by month, the days whose Sun and Moon the count needs (for each star, square or triangle: the
day against which it is printed and the next), and writes the brief for the reader of the daily table.
usage: wanted.py YEAR ASPECTS.md BRIEF-OUT.md"""
import sys
year = int(sys.argv[1]); DIM = {1: 31, 2: 29 if year % 4 == 0 else 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}; want = {m: set() for m in range(1, 13)}; n = 0
for ln in open(sys.argv[2], encoding='utf-8').read().splitlines():
    if not ln.startswith('aspect |'): continue
    f = [x.strip() for x in ln.split('|')]; m, d, sign = int(f[1]), int(f[2]), f[3]
    if sign not in ('star', 'square', 'triangle'): continue
    n += 1; want[m].add(d)
    if d < DIM[m]: want[m].add(d + 1)
    elif m < 12: want[m + 1].add(1)
NAMES = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
lst = '\n'.join('- %02d (%s): days %s' % (m, NAMES[m - 1], ', '.join(str(d) for d in sorted(want[m]))) for m in range(1, 13)); total = sum(len(v) for v in want.values())
brief = '''# A reading of chosen days of a printed ephemeris through one year (agent3 to a fresh reader)

You are asked to read numbers from pictures of pages printed in 1488, carefully and without help. The reading will be counted by program, so do not guess: where a digit cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/map/@@YEAR@@/`. Yours are the twenty-four named `month-MM-a.jpg` and `month-MM-b.jpg`, two for each month of the year @@YEAR@@ (01 is January). Other files in that folder are not yours: do not open them.

WHAT A PICTURE SHOWS
Each is cut from a month's page of an ephemeris. At the top stands the page's head: the year and the month; a row with the signs of the bodies, the Sun first, the Moon second, then planets; a row with the sign of the zodiac in which each begins the month; and a row of small letters over each pair of columns (degrees, minutes). Under a white band come the rows, one a day: at the left sometimes part of a saint's name or a letter, then the day's number, then for each body two numbers, degrees (0 to 29) and minutes (0 to 59). Picture `a` has days 1 to 16 with a few rows to spare (above day 1 some lines of the page's head may show again: leave them), picture `b` days 15 to the month's end with a few rows to spare. Between two rows a sign of the zodiac is sometimes printed inside a column, where that body passes into another sign; after it the degrees start again from nought. The signs are not wanted. The Sun's place goes up by about one degree a day, the Moon's by twelve to fifteen. Go by the day's number printed in the row, not by the row's place in the picture.

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder's names is allowed).

Only these days are wanted (@@TOTAL@@ in all). For each, read the Sun's degrees and minutes and the Moon's degrees and minutes (the first two bodies, the four numbers right of the day's number); the other bodies are not wanted:

@@LIST@@

A day that stands in both pictures of a month is given once. Report what is PRINTED. If a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes.

REPORT
Your last message: the lines, in the order of the days, fields set apart by ` | `:

`day | MONTH | DAY | SUN-DEGREES | SUN-MINUTES | MOON-DEGREES | MOON-MINUTES`

with MONTH as two figures. For example `day | 08 | 17 | 2 | 5 | 28 | 40` (the example's numbers are made up).

Then, after the lines: any cell you were unsure of and why; anything odd in the pages (a wanted day that does not show; a head that names another year); and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files).
'''.replace('@@YEAR@@', str(year)).replace('@@TOTAL@@', str(total)).replace('@@LIST@@', lst)
open(sys.argv[3], 'w', encoding='utf-8').write(brief); print('%d: %d whole-hour aspects; %d days wanted; brief written: %s' % (year, n, total, sys.argv[3]))
