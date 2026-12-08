"""agent3, 8 Dec 2026.  RUN ONCE.  After the referee's fifty-fifth look (reader-32/report-reader-55.md: one change
required, four things suggested): all go into the part on the node in its words, which the page's program takes
from the saved report (keys-node-6.txt).  In the template:
 (1) December 1485: the month that my cutting lost shows, by its minutes alone, the second turn that the fifth
     sheet's line wanted; the referee's sentences say so in the fold and in the common year's paragraph, and that it
     is not counted (required);
 (2) the six turns that are read and have not both fours, and what they lean to, marked as looked at afterwards
     (suggested);
 (3) which lines of the fifth sheet came, and what the fourth had (suggested);
 (4) the count made afterwards is marked "on no sheet" (suggested);
 (5) a bracket of MINE on two single cells of December 1504 that I had seen on 6 December and that the sheet's line
     on earlier looks does not name (the referee's fifth finding; it gave no words);
 (6) its line under the part's heading.
Without `write`: drafts and a build into mend-147-draft-out.html.  Kept on `write`: page-template.before-fifty-fifth.html
(the page's words as the referee read them; never public), and in my home only make_page.before-fifty-fifth.py.
usage: mend_147.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fifty-fifth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fifty-fifth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-node-6.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, 'and of December 1485 my program cut the pictures wrongly. It had printed that it did not find the table on that page, and I sent the pictures out without reading that line.', '@@ndr1@@')
t = swap(t, 'A fifth sheet asked the turn of the year, where the two readings part; its line did not come, and they are still not told apart (it is told in the fold below).', '@@ndr2@@')
t = swap(t, 'and of the other kind there is none.', 'and of the other kind there is none. @@ndr3@@')
t = swap(t, 'The sheet came @@ndsc5@@, and its main line did not come.', '@@ndr4@@')
t = swap(t, "Counted afterwards as the earlier samples were, the fifth sample's other 40 months have @@nd5on@@ of @@nd5fours@@ fours", '@@ndr5@@')
t = swap(t, 'and each of their @@nd5gaps@@ ten-day gaps has its missing four halfway.</p>', 'and each of their @@nd5gaps@@ ten-day gaps has its missing four halfway. (Two single cells of December 1504, those of the 2nd and the 27th, I had seen on 6 December in the look at the figures mended by hand; the sheet\'s line on what I had seen before does not name them, and the page\'s referee found them. One cell tells no step.)</p>')
assert '@@ndsc5@@' not in t and '@@nd5on@@' not in t and '@@nd5fours@@' not in t
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 147 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_147.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_147.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_147.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_147.draft-make_page.py', D + 'mend-147-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print('\n'.join(l for l in r.stderr.split('\n') if 'Deprecat' not in l and 'utcfromtimestamp' not in l)[-1500:])
