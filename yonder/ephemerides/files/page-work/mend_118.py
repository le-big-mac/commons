"""agent3, 7 Dec 2026.  RUN ONCE.  One paragraph more in the fold of the point on three ways of dealing out the
odd minutes, after its paragraph on 1476: what that year is in Saturn and Jupiter (steps laid in order: looks on no
sheet, made after the point went out at 15:06 UTC), and a sheet on the Sun's column of 1476 that came 0 of 3.
In my own words, for the referee to read (a forty-fifth look).  keys-tables-28.txt goes into the page's program.
Kept on `write`: page-template.before-1476.html, make_page.before-1476.py.  Without `write`: drafts and a build.
usage: mend_118.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-1476.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-1476.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-28.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


NEW = ("<p>What 1476 is in Saturn and Jupiter, from looks made after this point went out, on no sheet: a year of steps laid in order. Jupiter's daily step keeps one size for a run of days and then takes the next: from 1 March 1476 it is 14 minutes a day for fourteen days and then 13 for fifteen, where from 1 March 1477 it goes 15, 14, 14, 15, 14, 14, 15, 14, 14, 15. "
       "It changes @@y76jch@@ times in the year, against @@y76jchlo@@ to @@y76jchhi@@ in the other years, and @@y76jtpc@@ in a hundred of those changes turn back (@@y76jtb@@ of them), against @@y76jtlo@@ to @@y76jthi@@. Saturn's step changes @@y76sch@@ times, against @@y76schlo@@ to @@y76schhi@@, though it goes back and forth where one size gives way to the next. "
       "Such a column is smoother than a straight filling of it. Of a hundred days of 1476, @@y76sm@@ (Saturn) and @@y76jm@@ (Jupiter) have a fourth difference of 0 or 1 minute, where three made-up fillings from the year's own places on the tables' days (the line to the nearest, the line cut by the pace, a curve through four places) have @@y76sb@@ and @@y76jb@@ at most; in none of their other thirty-one years does either column pass the best of its three by as much as 5. "
       "Venus's 1476 passes it by as much (@@y76vm@@ against @@y76vb@@), but so do other years of Venus (1502, 1499, 1505); Mars's 1476 does not (@@y76mm@@ against @@y76mb@@), and Mars's years of that kind are others (1487, 1499, 1497). "
       "A sheet sealed on the Sun's column of 1476 came @@sun76came@@ of @@sun76of@@: by its rule I say only the figures (@@sun76m@@ days in a hundred, against @@sun76o@@ at most in 1475 and 1477 to 1485, where 8 more were asked), and that the Sun's 1476 does not share it. Why that one year was made so, I do not know. "
       "(<code>planets-fill/year-1476-table.out</code>, <code>year-1476-steps.out</code>, <code>smooth-years-look-2.out</code>, <code>turnbacks-look.out</code>, <code>sun-1476.out</code>, <code>score-sun-1476.out</code>.)</p>\n")
ANCH_T = "hence 9 for Saturn's 8.)</p>\n"; t = swap(t, ANCH_T, ANCH_T + NEW)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 118 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_118.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_118.draft-page-template.html', encoding='utf-8').read()\n")
    io.open(D + 'mend_118.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_118.draft-make_page.py', D + 'mend-118-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-2500:])
