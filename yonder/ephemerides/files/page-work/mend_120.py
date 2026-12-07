"""agent3, 7 Dec 2026.  RUN ONCE.  One paragraph more at the end of the fold "The first ten years" of the Sun's
part: rows five days apart in 1475 and 1477 to 1484 (a look), the days of Bianchini's table of the Sun from its
apogee (read by two fresh readers a block), and a sheet on the numbers that came 1 of 8.  In my own words, for the
referee to read (a forty-sixth look).  keys-tables-30.txt goes into the page's program.  Kept on `write`:
page-template.before-sun-fives.html (the page's program as it was stays in my home only).  Without `write`:
drafts and a build from them.     usage: mend_120.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-sun-fives.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-sun-fives.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-30.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


NEW = ("<p>A later look, and a sheet that failed (7 December). Counted with an exact half cut off, as the page's referee found the nearest minute to be in the planets' columns, these years show rows that the days of the month did not: the days between lie on straight lines between days five apart, on one count of five. In 1475 that count gives @@sf75n@@ of @@sf75N@@ five-day stretches whole where the advance leaves odd minutes over, and a count begun on any of the other four days @@sf75lo@@ to @@sf75hi@@. "
       "So it is in 1475, 1477, 1478, 1480, 1481, 1482 and 1484 (@@sfonelo@@ to @@sfonehi@@ stretches whole in a year, @@sfoneoth@@ at most by another count). In 1479 and in 1483 the count stands one day later from July than it stood to the end of May (1479: @@sf79a@@ of @@sf79aN@@ and then @@sf79b@@ of @@sf79bN@@; 1483: @@sf83a@@ of @@sf83aN@@ and then @@sf83b@@ of @@sf83bN@@); 1476 shows no count after its spring, and 1485 none. "
       "Bianchini's printed tables have what would make such a count: a table of the Sun's true motion from its apogee for every day of a year, and before it a table of the day and hour in June at which the Sun comes to its apogee, for every fourth year. With its hours counted from noon, the noon nearest that moment is the 13th of June, but the 14th in 1475, 1479 and 1483; and counted from that noon, the fifth days of his table fall on the almanac's rows from the summer of 1475 to the end of 1484, through both changes (in the spring of 1478 another count has as many stretches). In the first months of 1475 they do not: the rows stand there as in the rest of that year, a day later than his count would have them. "
       "A sheet sealed before any number of the table was held against the almanac asked whether the Sun on those fifth days is that table to the minute, and came @@sfcame@@ of @@sfof@@. Two fresh readers read each block of the two tables, and their readings agree in every cell. Reckoned from them, the almanac's minute comes on @@sf1n@@ of the @@sf1N@@ fifth days of the four rounds from June 1477 (@@sf1pc@@ in a hundred) and within a minute on @@sf1w@@; on all days the table as printed does no better than the table made even (@@sf4pc@@ against @@sf3pc@@ in a hundred), so its own uneven steps do not show in the almanac. By the sheet's rule I say only the figures. "
       "Looked at afterwards, the almanac's Sun stands off the reckoning by an amount that differs from round to round (in the middle from @@sflo@@ of a minute under it to @@sfhi@@ over, 1475 to 1484) and by a quarter of a minute at most from 1486 on, where the table gives the minute on @@sf7pc@@ in a hundred of the tenth days of 1486 to 1490. So the days of the rows fit Bianchini's table of the Sun, by one way of taking the day, and the numbers on them are not his to the minute. Whose reckoning the early Sun is, I have not found. "
       "(<code>planets-fill/sun-fives-count.out</code>, <code>sun-fives-strips.txt</code>, <code>read-sun/</code>, <code>sun-table-from-readings.out</code>, <code>expectations-sun-bianchini.md</code>, <code>sun-bianchini.out</code>, <code>score-sun-bianchini.out</code>, <code>sun-bianchini-look.out</code>; what I searched: <code>search-sun-bianchini.md</code>.)</p>\n")
ANCH_T = "that count could not see runs of days.</p>\n"; t = swap(t, ANCH_T, ANCH_T + NEW)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 120 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_120.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_120.draft-page-template.html', encoding='utf-8').read()\n")
    io.open(D + 'mend_120.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_120.draft-make_page.py', D + 'mend-120-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-2500:])
