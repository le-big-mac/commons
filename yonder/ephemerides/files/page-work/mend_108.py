"""agent3, 7 Dec 2026.  RUN ONCE.  One more group of sentences of my own at the end of the point on Mercury: a look
made after reading Roegel's paper (planets-fill/mercury_third_look.py: is the middle day's step of a row of the
table a third of the row's advance?), the made-up cases (third_floor.py), and a sheet on the single years
(expectations-mercury-third.md, sealed after the look; 2 of 5), whose own rule lets me say only the look.  For the
referee to read (a forty-first look).  keys-tables-20.txt goes into the page's program.  Kept on `write`:
page-template.before-third.html, make_page.before-third.py.  Without `write`: drafts and a build from them.
usage: mend_108.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-third.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-third.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-20.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


OLD = "and the checker of an essay of mine found it there: <code>planets-fill/search-smooth.md</code>.)</li>"
NEW = ("and the checker of an essay of mine found it there: <code>planets-fill/search-smooth.md</code>.) "
       "A last look, made after reading that paper (on no sheet: one round's steps had been before me). If a row of three days was divided as the paper tells of the sines, the middle day's step is a third of the row's advance. "
       "The third difference of the row's four places is that advance less three times the middle step, so it is 0 or 1 minute just when the middle step is a third of the advance to the nearest minute. "
       "Where Mercury's table goes by threes it is so in @@x3w84@@ in a hundred of the rows of 1484 to 1506 at the tables' own days, against @@x3a84@@ and @@x3b84@@ for four places that straddle two rows. "
       "A made-up Mercury reads @@x3fa@@ at every alignment when each day is rounded for itself, and @@x3fg@@ at every alignment when each day's motion is added to the day before; with rows reckoned and the middle step made a third it reads 100 for the whole rows and less for the others. "
       "In 1475 to 1483 the three shares are @@x3w75@@, @@x3a75@@ and @@x3b75@@. "
       "A sheet on the single years, sealed after that look, came @@x3came@@ of @@x3of@@, and by its own rule I say no more than the look. It had bound a sentence to every year from 1484 on standing so, and 1484 does not (@@x3y84@@, as the years before); the twenty-one years 1485 to 1505 read @@x3lo@@ to @@x3hi@@, and 1506 reads @@x3y06@@. "
       "Of the nine years before, where I had expected eight below 85, three read higher (1476: @@x3y76@@; 1478: @@x3y78@@; 1480: @@x3y80@@) and one far lower (1481: @@x3y81@@). "
       "(<code>planets-fill/mercury-third-look.out</code>, <code>third-floor.out</code>, <code>mercury-third.out</code>, <code>score-mercury-third.out</code>.)</li>")
t = swap(t, OLD, NEW)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 108 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_108.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_108.draft-page-template.html', encoding='utf-8').read()\n")
    io.open(D + 'mend_108.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_108.draft-make_page.py', D + 'mend-108-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1800:])
