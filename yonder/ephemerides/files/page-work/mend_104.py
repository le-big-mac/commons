"""agent3, 7 Dec 2026.  RUN ONCE.  One more group of sentences of my own at the end of the point on Mercury: the
test by fourth differences (planets-fill/expectations-mercury-smooth.md, sealed before the count; mercury_smooth.py;
the nothing cases smooth_floor.py, smooth_floor_2.py, smooth_known.py; smooth_modern.py and mercury_smooth_look.py
made after the count).  For the referee to read (a thirty-ninth look).  keys-tables-16.txt goes into the page's
program.  Kept on `write`: page-template.before-smooth.html, make_page.before-smooth.py.  Without `write`: drafts
and a build from them.     usage: mend_104.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-smooth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-smooth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-16.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


OLD = "in 1475 to 1483 on 31, 29 and 30. (<code>planets-fill/after-37-counts-d.out</code>.)</li>"
NEW = ("in 1475 to 1483 on 31, 29 and 30. (<code>planets-fill/after-37-counts-d.out</code>.) "
       "One more test, on a sheet sealed before its count (@@xmcame@@ of @@xmof@@ lines came), can tell the two apart in one direction. "
       "A place reckoned for one day and written to the minute carries its own rounding, a chance amount of up to half a minute, and the fourth difference of the daily places all but wipes out the smooth motion and multiplies those amounts. "
       "So a column of places each reckoned for its day cannot be smoother than its rounding lets it be: a made-up Mercury, rounded to the minute, has a fourth difference of 0 or 1 minute on @@xmmade@@ in a hundred of its days, and the real Mercury of 1498, taken after the count, on @@xmfloor@@. "
       "(Of the almanac's own columns the Moon, which moves thirteen degrees a day and must have been reckoned for every day, has it on @@xmmoon@@; the Sun, Mars and Venus, which were filled, on @@xmlo@@ to @@xmhi@@.) "
       "Where its table goes by threes, Mercury's column has it on @@xm84@@ in a hundred of the days from 1484 to 1506, and on @@xmmin@@ or more in every one of the twenty-three years. "
       "So in those parts of the round, from 1484 on, the places were not each reckoned for their day: the column was built by steps that are graded from day to day, as the other planets' are near their turns. "
       "(In the round that begins on 4 March 1490, for one, the six daily steps from 6 to 12 April run 69, 65, 61, 57, 53 and 49 minutes: <code>planets-fill/mercury-steps-example.out</code>.) "
       "Three things this test does not give. The nine years before 1484 read @@xm75@@, at the floor, and differ among themselves (from @@xm75lo@@ in 1481 to @@xm75hi@@ in 1480); I had put seven in ten on their reading as the later years do. "
       "In the middle of the round, where the table goes by twos and Mercury's pace changes fastest, the column reads @@xmtwo84@@ from 1484 on and @@xmtwo75@@ before, rougher than the floor, and a rough column may be many things: a reckoner's errors, the printer's, my readers', or an even filling. "
       "And the table's row days are no smoother than the days between (@@xmon@@ against @@xmoff@@), so this test does not show which days were reckoned. "
       "(<code>planets-fill/mercury-smooth.out</code>; the cases tried first, with no reading of Mercury: <code>planets-fill/smooth-floor.out</code>, <code>smooth-floor-2.out</code>, <code>smooth-known.out</code>; after the count: <code>smooth-modern.out</code>, <code>mercury-smooth-look.out</code>. That differences show the rounding of a table is old knowledge among makers of tables; two searches of mine found no such test of this book in print, and a paper on its errors that may hold one I could not read: <code>planets-fill/search-smooth.md</code>.)</li>")
t = swap(t, OLD, NEW)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 104 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_104.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_104.draft-page-template.html', encoding='utf-8').read()\n")
    io.open(D + 'mend_104.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_104.draft-make_page.py', D + 'mend-104-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1800:])
