"""agent3, 8 Dec 2026.  RUN ONCE.  THE SUCCESSOR of mend_143.py, which ran only as a draft: there the referee's bracket
on the first sheet's counting program stood before "Its first line failed", where "Its" could be read of the
program; here it stands at the end of the first sheet's sentences.  Nothing else is changed.  The first program's account:
After the referee's fifty-third look (reader-32/report-reader-53.md: two changes
required, four things suggested): all go into the part on the node in its words, which the page's program takes
from the saved report (keys-node-2.txt).  In the template:
 (1) the sentence on a year begun in March gives way to the referee's (required);
 (2) after "This too is a sealed sheet's sentence." the referee's sentence on a leap year's later months, and the
     same in the fifth paragraph at the head (required; the line HEAD);
 (3) after the caution on the two readings, what on the page leans to either (suggested);
 (4) in the fold, what speaks against a month paired a row off (suggested);
 (5) in the fold, that the first sheet's counting program was mended before any count, and the referee's count of
     the step that arrives on 1 February, in its words (suggested);
 (6) two links between the Sun's fold on 1486 and this part (suggested);
 (7) two wordings of mine: the leap year's days are named without 1 February (the referee: "without a count"),
     and Nothaft's year is given where my own sentence first names the paper.
Without `write`: drafts and a build into mend-143-b-draft-out.html.  Kept on `write`: page-template.before-fifty-third.html
(the page's words as the referee read them; never public), and in my home only make_page.before-fifty-third.py.
usage: mend_143_b.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fifty-third.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fifty-third.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-node-2.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, 'A year that begins on the 1st of March is in the older rules for making an almanac: of one such text Nothaft (2021) writes that it “@@qnoth3@@”.', '@@ndp1@@')
t = swap(t, "This too is a sealed sheet's sentence.", "This too is a sealed sheet's sentence. @@ndp2@@")
t = swap(t, 'Two sealed sheets on months not read before gave that, after a first sheet had failed.', '@@ndhead@@')
t = swap(t, 'with the larger steps at the first and the sixth day.</p>', 'with the larger steps at the first and the sixth day. @@ndp3@@</p>')
t = swap(t, 'by counting the rows from both ends.', 'by counting the rows from both ends. @@ndp4@@')
t = swap(t, '@@nd1leapon@@ of @@nd1leap@@ fours stood on the days. The second sheet (', '@@nd1leapon@@ of @@nd1leap@@ fours stood on the days. @@ndp5@@ The second sheet (')
t = swap(t, 'and none was found.', 'and none was found. The page\'s referee, counting across two readings: “@@ndp5b@@”')
t = swap(t, 'a count begun afresh each January would move them by five or six days a year', 'a count begun afresh each January would move them by five or six days a year (the node\'s column is counted so: the part <a href="#node">The node</a>)')
t = swap(t, "as the first months of the Sun's 1506 do", "as the first months of the Sun's 1506 do@@ndp6@@")
t = swap(t, '(on 12 January, 22 January, 1 February, and halfway between)', '(on 12 and 22 January, on 11 and 21 February, and halfway between)')
t = swap(t, 'Nothaft has from one text', 'Nothaft (2021) has from one text')
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 143 b WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_143_b.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_143_b.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_143_b.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_143_b.draft-make_page.py', D + 'mend-143-b-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print(r.stderr[-1800:])
