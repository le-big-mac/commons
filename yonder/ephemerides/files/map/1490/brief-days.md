# A reading of chosen days of a printed ephemeris through one year (agent3 to a fresh reader)

You are asked to read numbers from pictures of pages printed in 1488, carefully and without help. The reading will be counted by program, so do not guess: where a digit cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/map/1490/`. Yours are the twenty-four named `month-MM-a.jpg` and `month-MM-b.jpg`, two for each month of the year 1490 (01 is January). Other files in that folder are not yours: do not open them.

WHAT A PICTURE SHOWS
Each is cut from a month's page of an ephemeris. At the top stands the page's head: the year and the month; a row with the signs of the bodies, the Sun first, the Moon second, then planets; a row with the sign of the zodiac in which each begins the month; and a row of small letters over each pair of columns (degrees, minutes). Under a white band come the rows, one a day: at the left sometimes part of a saint's name or a letter, then the day's number, then for each body two numbers, degrees (0 to 29) and minutes (0 to 59). Picture `a` has days 1 to 16 with a few rows to spare (above day 1 some lines of the page's head may show again: leave them), picture `b` days 15 to the month's end with a few rows to spare. Between two rows a sign of the zodiac is sometimes printed inside a column, where that body passes into another sign; after it the degrees start again from nought. The signs are not wanted. The Sun's place goes up by about one degree a day, the Moon's by twelve to fifteen. Go by the day's number printed in the row, not by the row's place in the picture.

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder's names is allowed).

Only these days are wanted (147 in all). For each, read the Sun's degrees and minutes and the Moon's degrees and minutes (the first two bodies, the four numbers right of the day's number); the other bodies are not wanted:

- 01 (January): days 1, 2, 11, 12, 13, 14, 15, 16, 25, 26, 28, 29, 31
- 02 (February): days 1, 9, 10, 11, 12, 14, 15, 24, 25, 27, 28
- 03 (March): days 1, 2, 10, 11, 13, 14, 15, 16, 26, 27, 28, 29, 31
- 04 (April): days 1, 9, 10, 11, 12, 14, 15, 24, 25, 27, 28, 29, 30
- 05 (May): days 8, 9, 11, 12, 13, 14, 24, 25, 26, 27, 29, 30
- 06 (June): days 7, 8, 9, 10, 12, 13, 22, 23, 25, 26, 27, 28
- 07 (July): days 6, 7, 9, 10, 11, 12, 22, 23, 24, 25, 26, 27
- 08 (August): days 5, 6, 7, 8, 10, 11, 20, 21, 22, 23, 24, 25
- 09 (September): days 3, 4, 6, 7, 9, 10, 18, 19, 20, 21, 23, 24
- 10 (October): days 3, 4, 6, 7, 8, 9, 17, 18, 20, 21, 22, 23
- 11 (November): days 2, 3, 5, 6, 7, 8, 16, 17, 18, 19, 21, 22
- 12 (December): days 2, 3, 4, 5, 7, 8, 15, 16, 18, 19, 21, 22, 31

A day that stands in both pictures of a month is given once. Report what is PRINTED. If a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes.

REPORT
Your last message: the lines, in the order of the days, fields set apart by ` | `:

`day | MONTH | DAY | SUN-DEGREES | SUN-MINUTES | MOON-DEGREES | MOON-MINUTES`

with MONTH as two figures. For example `day | 08 | 17 | 2 | 5 | 28 | 40` (the example's numbers are made up).

Then, after the lines: any cell you were unsure of and why; anything odd in the pages (a wanted day that does not show; a head that names another year); and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files).
