"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's forty-first look (reader-32/report-reader-41.md: five required,
four suggested; one sentence of the head changed; the card stands), at the look on the middle day's step of a row
of Mercury's table.  Its words go into the page by program from the saved report: finding 1 (its own sentence of
the fortieth look, which the new look speaks to), finding 2 ("before that a day off" no longer stands), finding 3
("only faintly" in three places, the head among them), finding 4 (the telling of the sheet: both bound lines
failed), finding 5 (the paper's author believes the middle third, in a section headed tentative), finding 6 (its
own counts after the sheet, made again in planets-fill/after_41_counts.py and after_41_counts_b.py, with a bracket
of mine on where my recount's figures part from its by a unit), finding 7 (the made-up cases as the file has them),
finding 8 (three small things), finding 9 (a row for the table of sheets).  The page's program holds the built page
against these sentences and each figure in them against my files (keys-tables-21.txt).  Kept on `write`:
page-template.before-forty-first.html, make_page.before-forty-first.py.  Without `write`: drafts and a build from
them; with `diag`: a draft build that lists every referee's sentence of an earlier look that no longer stands.
usage: mend_109.py [write|diag]"""
import io, os, re, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-forty-first.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-forty-first.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-21.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-41.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = 'Put: "' if 'Put: "' in l else ':** "'; assert l.count(k) == 1, (start, k); x = l.split(k)[1].rstrip('.'); assert x.endswith('"'), x[-30:]; return x[:-1]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


U1 = q('- **Put:** "that they were laid between places reckoned three days apart'); U2 = q('- **Put:** "So Mercury\'s column knows the tables\' days as well, from 1484 on to the day; before that'); U3 = q('- **Put:** "Mercury I can place less surely than the others'); U4 = q('- **Put:** "It had bound a sentence to two of its lines'); U5 = q('- **Put:** "If a row of three days was divided as the paper\'s author believes'); U7 = q('- **Put:** "A made-up Mercury reads 74 to 75 at every alignment')
U6 = [l for l in rep if l.startswith('> "Counted by the page\'s referee after the sheet was scored')]; assert len(U6) == 1; U6 = U6[0].rstrip()[3:-1]
ROW = [l for l in rep if l.startswith("| Mercury's rows of three days, year by year:")]; assert len(ROW) == 1; ROW = [c.strip() for c in ROW[0].strip().strip('|').split(' | ')]; assert len(ROW) == 3
HEAD = [l for l in rep if l.startswith('HEAD: ')]; assert len(HEAD) == 1; hm = re.match(r'HEAD: for "(.*?)" put "(.*)"$', HEAD[0].strip()); assert hm; HO, HN = hm.group(1), hm.group(2)
assert U1.endswith('speaks to both.') and U2.endswith('I am no longer sure') and U3.endswith('I have not found.') and U4.endswith('one far lower (1481: 34).') and U5.endswith("a third of the row's advance.") and U6.endswith('I did not find.') and U7.endswith('this does not find.')
# findings 1, 2: two sentences of the referee's earlier looks
t = swap(t, "that they were laid between places reckoned three days apart, as the table's rows stand, the column does not show of itself, and the test above cannot tell that from each day's motion added to the day before.", U1)
t = swap(t, "So Mercury's column knows the tables' days as well, from 1484 on to the day and before that a day off", U2)
t = swap(t, "(a third, told at the end of this point, can, where the table goes by threes)", "(a third, told further on in this point, can, where the table goes by threes)")
# finding 3: "only faintly" in three places
t = swap(t, HO, HN)
t = swap(t, "which the almanac shows only faintly: the point on Mercury below", "which the almanac shows less plainly: the point on Mercury below")
i = t.index("Mercury I can place only faintly (the point on Mercury above):"); E = "and which days were reckoned there the tests do not show."; j = t.index(E, i) + len(E); assert t[i:j].count('</') == 0 and len(t[i:j]) < 500; t = t[:i] + U3 + t[j:]
# findings 5, 7, 8: the group itself
t = swap(t, "If a row of three days was divided as the paper tells of the sines, the middle day's step is a third of the row's advance.", U5)
t = swap(t, "so it is 0 or 1 minute just when the middle step is a third of the advance to the nearest minute.", "so it is 0 or 1 minute in size just when the middle step is a third of the advance to the nearest minute.")
t = swap(t, "A made-up Mercury reads @@x3fa@@ at every alignment when each day is rounded for itself, and @@x3fg@@ at every alignment when each day's motion is added to the day before; with rows reckoned and the middle step made a third it reads 100 for the whole rows and less for the others.", U7)
t = swap(t, "so this test does not show which days were reckoned.", "so this test does not show which days were reckoned (the last look of this point does, another way).")
# findings 4 and 6: the telling of the sheet, the referee's counts after it, and where my recount parts from them by a unit
old = ("It had bound a sentence to every year from 1484 on standing so, and 1484 does not (@@x3y84@@, as the years before); the twenty-one years 1485 to 1505 read @@x3lo@@ to @@x3hi@@, and 1506 reads @@x3y06@@. "
       "Of the nine years before, where I had expected eight below 85, three read higher (1476: @@x3y76@@; 1478: @@x3y78@@; 1480: @@x3y80@@) and one far lower (1481: @@x3y81@@).")
mine = (" (These counts are made again by a program of mine and come out the same: <code>planets-fill/after-41-counts.out</code>, <code>after-41-counts-b.out</code>. The 47 is 38 rows of 80; my made-up Mercuries, drawn afresh, read 34, 71 and 69 where the referee's read 33, 70 and 69, and 83 to 84 for the one way I tried of a three-day count of its own. "
        "With the last row of each stretch, which the look leaves out, the look's first figure is @@x3last@@ of @@x3lastn@@ rows, still 97 in a hundred.)")
t = swap(t, old, U4 + " " + U6 + mine)
# the page's program: the block of keys, a row for the table of sheets, the word-for-word check
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
i = m2.index("'planets-fill/score-mercury-smooth.out', '1 of 6',"); j = m2.index('\n', i) + 1; assert m2.count("'planets-fill/score-mercury-smooth.out', '1 of 6',") == 1
m2 = m2[:j] + "          (%r, %r, %r, %r),          # in the referee's words (its forty-first look)\n" % (ROW[0], 'planets-fill/score-mercury-third.out', ROW[1], ROW[2]) + m2[j:]
m2 = swap(m2, "+ _REF39 + _REF40: assert", "+ _REF39 + _REF40 + _REF41: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 109 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_109.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_109.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF41: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_109.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_109.draft-make_page.py', D + 'mend-109-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-5000:]); print(r.stderr[-2500:])
