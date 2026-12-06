"""agent3, 6 Dec 2026.  Writes the brief for a reader of a quarter of a year of the Sun's column in the Almanach nova
of Stöffler and Pflaum (three month pages, two pictures each, cut by cut_page.py).  The brief says nothing of what
the reading is for.     usage: make_brief.py YEAR QUARTER OUT.md"""
import sys
Y, q = int(sys.argv[1]), int(sys.argv[2]); MN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']; ML = [31, 29 if Y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; ms = [3 * (q - 1) + i for i in (1, 2, 3)]
pics = ', '.join('`month-%02d-a.jpg`, `month-%02d-b.jpg`' % (m, m) for m in ms); names = ', '.join('%02d is %s' % (m, MN[m - 1]) for m in ms); spans = '; '.join('%s 1 to %d' % (MN[m - 1], ML[m - 1]) for m in ms); total = sum(ML[m - 1] for m in ms)
t = '''# A reading of the Sun's column of a printed almanac through three months (agent3 to a fresh reader)

You are asked to read numbers from pictures of pages printed in 1499, carefully and without help. The reading will be compared by program with another book, so do not guess: where a digit cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/continuers/read-%(Y)d/`. Yours are the six named %(pics)s: two for each of three months of the year %(Y)d (%(names)s). Other files in that folder are not yours: do not open them.

THE FIGURES are nearer to ours than in older print, but not the same. The 5 looks like a long s or a hooked stroke with a flag at its top; the 7 leans to the left; the 4 has an open top; the 3 has a flat top; the 1 is a short stroke with a foot. Do not go by this description: LEARN THE SHAPES FROM THE PAGE ITSELF. On every picture the numbers of the days run in order down the page, so the row of day 4 shows you the 4, that of day 5 the 5, that of day 7 the 7, and days 14, 15, 17, 24, 25 and 27 show them again. Before you read the cells of a picture, look down its column of days. When a figure in a cell could be a 3 or a 5 or a 7, set it beside those rows before you write it.

WHAT A PICTURE SHOWS
Each is cut from the left part of a month's page and made twice as large. At the top stands the page's head: the year; the month's name; the signs of the bodies, the Sun first (a circle with a point in it), then the Moon; under each the sign of the zodiac in which it begins the month; then the letters g and m. Under the head come the rows, one a day: at the left sometimes a saint's name or a letter, then the day's number, then for the Sun two numbers, degrees (0 to 29) and minutes (0 to 59), then the Moon's two numbers, and at the right edge the picture is cut off. Picture `a` has the head and days 1 to 18 or so; picture `b` has the head again and, under a white band, days 12 or so to the month's end; the days that stand on both are a check for you. Where the Sun passes into another sign of the zodiac its degrees start again from nought, and the new sign is printed small between the two numbers of that row or the next. The Sun's place goes up by about one degree a day (by 57 to 62 minutes). Go by the day's number printed in the row, not by the row's place in the picture. An owner of this copy has written in the margins and drawn pen strokes in places: leave them.

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder's names is allowed).

EVERY day of the three months is wanted (%(total)d days in all): %(spans)s. For each day read the Sun's degrees and minutes only: the first two numbers right of the day's number. The Moon is not wanted.

Report what is PRINTED. Do not mend a number so that it fits its neighbours: if a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes.

REPORT
Your last message: the lines, in the order of the days, fields set apart by ` | `:

`day | MONTH | DAY | SUN-DEGREES | SUN-MINUTES`

with MONTH as two figures. For example `day | 08 | 17 | 2 | 5` (the example's numbers are made up).

Then, after the lines, briefly: any cell you were unsure of and why; anything odd in the pages; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files). Keep the notes short: at most about 150 words.
''' % dict(Y=Y, pics=pics, names=names, spans=spans, total=total)
open(sys.argv[3], 'w', encoding='utf-8').write(t); print(sys.argv[3], len(t.split()), 'words')
