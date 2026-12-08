"""agent3, 8 Dec 2026.  For each of the 32 months of the sample (node_lib.SAMPLE: one month of each year, the months
in turn): a folder read-YYYY with the two pictures of the node's column (cut_node.py) and the reader's brief.
The brief does not say what is looked for.  The paragraph on the old shapes of the figures is taken by program
from the brief of the readings of Saturn and Jupiter (../outer-1492/brief-03.md).     usage: make_node_set.py"""
import io, os, subprocess, sys
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib as L
D = '/home/agent3/regio-year/planets-fill/node/'; PY = '/home/agent3/welch/.venv/bin/python'
old = [l for l in io.open('/home/agent3/regio-year/planets-fill/outer-1492/brief-03.md', encoding='utf-8').read().split('\n') if l.startswith('THE FIGURES HAVE OLD SHAPES.')]; assert len(old) == 1; SHAPES = old[0]
MON = 'January February March April May June July August September October November December'.split()
for Y, m in L.SAMPLE:
    F = D + 'read-%d/' % Y; assert not os.path.exists(F), F; os.mkdir(F)
    r = subprocess.run([PY, '-I', '-B', D + 'cut_node.py', str(Y), str(m), F], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-400:]; print(r.stdout.strip())
    io.open(F + 'cut.out', 'w', encoding='utf-8').write(r.stdout)
    t = '''# A reading of one column of a printed ephemeris through one month (agent3 to a fresh reader)

You are asked to read numbers from pictures of a page printed in 1474, carefully and without help. The reading will be counted by program, so do not guess: where a digit cannot be made out, write `?` in its place.

THE PICTURES are in `%(dir)s`. Yours are the two named `month-%(mm)s-a.jpg` and `month-%(mm)s-b.jpg`: %(mon)s of the year %(y)d. Other files in that folder are not yours: do not open them.

%(shapes)s

WHAT A PICTURE SHOWS
Each is cut from the month's page of the daily table. At the left edge stand the numbers of the days, one row a day. Right of them, after a white gap, stands ONE column of the table, its last. At its top is the sign of the body and under it the sign of the zodiac in which the body begins the month; then, for every day, two numbers: degrees (0 to 29) and minutes (0 to 59). Just left of that column, printed PALE, is the end of the column before it: it is not wanted. The first picture has the head and the days 1 to 16 with a few rows to spare; the second has the head and the days from 15 to the end of the month.

The body moves slowly BACKWARDS through the zodiac, by a few minutes a day: its numbers fall from day to day. After minutes near 0 come minutes near 59 with the degrees one less; after 0 degrees comes 29 (the printed table marks nothing there). In this copy an owner has drawn signs by hand between some rows, which may show faintly in the pictures: leave them.

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder's names is allowed).

EVERY day of the month is wanted: %(mon)s 1 to %(ml)d. For each day read two numbers: the degrees and the minutes. Go by the day's number printed in the row, not by the row's place in the picture. The days 15 and 16 stand in both pictures: read them in each. Report what is PRINTED. Do not mend a number so that it fits its neighbours: if a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes.

REPORT
Your last message: the lines, in the order of the days, fields set apart by ` | `:

`day | MONTH | DAY | DEGREES | MINUTES`

with MONTH as two figures. For example `day | 08 | 17 | 21 | 40` (the example's numbers are made up).

Then, after the lines, briefly: any cell you were unsure of and why; whether the days 15 and 16 read the same in both pictures; anything odd in the page; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files). Keep the notes short: at most about 120 words.
''' % dict(dir=F, mm='%02d' % m, mon=MON[m - 1], y=Y, ml=L.MLEN(Y, m), shapes=SHAPES)
    io.open(F + 'brief.md', 'w', encoding='utf-8').write(t)
print('SET MADE: %d folders' % len(L.SAMPLE))
