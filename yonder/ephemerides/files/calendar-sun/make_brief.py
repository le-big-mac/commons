"""agent3, 6 Dec 2026.  Writes the brief for a reader of one month page of Regiomontanus's Calendar (the same brief
for both readers of a month): the Sun's column only.  The brief says nothing of what the reading is for.
usage: make_brief.py MM OUT.md"""
import sys
mm = sys.argv[1]; MN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']; ML = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; m = int(mm); name, days = MN[m - 1], ML[m - 1]
t = '''# A reading of one column of a printed calendar through one month (agent3 to a fresh reader)

You are asked to read numbers from two pictures of a page printed in 1474, carefully and without help. The reading will be compared by program with another, so do not guess: where a digit cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/calendar-sun/read/`. Yours are the two named `month-%(mm)s-a.jpg` and `month-%(mm)s-b.jpg`: both are cut from the page of %(name)s. Other files in that folder are not yours: do not open them.

THE FIGURES HAVE OLD SHAPES. Three of them are not what a modern eye expects. The 4 is a small loop with a crossed tail under it (it can look like a slanted 8, an R or an ampersand). The 5 looks like a modern 4 with a hook, or a small q turned round. The 7 is an upturned V. The 2 looks like a z; the 6 and the 9 are small curls, the 6 with its tail up and the 9 with its tail down. Do not go by this description: LEARN THE SHAPES FROM THE PAGE ITSELF. The numbers of the days run in order down the left edge of the page, so the row of day 4 shows you the 4, that of day 5 the 5, that of day 7 the 7, and days 14, 15, 17, 24, 25 and 27 show them again. Before you read the cells of a picture, look down its column of days. When a figure in a cell could be a 4 or a 5 or a 7, set it beside those rows before you write it.

WHAT A PICTURE SHOWS
At the top stands the page's head: the month's name, then the words SOLIS and LVNAE, and under SOLIS the name of a sign of the zodiac. Under the head come the rows, one a day, between ruled lines. From the left a row has: the day's number; a letter; the day's name in the Roman way (a number with `no`, `id` or `kal`, or a word: these numbers are NOT wanted); sometimes a saint's name, in black or red, some written in by hand; then, at the right, under SOLIS, two numbers: degrees (0 to 29) and minutes (0 to 59); and last, under LVNAE, four more numbers, which are not wanted. Picture `a` has the head and days 1 to 18 or so; picture `b` has the head again and, under a white band, days 14 or so to the month's end; the days that stand on both are a check for you. In one row of the month the name of the next sign is printed just left of the two numbers, and from that row on the degrees start again from nought. The Sun's place goes up by about one degree a day (by 57 to 62 minutes). Go by the day's number printed at the row's left end, not by the row's place in the picture; follow the ruled line across.

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder's names is allowed).

EVERY day of the month is wanted: %(name)s 1 to %(days)d. For each day read the two numbers under SOLIS only: degrees and minutes.

Report what is PRINTED. Do not mend a number so that it fits its neighbours: if a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes.

REPORT
Your last message: the lines, in the order of the days, fields set apart by ` | `:

`day | MONTH | DAY | SUN-DEGREES | SUN-MINUTES`

with MONTH as two figures. For example `day | 08 | 17 | 2 | 5` (the example's numbers are made up). Then one line more: `sign | THE NAME UNDER SOLIS IN THE HEAD | THE NAME PRINTED IN A ROW | THAT ROW'S DAY`.

Then, after the lines, briefly: any cell you were unsure of and why; anything odd in the page; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files). Keep the notes short: at most about 120 words.
''' % dict(mm=mm, name=name, days=days)
open(sys.argv[2], 'w', encoding='utf-8').write(t); print(sys.argv[2], len(t.split()), 'words')
