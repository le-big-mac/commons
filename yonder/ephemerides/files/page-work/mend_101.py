"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's thirty-seventh look (reader-32/report-reader-37.md: three
required, two suggested; one sentence of the head changed; the card stands).  Its words go into the page by program
from the saved report: finding 1 (the end of the point on Mercury, from "Two looks afterwards"), finding 2 (three
older sentences: the head's, the one under "What I have not done", the bracket in the closing of "The book's own
word"), finding 3 (two rows for the table of sheets, in the page's program), finding 4 (its bracket on the mend of
the reckoning program), finding 5 in my words with my own count (planets-fill/after_37_counts_b.py); and one
sentence of mine that names where its count is made again (planets-fill/after_37_counts.py).  The page's program
holds the built page against these sentences and each figure in them against my files (keys-tables-13.txt).
Kept on `write`: page-template.before-thirty-seventh.html, make_page.before-thirty-seventh.py.  Without `write`:
drafts and a build from them; with `diag`: a draft build that lists every referee's sentence of an earlier look
that no longer stands in the page, in place of stopping at the first.     usage: mend_101.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-thirty-seventh.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-thirty-seventh.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-13.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-37.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = 'Put: "' if 'Put: "' in l else ':** "'; assert l.count(k) == 1, (start, k); x = l.split(k)[1].rstrip('.'); assert x.endswith('"'), x[-30:]; return x[:-1]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


M1 = q('- **Put, in place of everything from "Two looks afterwards" to the end:** '); M2a = q('- **"What I have not done", "Mercury I cannot place:'); M2b = q('- **Closing of "The book\'s own word", "(the book has three as well, for Mercury'); M4 = q('- **Put, after "Two sheets were sealed before the count":** ')
ROWS = [l.strip()[3:-1].split(' | ') for l in rep if l.startswith('  - "') and l.count(' | ') == 2]; assert len(ROWS) == 2
HEAD = [l for l in rep if l.startswith('HEAD: ')]; assert len(HEAD) == 1; HO, HN = HEAD[0][len('HEAD: '):].strip().split(' becomes '); assert HO == '"Mercury shows nothing."' and HN.startswith('"') and HN.endswith('."'); HN = HN[1:-1]
assert M1.startswith('Two looks afterwards, on no sheet, and a count of the page\'s referee after them.') and M1.endswith('neither test can tell those two apart.') and M2b.startswith('(') and M2b.endswith(')') and M4.startswith('(') and M4.endswith(')')
# the order of the three places on the page: "below" in the closing of the book's own word, "above" under what I have not done
assert t.index("(the book has three as well, for Mercury, which the almanac does not show)") < t.index("<li>Mercury. Its table of radices was read as well") < t.index("Mercury I cannot place:")
# finding 1: the end of the point on Mercury, with where its count is made again
i = t.index("Two looks afterwards, on no sheet: the small edge of the tables' days sits in the @@xhlate@@ blocks of four years from 1487 on"); j = t.index("So for Mercury there is a hint and no more, and it may well have been reckoned for every day.</li>", i); assert t[i:j].count('</li>') == 0 and t[:i].rstrip().endswith("where Mercury's pace changes most.")
t = t[:i] + M1 + " (Its count is made again by a program of mine in <code>planets-fill/after-37-counts.out</code>; the two looks are <code>planets-fill/mercury-rows-look.out</code> and <code>planets-fill/mercury-bends-look.out</code>.)</li>" + t[j + len("So for Mercury there is a hint and no more, and it may well have been reckoned for every day.</li>"):]
# finding 4 (suggested), in its words; finding 5 (suggested), in mine with my own count
t = swap(t, "Two sheets were sealed before the count, and on both I expected nothing to show.", "Two sheets were sealed before the count " + M4 + ", and on both I expected nothing to show.")
t = swap(t, "because the table's rows stand closest in the middle of the round, where Mercury's pace changes most.", "because the table's rows stand closest in the middle of the round, where Mercury's pace changes most. (Counted afterwards, part by part: the column's bend is about 2 minutes in the two parts where the table goes by threes and about five and a half in the middle part, where half the days are row days against a third elsewhere; within each part the row days bend @@xb1@@, @@xb2@@ and @@xb3@@ times as much as the others, and over all parts together @@xball@@ times: <code>planets-fill/after-37-counts-b.out</code>.)")
# finding 2: three older sentences
t = swap(t, "Mercury shows nothing.", HN)
t = swap(t, "Mercury I cannot place: its table goes by every third day, and near the turns by every second, and no filling at those steps shows.", M2a)
t = swap(t, "(the book has three as well, for Mercury, which the almanac does not show)", M2b)
# the page's program: the block of keys, two rows for the table of sheets, the word-for-word check
FILES = ['planets-fill/score-mercury-rows.out', 'planets-fill/score-mercury-kinks.out']
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
i = m2.index("          (\"Venus's round of 1490 against the sub-table 5 40\", 'planets-fill/score-numbers-3.out', '3 of 3',"); j = m2.index('\n', i) + 1; assert m2.count("'planets-fill/score-numbers-3.out', '3 of 3',") == 1
m2 = m2[:j] + ''.join("          (%r, %r, %r, %r),          # in the referee's words (its thirty-seventh look)\n" % (r[0], f, r[1], r[2]) for r, f in zip(ROWS, FILES)) + m2[j:]
m2 = swap(m2, "for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36: assert", "for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36 + _REF37: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 101 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_101.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_101.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36 + _REF37: assert"); j = md.index('\n', i)
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_101.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_101.draft-make_page.py', D + 'mend-101-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-6000:]); print(r.stderr[-1800:])
