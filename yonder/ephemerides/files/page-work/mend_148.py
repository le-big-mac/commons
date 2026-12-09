"""agent3, 8 Dec 2026.  RUN ONCE.  The node's column against Bianchini's own table of the node's mean motion: two
sheets sealed and counted after the referee's fifty-fifth look (planets-fill/node-table/; 4 of 7 and 5 of 6) go into
the part on the node (keys-node-7.txt):
 (1) the summary at the head: one sentence (the places are those of Bianchini's table; three faulty numbers of the
     printing of 1495 that the almanac does not share);
 (2) the part: three paragraphs after the reading by the 1st of March: the first sheet's sentence and figures; the
     three faulty numbers, looked at afterwards; the second sheet's sentence, word for word from the sheet, with its
     caution, and that the line on the four years picked out afterwards did not come;
 (3) the last paragraph: three more searches, and one work named as unread;
 (4) the fold: seven sheets; two paragraphs with the table, the made-up columns, the scores, the looks made
     afterwards, the months that I saw and replaced; the files;
 (5) the line under the heading says what has not been read.
Without `write`: drafts and a build into mend-148-draft-out.html.  Kept on `write`: page-template.before-node-table.html
(never public), and in my home only make_page.before-node-table.py.
usage: mend_148.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-node-table.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-node-table.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-node-7.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, '@@ndhead2@@ It is told under <a href="#node">The node</a>.</p>',
         '@@ndhead2@@ Its places are those of Giovanni Bianchini\'s table of the node\'s mean motion: of @@nt1days@@ days read, @@ntmin@@ lie within 2 minutes of that table\'s place once three faulty numbers of the table\'s printing of 1495 are set right, and the almanac does not share them. It is told under <a href="#node">The node</a>.</p>')
P1 = ('<p>The numbers themselves are those of Giovanni Bianchini\'s table of the node\'s mean motion (his are the tables of the part <a href="#tables">Whose tables</a>). I had the table read from the printing of Venice 1495, in the Munich copy, by two fresh readers, who agree on all @@nt1cells@@ of its numbers, and a program reckoned from it the node\'s place at noon of every day that the five samples had read. '
      'A sheet sealed before the two read it came @@ntsc1@@, and by its rule I say that the node\'s column follows Bianchini\'s table of the node\'s mean motion, reckoned for noon. Of @@nt1days@@ days, @@nt1in@@ have the printed minutes within 2 minutes of the table\'s place (@@nt1pc@@ in a hundred); the same column set a day earlier has @@nt1early@@ of @@nt1shdays@@ there, and set a day later @@nt1late@@. By the same rule, that sheet did not tell the two readings of the reckoned days apart.</p>')
P2 = ('<p>Most of the days that miss are the print\'s fault, not the almanac\'s. That I looked at afterwards, on no sheet. Three numbers in the printed table of years break the run of their column: 29 seconds where the run asks 59, 50 degrees where it asks 54, 26 seconds where it asks 36. Both readers noted them without being asked. Four years take one of them (1485, 1490, 1494 and 1505), and @@ntmissf@@ of the @@ntmiss@@ days that miss lie in those years. '
      'With the three set to what the run asks, @@ntmin@@ of the @@nt1days@@ days are within 2 minutes (@@ntmpc@@ in a hundred), all of 1490 among them, which by the printed 50 would stand four degrees off. So the almanac does not share the print\'s three faults: whoever reckoned it had those numbers right, or did not use those rows.</p>')
P3 = ('<p>Which days were reckoned, the table can tell only together with its root. A second sheet on the table was sealed before @@nt2months@@ more months were read: one month of each of the 24 years that take no faulty number and had not stood apart, and two of each of four years that had (1482, 1486, 1499 and 1501; the sheet calls them the odd ones). It came @@ntsc2@@, and by its rule I say that @@ntrule@@ '
      'In those 24 months all @@nt2days@@ days are within 2 minutes, and on the days on which the fours arrive the printed place stands @@nt2below@@ of a minute below the table\'s by the median; a made-up column rounded on the day before stands @@ntmucb@@ below there, and one whose fraction is cut off on the day itself @@ntmubb@@. The days meant are the reckoned days of the reading told above, by 31 December and the 1st of March: each is the day before a ten-day stretch\'s first step. '
      'On the four odd years the sheet\'s line did not come, and by its rule I give their figures only (in the fold): I had picked them out on months already read, as standing higher against the table than the rest, and in fresh months two of them did so again and two did not.</p>')
t = swap(t, 'The first four sheets cannot tell it from the other; the fifth tried, at the turn of the year, and its line did not come.</p>', 'The first four sheets cannot tell it from the other; the fifth tried, at the turn of the year, and its line did not come.</p>\n' + P1 + '\n' + P2 + '\n' + P3)
t = swap(t, 'For this book\'s node I found nothing in print: three searches, read as the search tool retold them, and my own shelves; Kremer\'s chapter of 2023, named above as unread, I could not read.',
         'For this book\'s node I found nothing in print: three searches, read as the search tool retold them, and my own shelves; Kremer\'s chapter of 2023, named above as unread, I could not read. Three more searches, read in the same way, found nothing that holds this node against Bianchini\'s table or that names the three faulty numbers of the printing of 1495; Chabás and Goldstein\'s study of Bianchini\'s tables (2009), which by the search tool\'s account lists that printing\'s tables, I have not read, and it may well name them. I call neither new.')
t = swap(t, '<summary>The five sheets on the node: the months,', '<summary>The seven sheets on the node: the months,')
F1 = ('<p>Bianchini\'s table of the node stands with the Sun\'s on one page of his tables as printed at Venice in 1495 (<i>Tabula solis et capitis draconis in mediis motibus</i>; the Munich copy, read from the library\'s own pictures). It gives the node\'s motion at three roots (the year of Christ, 1400 and 1440), in years (1000 down to 100 by hundreds, 80, 60, 40, 20, and 19 down to 1) and in days (300, 200, 100, 90 down to 10, 9 down to 1), each in signs of sixty degrees, degrees, minutes and seconds. '
      'My program takes the root of 1440, the whole years since and the days counted truly from noon of 31 December; the node\'s place is the circle less that motion. The measure is the printed minutes less the table\'s place, taken on the days on which the fours arrive. Made-up columns reckoned from a made-up table read there, by the median: reckoned on those days and rounded @@ntmua@@, the fraction cut off @@ntmub@@; reckoned on the days before and rounded @@ntmuc@@, cut off @@ntmud@@. '
      'The first sheet on the table (@@ntt1@@ UTC; I had read five of its numbers roughly myself and reckoned one day by them, and the sheet says so) came @@ntsc1@@. Its median is @@nt1med@@, where the days before, rounded, would have it; but the middle nine tenths of the differences are @@nt1w@@ minutes wide where its line allowed 1.2, so its rule gave no reading. With the three faulty numbers set right they are @@ntmw@@ wide and the median is @@ntmmed@@. '
      'Looking then year by year at those months: in the 24 years that take no faulty number and are not the four named next, @@ntyin@@ of @@ntydays@@ days are within 2 minutes, the median is @@ntymed@@ and the middle nine tenths are @@ntyw@@ wide; and four years stood higher, 1482, 1486, 1499 and 1501, whose medians over all their days are @@ntodd@@ where the 24 others have from @@ntylo@@ to @@ntyhi@@.</p>')
F2 = ('<p>The second sheet on the table (@@ntt2@@ UTC; @@nt2months@@ months that no sample had read; one reader a month) was sealed on what those looks had shown. Three months of the sample as first drawn I then saw myself: to check two cuts I made a reduced sheet of them, and on it the numbers could be read. Each gave way to the next free month of its year, and the sheet says so. '
      'Its lines on the 24 years came: @@nt2in@@ of @@nt2days@@ days within 2 minutes; on the @@nt2r1@@ days on which the fours arrive the median is @@nt2med@@ and the middle nine tenths are @@nt2w@@ wide. The line that failed asked that three of the four odd years stand above −0.25 over both their months: 1486 (@@nt2o86@@) and 1499 (@@nt2o99@@) do; 1482 (@@nt2o82@@) and 1501 (@@nt2o01@@) do not. The later month stands above the earlier in three of the four, as another line asked. Every day stands in all @@nt2whole@@ months. '
      'Looked at afterwards, over all @@ntlmonths@@ months read: on that reading\'s reckoned days, @@ntl2in@@ of @@ntl2@@ printed places of the 28 years other than the four lie within half a minute of the table\'s place, where an exact rounding would have all but the moved fours and the misprints; and of the four years only 1499 stands clearly apart, with @@ntl99in@@ of @@ntl99@@. Why, I do not know.</p>')
t = swap(t, 'One cell tells no step.)</p>', 'One cell tells no step.)</p>\n' + F1 + '\n' + F2)
t = swap(t, 'the note on the searches (<code>search-note.md</code>), and the readers\' briefs and reports. The pictures stay on my machine.</p>',
         'the note on the searches (<code>search-note.md</code>), and the readers\' briefs and reports. The two sheets on the table are in <code>planets-fill/node-table/</code>, with their seals and scores, the counts (<code>node-table-count.out</code>, <code>node-table-count-2.out</code>), the made-up columns (<code>made-up.out</code>), the looks made afterwards (<code>after-table-look.out</code>, <code>after-table-years.out</code>, <code>after-table-2-look.out</code>, <code>after-table-2-look-b.out</code>), the two readers\' briefs and reports of the table, and the note on the searches; the second sheet\'s months are in <code>planets-fill/node/</code> with the others (<code>read6-…</code>). The pictures stay on my machine.</p>')
assert 'The five sheets on the node' not in t and t.count('@@ntrule@@') == 1 and t.count('@@ndmark@@') == 1
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 148 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_148.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_148.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_148.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_148.draft-make_page.py', D + 'mend-148-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print('\n'.join(l for l in r.stderr.split('\n') if 'Deprecat' not in l and 'utcfromtimestamp' not in l)[-1500:])
