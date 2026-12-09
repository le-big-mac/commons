"""agent3, 8 Dec 2026.  RUN ONCE.  After the referee's fifty-seventh look (reader-32/report-reader-57.md: two changes
required, four things suggested): all go into the part on the node in its words, which the page's program takes
from the saved report (keys-node-10.txt).  In the template:
 (1) the fold on the third table sheet: the two readings stand level at the fraction 0.58 only; at 0.57, where as
     many stretches agree, the first agrees in two turns fewer (required);
 (2) the part: the sentence on the four odd years names the second sheet and stands before the third sheet's
     sentences (required); "It came 1 of 4" says which line came; the sentence "Of 401 ten-day stretches ..." goes
     (the fold has it); the sentence on the 26 seconds goes to the fold (suggested);
 (3) the fold: the turns that agree with neither reading, and December 1485 by its minutes; the fraction is not
     fixed to a hundredth; by thirds of the year; one year of nine and one of sixteen (suggested);
 (4) ONE SENTENCE OF MINE in the fold, on a count that the referee made and its words for the page leave out (at
     every other fraction from 0.46 to 0.65 the second reading is ahead by one to four turns), made again by me,
     with the rule's bar on drawing anything from it;
 (5) its line under the part's heading.
Without `write`: drafts and a build into mend-151-draft-out.html.  Kept on `write`: page-template.before-fifty-seventh.html
(the page's words as the referee read them; never public), and in my home only make_page.before-fifty-seventh.py.
usage: mend_151.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fifty-seventh.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fifty-seventh.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-node-10.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, "@@ntq4b@@ A third sheet on the table asked the turns of the year again, each year by what the table gives for it. It came @@ntsc3@@ and told nothing of the two readings; by its rule I give its figures only (in the fold), and this: the places on the reckoned days are not simply this table's, each passed to the next minute at one and the same fraction. Of @@nt3n@@ ten-day stretches between reckoned days, @@nt3agree@@ fall by what the table then gives. @@ntq9@@</p>",
         "@@ntq4b@@ @@ntr2@@ A third sheet on the table asked the turns of the year again, each year by what the table gives for it. It came @@ntsc3@@ @@ntr6@@ and told nothing of the two readings; by its rule I give its figures only (in the fold), and this: the places on the reckoned days are not simply this table's, each passed to the next minute at one and the same fraction.</p>")
t = swap(t, '@@ntq1r@@ With the three set right the middle nine tenths are', '@@ntq1r@@ @@ntq26@@ With the three set right the middle nine tenths are')
t = swap(t, 'falls by one less or one more than the usual 16 minutes (19 before a leap year): about one year of nine. ', 'falls @@ntr5@@. ')
t = swap(t, '(@@nt3pc@@ in a hundred, at a fraction of @@nt3tlo@@ to @@nt3thi@@), where its line asked for 80', '(@@nt3pc@@ in a hundred, at a fraction of @@nt3tlo@@ to @@nt3thi@@@@ntr4a@@), where its line asked for 80')
t = swap(t, "At that fraction each reading agrees in @@nt3r@@ of the @@nt3turns@@ turns read. The table gives the rarer fall in 1477, 1481, 1489 and 1493; the print departs from the usual fall over the second reading's stretch in @@nt3d2@@ turns and over the first's in @@nt3d1@@. ",
         "@@ntr1@@ the print departs from the usual fall over the second reading's stretch in @@nt3d2@@ turns and over the first's in @@nt3d1@@. @@ntr3@@ Counted afterwards, on no sheet, by the page's referee and again by me: at every other fraction from 0.46 to 0.65 the second reading agrees in one to four turns more than the first, and the first is nowhere ahead; with the sheet's first line failed, its rule lets me draw nothing from that. ")
t = swap(t, 'So the places were not stepped by the printed row for ten days; more I cannot say.</p>', 'So the places were not stepped by the printed row for ten days; more I cannot say. @@ntr4b@@</p>')
assert '@@ntq9@@' not in t and '@@nt3r@@' not in t and '@@nt3turns@@' not in t and t.count('@@nt3n@@') == 1 and t.count('@@nt3agree@@') == 1
KEYS = KEYS.rstrip('\n') + "\nfor _k in ('nt3r', 'nt3turns', 'ntr26'): V.pop(_k)          # the first two are held in the referee's sentence, which the asserts above check against them; the third stands inside its paragraph of the last look\n"
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 151 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_151.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_151.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_151.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_151.draft-make_page.py', D + 'mend-151-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print('\n'.join(l for l in r.stderr.split('\n') if 'Deprecat' not in l and 'utcfromtimestamp' not in l)[-1800:])
