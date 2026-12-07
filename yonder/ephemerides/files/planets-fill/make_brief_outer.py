"""agent3, 6 Dec 2026.  Writes twelve briefs, one a month, for a reading of the columns of SATURN AND JUPITER
in one year of Regiomontanus's own printing (the pictures are cut by cut_outer.py).  Made by program from
make_brief_planets.py on 7 Dec 2026; the words are that brief's where they fit.     usage: make_brief_outer.py YEAR OUTDIR"""
import sys, io, os
Y = int(sys.argv[1]); out = sys.argv[2]; assert os.path.isdir(out) and 1475 <= Y <= 1506
MON = 'January February March April May June July August September October November December'.split(); ML = [31, 29 if Y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
for m in range(1, 13):
    t = '''# A reading of two columns of a printed ephemeris through one month (agent3 to a fresh reader)

You are asked to read numbers from pictures of a page printed in 1474, carefully and without help. The reading will be counted by program, so do not guess: where a digit cannot be made out, write `?` in its place.

THE PICTURES are in `%(dir)s`. Yours are the two named `month-%(mm)s-a.jpg` and `month-%(mm)s-b.jpg`: %(mon)s of the year %(y)d. Other files in that folder are not yours: do not open them.

THE FIGURES HAVE OLD SHAPES. Three of them are not what a modern eye expects. The 4 is a small loop with a crossed tail under it (it can look like a slanted 8, an R or an ampersand). The 5 looks like a modern 4 with a hook, or a small q turned round. The 7 is an upturned V. The 2 looks like a z; the 6 and the 9 are small curls, the 6 with its tail up and the 9 with its tail down. Do not go by this description: LEARN THE SHAPES FROM THE PAGE ITSELF. On each picture the numbers of the days run in order down the left edge, so the row of day 4 shows you the 4, that of day 5 the 5, that of day 7 the 7, and days 14, 15, 17, 24, 25 and 27 show them again. Before you read the cells of a picture, look down its column of days. When a figure in a cell could be a 4 or a 5 or a 7, set it beside those rows before you write it.

WHAT A PICTURE SHOWS
Each is cut from the month's page of the daily table. At the top stands the page's head: a line of small letters; a row with the signs of the bodies; and a row with the sign of the zodiac in which each body begins the month. Under the head come the rows, one a day: at the left the day's number, then for each body two numbers, degrees (0 to 29) and minutes (0 to 59). The first two bodies (the Sun, the Moon) are printed PALE in the pictures: they are not wanted and are there only so that you can follow a row across; the last figure of the Moon's number may stand at full strength just left of a ruled line, and is not wanted either. The two columns at full strength at the right, each between ruled lines, are wanted: SATURN (a sign like an h with a crossed stem), then JUPITER (a sign like a 4 with a curl, or a 2 crossed by a stroke), in that order from left to right. At the very right edge the cut-off beginning of a further column may show: leave it. Picture `a` has the head and days 1 to 20 or so; picture `b` has the head again and, under a white band, days 11 or so to the month's end; the days that stand on both are a check for you.

A planet's degrees are counted within a sign of the zodiac. When it passes into the next sign its degrees start again from nought (after 29 comes 0); the printed table marks nothing there. A planet can also stand still and go BACKWARDS for some weeks: then its numbers fall from day to day, and after 0 comes 29. Both move slowly: Saturn by up to about 8 minutes a day, Jupiter by up to about 14; each can be much slower, stand still for days with the same number, or go back for months. In this copy an owner has drawn signs by hand between some rows, which show faintly in the pictures: leave them.

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder's names is allowed).

EVERY day of the month is wanted: %(mon)s 1 to %(n)d. For each day read four numbers: the degrees and minutes of Saturn and of Jupiter. Go by the day's number printed in the row, not by the row's place in the picture. Report what is PRINTED. Do not mend a number so that it fits its neighbours: if a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes.

REPORT
Your last message: the lines, in the order of the days, fields set apart by ` | `:

`day | MONTH | DAY | SATURN-DEGREES | SATURN-MINUTES | JUPITER-DEGREES | JUPITER-MINUTES`

with MONTH as two figures. For example `day | 08 | 17 | 2 | 5 | 21 | 40` (the example's numbers are made up).

Then, after the lines, briefly: any cell you were unsure of and why; any day on which a planet turns back or forward, or passes into another sign; anything odd in the page; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files). Keep the notes short: at most about 150 words.
''' % dict(dir=out.rstrip('/') + '/', mm='%02d' % m, mon=MON[m - 1], y=Y, n=ML[m - 1])
    io.open(os.path.join(out, 'brief-%02d.md' % m), 'w', encoding='utf-8').write(t)
print('%d: 12 briefs written in %s' % (Y, out))
