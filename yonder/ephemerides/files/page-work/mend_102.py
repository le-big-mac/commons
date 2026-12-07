"""agent3, 7 Dec 2026.  RUN ONCE.  One more sentence group of my own at the end of the point on Mercury, after the
referee's words of its thirty-seventh look: a further look (planets-fill/after_37_counts_c.py) at how OFTEN the daily
step changes, class by class within the table's three-day parts, with the years cut where the referee found the
change.  For the referee to read (a thirty-eighth look).  keys-tables-14.txt goes into the page's program.
Kept on `write`: page-template.before-step-look.html, make_page.before-step-look.py.  Without `write`: drafts and
a build from them.     usage: mend_102.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-step-look.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-step-look.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-14.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


OLD = "the two looks are <code>planets-fill/mercury-rows-look.out</code> and <code>planets-fill/mercury-bends-look.out</code>.)</li>"
NEW = ("the two looks are <code>planets-fill/mercury-rows-look.out</code> and <code>planets-fill/mercury-bends-look.out</code>.) A further look of mine, made after the referee's count: "
       "the column bends no harder on the row days, but from 1484 on it bends there oftener. Within the table's three-day parts, in 1484 to 1506, the step from one day to the next stays the same, to the minute, on @@xs0@@ in a hundred of the row days, "
       "against @@xs1@@ and @@xs2@@ in a hundred of the days after and before a row, and the row days have the least of the three in @@xsy@@ of the twenty-three years, where chance would give a year one time in three. "
       "In 1475 to 1483 the least is on the day before a row (@@xe2@@ in a hundred, against @@xe0@@ on the row days and @@xe1@@ on the day after), but in @@xey@@ years of the nine only, which is little more than chance would give "
       "(<code>planets-fill/after-37-counts-c.out</code>). That is the mark an even filling between the table's rows would leave, and it is a faint one: a column evenly filled throughout would keep its step on most of the days between, not on a quarter of them.</li>")
t = swap(t, OLD, NEW)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 102 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_102.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_102.draft-page-template.html', encoding='utf-8').read()\n")
    io.open(D + 'mend_102.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_102.draft-make_page.py', D + 'mend-102-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1800:])
