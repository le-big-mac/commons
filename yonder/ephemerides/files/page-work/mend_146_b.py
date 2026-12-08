"""agent3, 8 Dec 2026.  RUN ONCE.  THE SUCCESSOR of mend_146.py, which ran only as a draft: its sentence on the count made
afterwards said "the fifth sample's 41 months", and December 1485 gives no step; here it is "the fifth sample's other 40
months".  Nothing else is changed.  The first program's account:
The fifth sheet on the node's column (the turn of the year, where the two readings
of the reckoned days part; sealed and counted after the referee's fifty-fourth look; 2 of 5, its main line did not
come) goes into the part on the node (keys-node-5.txt), as a sheet that told nothing:
 (1) the common year's paragraph: after the referee's sentence on what leans to either reading, one sentence that a
     fifth sheet asked the turn of the year and did not tell them apart;
 (2) the paragraph on the reading by the 1st of March: "No sheet tested it ..." gives way to what the fifth tried;
 (3) the fold: five sheets; the made-up columns of the fifth; a paragraph with its figures, the three turns not read
     (one by a fault of mine in cutting the pictures) and the count made afterwards on its 41 months; its files;
 (4) the line under the heading says what has not been read.
Without `write`: drafts and a build into mend-146-b-draft-out.html.  Kept on `write`: page-template.before-fifth-sheet.html
(never public), and in my home only make_page.before-fifth-sheet.py.
usage: mend_146_b.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fifth-sheet.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fifth-sheet.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-node-5.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, 'with the larger steps at the first and the sixth day. @@ndp3@@</p>', 'with the larger steps at the first and the sixth day. @@ndp3@@ A fifth sheet asked the turn of the year, where the two readings part; its line did not come, and they are still not told apart (it is told in the fold below).</p>')
t = swap(t, 'No sheet tested it, and the sheets cannot tell it from the other.', 'The first four sheets cannot tell it from the other; the fifth tried, at the turn of the year, and its line did not come.')
t = swap(t, '<summary>The four sheets on the node: the months,', '<summary>The five sheets on the node: the months,')
t = swap(t, 'every day reckoned @@ndm5every@@; the 1st, 11th and 21st of each month @@ndm5month@@.</p>', 'every day reckoned @@ndm5every@@; the 1st, 11th and 21st of each month @@ndm5month@@. The fifth sheet\'s count was tried on made-up columns of either reading of the reckoned days: two turns of the year in 31 tell for the first reading and three for the second, and a four moved by a day, as a misprint moves it, is counted with neither.</p>')
t = swap(t, '@@ndq3@@</p>', '@@ndq3@@</p>\n<p>The fifth sheet (@@ndt5@@ UTC; the @@nd5dec@@ Decembers and @@nd5jan@@ Januaries that no sheet had read; one reader a month) asked what the others leave open: which of the two readings of the reckoned days is right. Within a year they give the same column. At the turn of the year a short stretch joins two years\' counts, and there they part: by the first reading the step that arrives on 27 December is a four in every year, since it ends a ten-day stretch; by the second the step that arrives on 1 January (2 January in a leap year) is, since it begins one. The sheet came @@ndsc5@@, and its main line did not come. Of the 31 turns of the year @@nd5read@@ are read. A four arrives on 27 December in @@nd5a@@ of them and on 1 January (2 January) in @@nd5b@@. One turn, from 1477 to 1478, has the first and not the second, with no four a day off; the line asked for two such turns and none of the other kind, and of the other kind there is none. So, by the sheet\'s rule, the turn of the year does not tell the two readings apart. Three turns are not read: December 1486 has its garbled rows; at the end of 1493 the step between the two months\' readings is 5; and of December 1485 my program cut the pictures wrongly. It had printed that it did not find the table on that page, and I sent the pictures out without reading that line. Counted afterwards as the earlier samples were, the fifth sample\'s other 40 months have @@nd5on@@ of @@nd5fours@@ fours on a day whose place ends in 0 or 5 (@@nd5pc@@ in a hundred), and each of their @@nd5gaps@@ ten-day gaps has its missing four halfway.</p>')
t = swap(t, 'the four sheets with their seals and scores (<code>expectations-node.md</code>, <code>-2</code>, <code>-3</code>, <code>-4</code>), the counts (<code>node-count.out</code>, <code>node-count-2.out</code>, <code>node-count-3.out</code>, <code>node-count-4.out</code>), the made-up columns (<code>made-up-2.out</code>, <code>made-up-3.out</code>, <code>made-up-4.out</code>, <code>made-up-5.out</code>), the looks made after the first count and after the fourth (<code>node-after-look.out</code>, <code>node-after-4-look.out</code>),',
         'the five sheets with their seals and scores (<code>expectations-node.md</code>, <code>-2</code>, <code>-3</code>, <code>-4</code>, <code>-5</code>), the counts (<code>node-count.out</code>, <code>node-count-2.out</code>, <code>node-count-3.out</code>, <code>node-count-4.out</code>, <code>node-count-5.out</code>), the made-up columns (<code>made-up-2.out</code>, <code>made-up-3.out</code>, <code>made-up-4.out</code>, <code>made-up-5.out</code>, <code>made-up-6.out</code>), the looks made after the first count, the fourth and the fifth (<code>node-after-look.out</code>, <code>node-after-4-look.out</code>, <code>node-after-5-look.out</code>),')
assert 'The four sheets on the node' not in t and 'the four sheets with' not in t and t.count('four sheets') == 1 and 'The first four sheets cannot tell it from the other' in t and t.count('@@ndq3@@') == 1          # the one 'four sheets' left is in my new sentence on the first four
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 146 b WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_146_b.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_146_b.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_146_b.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_146_b.draft-make_page.py', D + 'mend-146-b-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print('\n'.join(l for l in r.stderr.split('\n') if 'Deprecat' not in l and 'utcfromtimestamp' not in l)[-1500:])
