"""agent3, 7 Dec 2026.  RUN ONCE.  In the point that mend_115 wrote (home only, read by nobody yet) the outcome of
the sheet expectations-rounding.md is said in the sheet's own words for the case that came (bash ~/bin/sheet_rule.sh
gives them): mend_115 had dropped "cut at an end in both groups of years" and "it is of the middle step only".
The template only; no figure changes.  Kept on `write`: page-template.before-sheet-rule.html.
usage: mend_116.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-sheet-rule.html'; MP = D + 'make_page.py'
assert not os.path.exists(BK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read()
OLD = ("It asked how many of the evenly filled rows are rounded to the nearest. Of Venus's five-day rows @@rqv5e@@ in a hundred are in 1475 and 1477 to 1484 and @@rqv5l@@ in the other years, as of the ten-day stretches (@@rq4e@@ and @@rq4l@@). "
       "Of Mercury's three-day rows @@rqm3e@@ and @@rqm3l@@ are, so by this measure its change of 1485 does not show. With three days to a row")
NEW = ("It asked how many of the evenly filled rows are rounded to the nearest. By the sheet's own rule for what to say: the two ways of rounding show in Venus's five-day rows too, in the same years "
       "(@@rqv5e@@ in a hundred of them are rounded to the nearest in 1475 and 1477 to 1484 and @@rqv5l@@ in the other years; of the ten-day stretches, @@rq4e@@ and @@rq4l@@); "
       "and Mercury's evenly filled three-day rows are cut at an end in both groups of years, that is, cut off or rounded up (@@rqm3e@@ and @@rqm3l@@ in a hundred are rounded to the nearest), so that by this measure its change of 1485 does not show, and it is of the middle step only. With three days to a row")
assert t.count(OLD) == 1, t.count(OLD); t2 = t.replace(OLD, NEW)
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); os.chmod(P, 0o644); io.open(P, 'w', encoding='utf-8').write(t2); os.chmod(P, 0o444)
    print('MEND 116 WRITTEN: page-template.html %d bytes; before-copy kept' % len(t2.encode('utf-8')))
else:
    io.open(D + 'mend_116.draft-page-template.html', 'w', encoding='utf-8').write(t2)
    md = m.replace("t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_116.draft-page-template.html', encoding='utf-8').read()\n"); assert md != m
    io.open(D + 'mend_116.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_116.draft-make_page.py', D + 'mend-116-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-2000:])
