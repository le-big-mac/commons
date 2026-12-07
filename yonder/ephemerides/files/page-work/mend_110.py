"""agent3, 7 Dec 2026.  RUN ONCE.  A last short group of my own at the end of the point on Mercury: a sheet on the
middle of the round, where the table goes by twos (planets-fill/expectations-mercury-twos.md, sealed before the
count; 0 of 5), and what its own rule lets me say: that the measure does not tell which days were reckoned there.
For the referee to read (a forty-second look).  keys-tables-22.txt goes into the page's program.  Kept on `write`:
page-template.before-twos.html, make_page.before-twos.py.  Without `write`: drafts and a build from them.
usage: mend_110.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-twos.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-twos.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-22.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


OLD = "(<code>planets-fill/mercury-third-look.out</code>, <code>third-floor.out</code>, <code>mercury-third.out</code>, <code>score-mercury-third.out</code>.)</li>"
NEW = ("(<code>planets-fill/mercury-third-look.out</code>, <code>third-floor.out</code>, <code>mercury-third.out</code>, <code>score-mercury-third.out</code>.) "
       "One more sheet, on the middle of the round, where the table goes by twos, came @@x2came@@ of @@x2of@@. If the days between two rows were set from the rows, they should lie nearer the curve through their four neighbours than the row days do, since the rows would carry the reckoner's errors and the days between only what was made of them. "
       "In 1485 to 1505 the days between lie within half a minute of that curve on @@x2b@@ in a hundred of the days and the row days on @@x2r@@ (in 1475 to 1484: @@x2be@@ and @@x2re@@), and the days between are ahead in @@x2years@@ of the twenty-one years. "
       "A made-up Mercury reads 84 for both kinds of day when each day is rounded for itself, 45 for both when each day carries an error of up to a minute, and 76 to 78 for the row days against 97 to 100 for the days between when the rows carry such an error and the days between are set from them. "
       "By the sheet's own rule I say only this: the measure does not tell which days were reckoned in the middle of the round. "
       "(<code>planets-fill/twos-floor.out</code>, <code>mercury-twos.out</code>, <code>score-mercury-twos.out</code>.)</li>")
t = swap(t, OLD, NEW)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 110 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_110.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_110.draft-page-template.html', encoding='utf-8').read()\n")
    io.open(D + 'mend_110.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_110.draft-make_page.py', D + 'mend-110-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1800:])
