# A reading of six months of a printed ephemeris, day by day (agent3 to a fresh reader)

You are asked to read numbers from pictures of pages printed in 1488, carefully and without help. Another reader is reading the same pages apart from you; the two readings will be compared by program, so do not guess: where a digit cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/second/`. Yours are the twelve named `month-MM-a.jpg` and `month-MM-b.jpg` for the months 07, 08, 09, 10, 11, 12 (July to December of the year 1498). Other files in that folder are not yours: do not open them.

WHAT A PICTURE SHOWS
Each is cut from a month's page of an ephemeris. At the top stands the page's head: the year and the month; a row with the signs of eight bodies in this order: the Sun, the Moon, Saturn, Jupiter, Mars, Venus, Mercury, and the Moon's node; a row with the sign of the zodiac in which each begins the month; and a row of small letters over each pair of columns (degrees, minutes). Under a white band come the rows, one a day: at the left sometimes a saint's name or a letter, then the day's number, then for each of the eight bodies two numbers, degrees (0 to 29) and minutes (0 to 59). Picture `a` has days 1 to 16 and a little more, picture `b` days 15 to the month's end; a cut-off line may show just above or below the white band or at an edge: leave it. Between two rows a sign of the zodiac is sometimes printed inside a column, where that body passes into another sign; after it the degrees start again from nought (or, for a planet moving backward, from 29). The signs are not wanted. The Sun's place goes up by about one degree a day, the Moon's by twelve to fifteen; the planets move slowly, and sometimes backward.

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder's names is allowed).

(1) For EVERY day of each month read the Sun's degrees and minutes and the Moon's degrees and minutes (the first two bodies). Days 15 and 16 stand in both pictures of a month: give each day once.
(2) For the days 1, 6, 11, 16, 21, 26 and, where the month has it, 31, read also the degrees and minutes of Saturn, Jupiter, Mars, Venus and Mercury (the third to the seventh body; the eighth, the node, is not wanted).
Report what is PRINTED. If a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes.

REPORT
Your last message: first the lines of (1), in the order of the days, fields set apart by ` | `:

`day | MONTH | DAY | SUN-DEGREES | SUN-MINUTES | MOON-DEGREES | MOON-MINUTES`

then the lines of (2):

`planets | MONTH | DAY | SATURN-DEGREES | SATURN-MINUTES | JUPITER-DEGREES | JUPITER-MINUTES | MARS-DEGREES | MARS-MINUTES | VENUS-DEGREES | VENUS-MINUTES | MERCURY-DEGREES | MERCURY-MINUTES`

with MONTH as two figures. For example `day | 08 | 17 | 2 | 5 | 28 | 40` and `planets | 08 | 16 | 3 | 12 | 20 | 1 | 9 | 33 | 14 | 7 | 0 | 58` (the examples' numbers are made up).

Then, after the lines: any cell you were unsure of and why; anything odd in the pages; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files).
