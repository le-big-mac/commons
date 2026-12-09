"""agent3, 8 Dec 2026.  RUN ONCE.  A third sheet on Bianchini's table of the node (the turn of the year held against
the table year by year; sealed and counted after the referee's fifty-sixth look; 1 of 4) goes into the part on the
node (keys-node-9.txt), as a sheet that told nothing of the two readings and one thing of the table:
 (1) the part: two sentences after the referee's "I cannot tell which it was.";
 (2) the fold: eight sheets; a paragraph with the idea, the made-up columns, the figures and a look made afterwards;
     its files;
 (3) the line under the heading says what has not been read.
Without `write`: drafts and a build into mend-150-draft-out.html.  Kept on `write`: page-template.before-third-table-sheet.html
(never public), and in my home only make_page.before-third-table-sheet.py.
usage: mend_150.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-third-table-sheet.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-third-table-sheet.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-node-9.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, '@@ntq4b@@ ', '@@ntq4b@@ A third sheet on the table asked the turns of the year again, each year by what the table gives for it. It came @@ntsc3@@ and told nothing of the two readings; by its rule I give its figures only (in the fold), and this: the places on the reckoned days are not simply this table\'s, each passed to the next minute at one and the same fraction. Of @@nt3n@@ ten-day stretches between reckoned days, @@nt3agree@@ fall by what the table then gives. ')
t = swap(t, '<summary>The seven sheets on the node: the months,', '<summary>The eight sheets on the node: the months,')
F3 = ('<p>The third sheet on the table (@@ntt3@@ UTC; no new readings: the cells of the six samples) held the column against the table by what it falls by between reckoned days. Within a year a ten-day stretch falls by 32 minutes or by 31, and which stretches have 31 follows from the table and from one number, the fraction at which a place passes to the next minute: 0.5 if each place is rounded at the printed root; 0.82 if the fraction is cut off on the day of the step, less a sixtieth for every second of a larger root. Both readings give the same column within a year, so one fraction serves both. '
      'With it fixed, each reading says in which years its short stretch at the turn of the year (26 to 31 December by the second reading, 27 December to 1 January by the first; a day more before a leap year) falls by one less or one more than the usual 16 minutes (19 before a leap year): about one year of nine. A column made by the other reading has the usual fall there every year. On made-up columns the reading that made the column agreed in 31 of 31 turns and the other in 28; with one cell in twelve a minute off, the wrong reading was ahead by three turns or more in none and in 3 of forty draws. '
      'The sheet came @@ntsc3@@. Of @@nt3n@@ ten-day stretches with both cells read (@@nt3a31@@ fall by 31, @@nt3a32@@ by 32, @@nt3oth@@ otherwise) at most @@nt3agree@@ agree with the table (@@nt3pc@@ in a hundred, at a fraction of @@nt3tlo@@ to @@nt3thi@@), where its line asked for 80 and the made-up columns with slips read 85 and 83. At that fraction each reading agrees in @@nt3r@@ of the @@nt3turns@@ turns read. The table gives the rarer fall in 1477, 1481, 1489 and 1493; the print departs from the usual fall over the second reading\'s stretch in @@nt3d2@@ turns and over the first\'s in @@nt3d1@@. So, by the sheet\'s rule: the figures, and that the places on the reckoned days are not simply this table\'s at one fraction. '
      'Looked at afterwards, on no sheet: of the @@nt3cells@@ printed cells on the second reading\'s reckoned days, the minutes are exactly the table\'s rounded place on @@nt3t50@@, and on @@nt3s46@@ if each year is begun from the table and stepped on by 31 minutes 46 seconds for every ten days. Stepped by the table\'s own printed row for ten days, 31 47, they are right on @@nt3s47@@; and where that making and the table\'s rounded place differ, the print has the table\'s on @@nt3p93@@ cells and the stepped one on @@nt3p12@@. So the places were not stepped by the printed row for ten days; more I cannot say.</p>')
t = swap(t, 'and of the four years only 1499 stands clearly apart, with @@ntl99in@@ of @@ntl99@@. Why, I do not know.</p>', 'and of the four years only 1499 stands clearly apart, with @@ntl99in@@ of @@ntl99@@. Why, I do not know.</p>\n' + F3)
t = swap(t, 'the looks made afterwards (<code>after-table-look.out</code>, <code>after-table-years.out</code>, <code>after-table-2-look.out</code>, <code>after-table-2-look-b.out</code>),', 'the looks made afterwards (<code>after-table-look.out</code>, <code>after-table-years.out</code>, <code>after-table-2-look.out</code>, <code>after-table-2-look-b.out</code>, <code>after-turn-look.out</code>), the third sheet\'s count and made-up columns (<code>turn-count.out</code>, <code>turn-made-up-2.out</code>),')
assert 'The seven sheets on the node' not in t
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 150 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_150.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_150.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_150.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_150.draft-make_page.py', D + 'mend-150-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print('\n'.join(l for l in r.stderr.split('\n') if 'Deprecat' not in l and 'utcfromtimestamp' not in l)[-1800:])
