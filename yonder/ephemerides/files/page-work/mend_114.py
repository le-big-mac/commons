"""agent3, 7 Dec 2026.  RUN ONCE.  A new point in the list of "The book's own examples and tables of radices,
carried on", after the point on Mercury: two ways of rounding the days between, and the same years in every column
(planets-fill/rounding_look.py, a look on no sheet; expectations-rounding.md, sealed before its count, 3 of 4;
rounding_look_2.py, rounding_look_3.py and rounding_look_sun.py, looks after it).  In my own words, for the referee
to read (a forty-fourth look).  keys-tables-25.txt goes into the page's program.  Kept on `write`:
page-template.before-rounding.html, make_page.before-rounding.py.  Without `write`: drafts and a build from them.
usage: mend_114.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-rounding.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-rounding.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-25.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


NEW = ("<li>Two ways of rounding, and the same years in every column. Where the days between two of the tables' days are evenly filled and the advance leaves odd minutes over, they had to be put somewhere. "
       "A look of mine, on no sheet: in 1475 and in 1477 to 1484 the places of Saturn, Jupiter, Mars and Venus lie on the straight line rounded to the nearest minute in @@rq4e@@ in a hundred of such ten-day stretches; in 1476 and from 1485 on, in @@rq4l@@. "
       "There the odd minutes lie at one end of the stretch, and at the end that the pace asks for: late where the planet is quickening, early where it is slowing, in @@rqwith@@ of @@rqall@@ stretches. In those years the daily steps do not turn against the pace. "
       "A sheet sealed on rows that I had not looked at with this measure came @@rqcame@@ of @@rqof@@. Venus's five-day rows show the two ways in the same years (@@rqv5e@@ in a hundred rounded to the nearest in the first group of years, @@rqv5l@@ in the second). "
       "Mercury's evenly filled three-day rows are cut at an end in both groups (@@rqm3e@@ and @@rqm3l@@ in a hundred rounded to the nearest), so by this measure its change of 1485 does not show, and it is of the middle step only; looked at afterwards, they lie with the pace in both groups (@@rqmwe@@ rows against @@rqmae@@, and @@rqmwl@@ against @@rqmal@@), all but those of 1481. "
       "The Sun, looked at afterwards on no sheet, has the first way in 1475 and in 1477 to 1484 (@@rqslo@@ to @@rqshi@@ in a hundred of its ten-day stretches rounded to the nearest) and the second in 1486, 1487, 1489 to 1494 and 1496 to 1506 (with the pace in @@rqsw@@ stretches against @@rqsa@@); 1476, 1485 and 1488 fit neither, and 1495 reads as the first way. "
       "So the days between were filled in two ways, and the years of each are the same in Saturn, Jupiter, Mars and Venus; the Sun changes a year later. They are also the years of Mercury's change of the middle step (the point above). And 1476, which this page has called odd for one planet after another, is a year filled in the second way. Why that one year, I do not know. "
       "(<code>planets-fill/rounding-look.out</code>, <code>rounding-look-2.out</code>, <code>rounding-fives.out</code>, <code>score-rounding.out</code>, <code>rounding-look-3.out</code>, <code>rounding-look-sun.out</code>.)</li>")
i = t.index('<li>Mercury. Where its table goes by every third day'); j = t.index('</li>', i) + len('</li>'); assert t[j:j + 6] == '\n</ul>', repr(t[j:j + 12])
t = t[:j] + '\n' + NEW + t[j:]
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 114 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_114.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_114.draft-page-template.html', encoding='utf-8').read()\n")
    io.open(D + 'mend_114.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_114.draft-make_page.py', D + 'mend-114-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-2000:])
