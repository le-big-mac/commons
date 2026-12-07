"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's thirty-third look (reader-32/report-reader-33.md: three
required, four suggested; the head's clause, the card's sentence and the line under the heading given again).  Its
words go into the paragraph on numbers against numbers by program from the saved report: findings 1, 2 and 3
(required), 4 (with my own figures for the first round, 0.76 to 0.84 where it has 0.77 to 0.85), 5, and of 7 its
clause on which sub-tables were read and its sentence on the four advances that could not be compared; the clause of
the page's head; the line under the heading.  Not taken: 6 (what Locus is counted from: a count of its own that it
asks me to make again first).  The page's program holds the built page against these sentences and each figure in
them against my recount (keys-tables-5.txt; planets-fill/after_33_counts.py and after_33_counts_b.py).
Kept on `write`: page-template.before-thirty-third.html, make_page.before-thirty-third.py.     usage: mend_93.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-thirty-third.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-thirty-third.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-5.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-33.md', encoding='utf-8').read().split('\n')


def line(start, lead):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0][len(lead):].strip(); assert l.startswith('"') and l.endswith('"'), l[:40]; return l[1:-1]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


H1 = line('- **Put, in place of everything from "In the round of 1484"', '- **Put, in place of everything from "In the round of 1484" to "one, the nearer.", once you have made the counts again:** ')
H2 = line('- **Put:** "and 33 of the 36 five-day advances', '- **Put:** '); H3 = line('- **Put:** "Beyond those two rounds of Venus', '- **Put:** ')
H4 = line('- **Put, after the text of finding 1:** ', '- **Put, after the text of finding 1:** '); H5 = line('- **Put, after "so the numbers add less than the days did.":** ', '- **Put, after "so the numbers add less than the days did.":** ')
HEAD = [l for l in rep if l.startswith('HEAD: ')][0][len('HEAD: '):].strip()
H4 = swap(H4, 'the table is entered 0.77 to 0.85 of a day late in the round of 1484 and 0.08 to 0.16 in that of 1490.', 'the table is entered @@nbs84a@@ to @@nbs84b@@ of a day late in the round of 1484 and @@nbs90a@@ to @@nbs90b@@ in that of 1490.')
# finding 7: which sub-tables, and the four advances that could not be compared
t = swap(t, "I had the column Locus of the two sub-tables nearest each round read, every page by two fresh readers", "I had the column Locus of the sub-table at which that round's centre lies by my reckoning, and its neighbour, read, every page by two fresh readers")
# finding 2
t = swap(t, "and @@nbf4@@ of the @@nbf4of@@ five-day advances round the loop. ", H2 + " Four of the forty five-day advances of 1490 could not be compared: rows 220 to 230 of the sub-table 5 50 stand below the cut of the readers' pictures. ")
# findings 1 and 4
i = t.index("In the round of 1484 it follows the sub-table headed 3 30:"); j = t.index("in both rounds the almanac follows one, the nearer.", i) + len("in both rounds the almanac follows one, the nearer."); t = t[:i] + H1 + ' ' + H4 + t[j:]
# finding 5
t = swap(t, "so the numbers add less than the days did.</p>", "so the numbers add less than the days did. " + H5 + "</p>")
# finding 3
i = t.index("Beyond those two rounds of Venus I have held the almanac's days against the table's days"); j = t.index("nor why one round is entered at the table's rows and another most of a day after them.", i) + len("nor why one round is entered at the table's rows and another most of a day after them."); t = t[:i] + H3 + t[j:]
# the head's clause
t = swap(t, "and I have held days against days, not the almanac's numbers against the tables'.", HEAD)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "V['tbmark'] = _mark32 + ' The four changes it asked for at its second reading are made in its words.'\n", "")
m2 = swap(m2, "for _s in _REF31 + _REF32: assert", "for _s in _REF31 + _REF32 + _REF33: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 93 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_93.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_93.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_93.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_93.draft-make_page.py', D + 'mend-93-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1500:])
