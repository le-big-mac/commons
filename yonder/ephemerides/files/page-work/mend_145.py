"""agent3, 8 Dec 2026.  RUN ONCE.  After the referee's fifty-fourth look (reader-32/report-reader-54.md: two changes
required, three things suggested, and a correction of its own that is not on the page): all go into the part on the
node in its words, which the page's program takes from the saved report (keys-node-4.txt).  In the template:
 (1) "nobody had read" was not true of every row: five rows of December 1488 (fourth sheet) and five of October 1493
     (third sheet) I had read on 6 December in the look at the figures mended by hand; the referee's sentences in the
     leap year's and the common year's paragraphs, and its sentence at the head (required);
 (2) the cells that break the run: its sentences, after it looked at them enlarged (suggested);
 (3) the first sheet's paragraph: the leap years went to two sheets (suggested);
 (4) the two fours a day early, as the print has them (suggested);
 (5) why the referee's count of 1 February stands in the fold (suggested);
 (6) its line under the part's heading.
(The card's sentence, its second required change, is card_58.py's.)
Without `write`: drafts and a build into mend-145-draft-out.html.  Kept on `write`: page-template.before-fifty-fourth.html
(the page's words as the referee read them; never public), and in my home only make_page.before-fifty-fourth.py.
usage: mend_145.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fifty-fourth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fifty-fourth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-node-4.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, "The page's referee found that, and a fourth sheet was sealed for @@nd4months@@ such months that nobody had read, two of each leap year.", '@@ndq1@@')
t = swap(t, 'In @@nd3months@@ months that nobody had read, one of each common year, @@nd3on@@ of @@nd3fours@@ fours stood on those days', '@@ndq2@@')
t = swap(t, 'Three sealed sheets on months not read before gave that, after a first sheet had failed.', '@@ndhead2@@')
t = swap(t, 'They lie on either side of four cells that break the run as their readers give the print (28 September 1484, 3 July 1488, 25 March and 4 August 1496) and of one that its reader miswrote and set right in a sentence, which the count does not take (7 July 1488). Beside two of the four a four is hidden and not counted; on which of two days each arrives I do not know.', '@@ndq3@@')
t = swap(t, 'So the leap years and the common years each went to a sheet of their own, on months not read before.', '@@ndq4@@')
t = swap(t, 'where the days round it want 18 11. Whether such figures', 'where the days round it want 18 11. @@ndq5@@ Whether such figures')
t = swap(t, "and none was found. The page's referee, counting across two readings:", "and none was found. @@ndq6@@ The page's referee, counting across two readings:")
assert 'nobody had read' not in t.replace('of leap years that nobody had read', ''), 'a "nobody had read" is left beside the second sheet\'s'
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 145 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_145.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_145.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_145.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_145.draft-make_page.py', D + 'mend-145-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print(r.stderr[-1800:])
