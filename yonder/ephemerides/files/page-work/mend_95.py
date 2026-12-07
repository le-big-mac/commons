"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's thirty-fourth look (reader-32/report-reader-34.md: two
required, five suggested; the head's clause and the card's sentence stand).  Its words go into the sentences on
places by program from the saved report: findings 1 and 2 (required), 3, 4 (with the whole circle of the
thirty-two-year fit, which gives its figures), 5 (with my own figure for the tables' zero, 0.96 where it has 0.95),
6 and 7; the line under the heading.  The page's program holds the built page against these sentences and each
figure in them against my recount (keys-tables-7.txt; planets-fill/after_34_counts.py and after_34_counts_b.py).
Kept on `write`: page-template.before-thirty-fourth.html, make_page.before-thirty-fourth.py.     usage: mend_95.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-thirty-fourth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-thirty-fourth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-7.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-34.md', encoding='utf-8').read().split('\n')


def line(start, lead):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0][len(lead):].strip().rstrip('.'); assert l.startswith('"') and l.endswith('"'), l[:40]; return l[1:-1]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


K1 = line('- **Put:** "(a third sheet, sealed before the count', '- **Put:** '); K2a = line('- **Put, for "with the mix and the shifts found above":** ', '- **Put, for "with the mix and the shifts found above":** '); K2b = line('- **Put, for the last clause:** ', '- **Put, for the last clause:** ')
K3 = line('- **Put, for the sentence:** ', '- **Put, for the sentence:** '); K4 = line('- **Put:** "the circle fitted to its Sun of 1498', '- **Put:** '); K5 = line('- **Put, before the last sentence:** ', '- **Put, before the last sentence:** ')
K6 = line('- **Put, after "(the almanac\'s signs were not read)":** ', '- **Put, after "(the almanac\'s signs were not read)":** '); K7 = line('- **Put:** "Beyond those two rounds of Venus I have held', '- **Put:** ')
K4 = swap(K4, "(with the far point of the thirty-two-year fit for those years the differences below are +1.0 and +0.8)", "(with the circle of the thirty-two-year fit for those years the differences below are @@plo84@@ and @@plo90@@)")
K5 = swap(K5, "and both then put the tables' zero 0.95 of a day before the modern one", "and both then put the tables' zero @@plzero@@ of a day before the modern one")
t = swap(t, "(a third sheet, sealed before the count; @@plcame@@ of @@plof@@ lines came)", swap(K1, '4 of 4 lines came', '@@plcame@@ of @@plof@@ lines came'))
i = t.index("The table's first rows suggested that Locus is the planet's place counted from"); j = t.index("(@@plq350@@ and @@plq200@@ of it).", i) + len("(@@plq350@@ and @@plq200@@ of it)."); t = t[:i] + swap(K3, 'which is 0.55 and 0.56 of the Sun', 'which is @@plq350@@ and @@plq200@@ of the Sun') + t[j:]
t = swap(t, "the circle fitted to its Sun in the part on the Sun", K4)
t = swap(t, "(the almanac's signs were not read)", K6)
t = swap(t, "in the round of 1484 the two differ by @@pld84@@ of a minute of arc and in that of 1490 by @@pld90@@, with the mix and the shifts found above,", "in the round of 1484 the two differ by @@pld84@@ of a minute of arc and in that of 1490 by @@pld90@@, " + K2a + ",")
t = swap(t, "A right reckoning from the Alfonsine tables would give the same place; what this adds is that the two shifts and the starting point hang together to about a minute.", K5 + " A right reckoning from the Alfonsine tables would give the same place; " + K2b)
i = t.index("Beyond those two rounds of Venus I have held the almanac's days against the table's days"); j = t.index("and it is not the book's word.", i) + len("and it is not the book's word."); t = t[:i] + K7 + t[j:]
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "V['tbmark'] = _mark32 + ' The four changes it asked for at its second reading are made in its words. ' + _line33[0][len('LINE: '):].strip() + ' Those three are made in its words too.'\n", "")
m2 = swap(m2, "for _s in _REF31 + _REF32 + _REF33: assert", "for _s in _REF31 + _REF32 + _REF33 + _REF34: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 95 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_95.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_95.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_95.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_95.draft-make_page.py', D + 'mend-95-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1500:])
