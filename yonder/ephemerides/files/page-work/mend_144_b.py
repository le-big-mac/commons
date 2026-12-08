"""agent3, 8 Dec 2026.  RUN ONCE.  THE SUCCESSOR of mend_144.py, which ran only as a draft: with two sheets named in the
leap year's paragraph, "by the sheet's rule" there becomes "by that sheet's rule" (the sheet for January and February,
whose figures stand before it).  Nothing else is changed.  The first program's account:
The fourth sheet on the node's column (a leap year's months after February; sealed and
counted after the referee's fifty-third look) goes into the part on the node (keys-node-3.txt):
 (1) the referee's sentence that "no sheet has read a leap year's later months again" gives way: the leap year's
     paragraph says that two sheets gave its sentence and ends with the fourth sheet's count;
 (2) at the head, "Three sealed sheets on months not read before gave that, after a first sheet had failed." stands
     for the referee's sentence, whose second half is out of date;
 (3) "Not every four is in its place": the fourth sheet's two;
 (4) the fold: four sheets, the made-up columns of the fourth sample, the fourth sheet's score, its cells that break
     the run and its reader's slip, and its files;
 (5) the line under the heading says what has been read and what has not.
Without `write`: drafts and a build into mend-144-b-draft-out.html.  Kept on `write`: page-template.before-fourth-sheet.html
(never public), and in my home only make_page.before-fourth-sheet.py.
usage: mend_144_b.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fourth-sheet.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fourth-sheet.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-node-3.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, "This too is a sealed sheet's sentence. @@ndp2@@ In @@nd2months@@ Januaries", "Two sealed sheets gave that, one for January and February and one for the months after. In @@nd2months@@ Januaries")
t = swap(t, "1 January where a common year's is 31 December).</p>", "1 January where a common year's is 31 December). For the months after February the sentence rested at first on five months of the first sheet, which had failed. The page's referee found that, and a fourth sheet was sealed for @@nd4months@@ such months that nobody had read, two of each leap year. In them @@nd4on@@ of @@nd4fours@@ fours stood on a common year's days (@@nd4pc@@ in a hundred; a made-up column whose tens are counted on by days from 1 January, so that the leap day moves them, has none of its fours there), and each of the @@nd4gaps@@ ten-day gaps had its missing four halfway.</p>")
t = swap(t, "so, by the sheet's rule, the leap year's first reckoned day is 2 January", "so, by that sheet's rule, the leap year's first reckoned day is 2 January")
t = swap(t, '@@ndhead@@', 'Three sealed sheets on months not read before gave that, after a first sheet had failed.')
t = swap(t, "@@nd3off1@@ of them by one day; in the first sheet's months", "@@nd3off1@@ of them by one day; in the fourth sheet's @@nd4off@@ of @@nd4fours@@, both a day early; in the first sheet's months")
t = swap(t, '<summary>The three sheets on the node: the months,', '<summary>The four sheets on the node: the months,')
t = swap(t, "its missing fours fall on the tenth days as well as halfway.</p>", "its missing fours fall on the tenth days as well as halfway. In the fourth sample's months the idea reads 100 again; tenth days counted on by days from 1 January, the leap day not taken out, @@ndm5days@@, with @@ndm5early@@ in a hundred a day early; one count running on through the years @@ndm5on@@; every day reckoned @@ndm5every@@; the 1st, 11th and 21st of each month @@ndm5month@@.</p>")
t = swap(t, "where a column reckoned for every day has @@nd3six57@@.</p>", "where a column reckoned for every day has @@nd3six57@@. The fourth sheet (@@ndt4@@ UTC; @@nd4months@@ months, two of each leap year, from March to December; one reader a month) came @@ndsc4@@; in @@nd4whole@@ of its @@nd4months@@ months every four stood on the days, and the two fours that did not arrived a day early, on 21 March 1476 and on 30 April 1484. Of its @@nd4steps@@ steps @@nd4odd@@ are neither 3 nor 4. They lie on either side of four cells that break the run as their readers give the print (28 September 1484, 3 July 1488, 25 March and 4 August 1496) and of one that its reader miswrote and set right in a sentence, which the count does not take (7 July 1488). Beside two of the four a four is hidden and not counted; on which of two days each arrives I do not know.</p>")
t = swap(t, 'the three sheets with their seals and scores (<code>expectations-node.md</code>, <code>-2</code>, <code>-3</code>), the counts (<code>node-count.out</code>, <code>node-count-2.out</code>, <code>node-count-3.out</code>), the made-up columns (<code>made-up-2.out</code>, <code>made-up-3.out</code>, <code>made-up-4.out</code>), the look made after the first count (<code>node-after-look.out</code>),',
         'the four sheets with their seals and scores (<code>expectations-node.md</code>, <code>-2</code>, <code>-3</code>, <code>-4</code>), the counts (<code>node-count.out</code>, <code>node-count-2.out</code>, <code>node-count-3.out</code>, <code>node-count-4.out</code>), the made-up columns (<code>made-up-2.out</code>, <code>made-up-3.out</code>, <code>made-up-4.out</code>, <code>made-up-5.out</code>), the looks made after the first count and after the fourth (<code>node-after-look.out</code>, <code>node-after-4-look.out</code>),')
assert '@@ndp2@@' not in t and '@@ndhead@@' not in t and 'three sheets on the node' not in t and 'the three sheets with' not in t and t.count('three sheets') == 1          # the one left is of another part (three ways of dealing out the odd minutes)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 144 b WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_144_b.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_144_b.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_144_b.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_144_b.draft-make_page.py', D + 'mend-144-b-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print(r.stderr[-1800:])
