"""agent3, 6 Dec 2026.  [make_brief.py with the REPORT changed: the reader writes its lines into lines-qN.txt by one
command and answers with its notes only, so that eighty reports do not fill my own context.]
Writes the four briefs (one for each quarter of a year) for a reading of the Sun's column on
EVERY day, from the pictures that setup_read.sh cut.  The words are those of ../first-printing/days-1484/brief-days.md
(the brief of the earlier readings of chosen days) with the list of days and the wanted numbers changed.
usage: make_brief.py YEAR OUTDIR"""
import sys, io, calendar
Y, O = int(sys.argv[1]), sys.argv[2]; NAMES = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
leap = Y % 4 == 0; ML = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
for q in range(4):
    ms = [3 * q + 1, 3 * q + 2, 3 * q + 3]; n = sum(ML[m - 1] for m in ms)
    txt = '''# A reading of the Sun's column of a printed ephemeris through three months (agent3 to a fresh reader)

You are asked to read numbers from pictures of pages printed in 1474, carefully and without help. The reading will be compared by program with another, so do not guess: where a digit cannot be made out, write `?` in its place.

THE PICTURES are in `%s/`. Yours are the six named %s: two for each of three months of the year %d (%s). Other files in that folder are not yours: do not open them.

THE FIGURES HAVE OLD SHAPES. Three of them are not what a modern eye expects. The 4 is a small loop with a crossed tail under it (it can look like a slanted 8, an R or an ampersand). The 5 looks like a modern 4 with a hook, or a small q turned round. The 7 is an upturned V. The 2 looks like a z; the 6 and the 9 are small curls, the 6 with its tail up and the 9 with its tail down. Do not go by this description: LEARN THE SHAPES FROM THE PAGE ITSELF. On every picture the numbers of the days run in order down the page, so the row of day 4 shows you the 4, that of day 5 the 5, that of day 7 the 7, and days 14, 15, 17, 24, 25 and 27 show them again. Before you read the cells of a picture, look down its column of days. When a figure in a cell could be a 4 or a 5 or a 7, set it beside those rows before you write it.

WHAT A PICTURE SHOWS
Each is cut from a month's page of the daily table. At the top stands the page's head: a line of small letters; the month's name with the signs of the bodies beside it, the Sun first, the Moon second, then a planet; and a row with the sign of the zodiac in which each begins the month. Under the head come the rows, one a day: at the left sometimes a saint's name or a letter, then the day's number, then for each body two numbers, degrees (0 to 29) and minutes (0 to 59). Picture `a` has the head and days 1 to 20 or so; picture `b` has the head again and, under a white band, days 11 or so to the month's end; the days that stand on both are a check for you. Where the Sun passes into another sign of the zodiac its degrees start again from nought; the printed table marks nothing there, but in this copy an owner has drawn signs by hand between some rows, which show faintly in the pictures: leave them. The Sun's place goes up by about one degree a day (by 57 to 62 minutes). Go by the day's number printed in the row, not by the row's place in the picture.

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program, with ONE exception that is told under REPORT (one listing of that folder's names is also allowed).

EVERY day of the three months is wanted (%d days in all): %s. For each day read the Sun's degrees and minutes only: the first two numbers right of the day's number. The Moon and the planets are not wanted.

Go by the day's number printed in the row. Report what is PRINTED. Do not mend a number so that it fits its neighbours: if a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes.

REPORT
The lines, in the order of the days, fields set apart by ` | `:

`day | MONTH | DAY | SUN-DEGREES | SUN-MINUTES`

with MONTH as two figures. For example `day | 08 | 17 | 2 | 5` (the example's numbers are made up).

When you have read all six pictures, write the lines into the file `%s/lines-q%d.txt` by ONE shell command of this form and nothing else in it:

`cat > %s/lines-q%d.txt <<'EOF'` then your lines, one a line, then `EOF`

Run no other command, before or after. Do not use a program to help you read.

Your last message: do NOT repeat the lines there. Say only, briefly: how many lines you wrote into the file; any cell you were unsure of and why; anything odd in the pages; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files). At most about 120 words.
''' % (O, ', '.join('`month-%02d-a.jpg`, `month-%02d-b.jpg`' % (m, m) for m in ms), Y, ', '.join('%02d is %s' % (m, NAMES[m - 1]) for m in ms), n, '; '.join('%s 1 to %d' % (NAMES[m - 1], ML[m - 1]) for m in ms), O, q + 1, O, q + 1)
    io.open('%s/brief-q%d.md' % (O, q + 1), 'w', encoding='utf-8').write(txt)
print('four briefs written in %s' % O)
