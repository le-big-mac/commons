"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's forty-sixth look (reader-32/report-reader-46.md: three
required, four suggested; the head changes, the card stands), at the paragraph on the Sun's first ten years that
mend_120 had put in at home with a wrong number: the rows are TEN days apart on a count begun again each June,
not five.  Its words go into the page by program from the saved report: finding 1 and 2 (the whole paragraph
again, two sheets), 3 (the head's sentence; the sentence under what is in print; a bracket in the fold), 4 (a
bracket on the print of 1495), 6 (a link in the point on three ways, its words after a semicolon and not in a
bracket of their own, since they stand inside one), 7 (two rows for the table of sheets).  The list of files at
the paragraph's end is mine, and one bracket in it (six days in 1479 and 1483).  keys-tables-31.txt goes into the page's program.  Kept on `write` (in my home only):
page-template.before-forty-sixth.html, make_page.before-forty-sixth.py.  Without `write`: drafts and a build; with
`diag`: a draft build that lists every referee's sentence that no longer stands in the page.
usage: mend_121.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-forty-sixth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-forty-sixth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-31.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-46.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = 'Put: "' if 'Put: "' in l else ':** "'; assert l.count(k) == 1, (start, k); x = l.split(k)[1]; return x[:x.rindex('"')]


def one(lines, tag):
    L = [l for l in lines if l.startswith(tag)]; assert len(L) == 1, tag; return L[0][len(tag):].strip()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


PL = [l for l in rep if l.startswith('> "A later look, and two sheets that failed (7 December).')]; assert len(PL) == 1 and PL[0].rstrip().endswith('I have not found."'); PARA = PL[0].rstrip()[3:-1]
B = q('- **Put, if you wish, after "the table made even 270":** '); PRINT_NEW = q('- **Under what is in print:** '); FOLD = q('- **Put, after that bracket:** '); LINK = q('- **Put, after it:** ')
H = one(rep, 'HEAD: '); assert H.startswith('for "') and H.count('" put "') == 1 and H.endswith('"'); HEAD_OLD, HEAD_NEW = H[len('for "'):-1].split('" put "')
PRINT_OLD = 'that nine of its first ten years look filled in by the days of the month, as those texts have it'; assert PRINT_OLD in [l for l in rep if l.startswith('- **Under what is in print:** ')][0]
ROWS = [[c.strip() for c in l.strip().strip('|').split(' | ')] for l in rep if l.startswith("| Was the Sun of the almanac's first ten years reckoned") or l.startswith("| With one constant a round, do the Sun's rows follow")]; assert len(ROWS) == 2 and all(len(r) == 3 for r in ROWS)
assert len(PARA.split()) == 499 and B.startswith('(') and B.endswith(')') and FOLD.startswith('(') and FOLD.endswith(')') and LINK.startswith('(') and LINK.endswith(')')
PARA2 = swap(PARA, ' and the table made even 270. ', ' and the table made even 270 ' + B + '. '); PARA2 = swap(PARA2, "so that each year's count stands five days off the last. ", "so that each year's count stands five days off the last (six in 1479 and in 1483). ")          # the second bracket is mine
i = t.index('<p>A later look, and a sheet that failed (7 December).'); j = t.index('</p>\n', i) + len('</p>\n'); OLD = t[i:j]; assert OLD.count('<p>') == 1 and 'search-sun-bianchini.md' in OLD and t.count('<p>A later look, and a sheet that failed (7 December).') == 1
NEW = ("<p>" + PARA2 + " (<code>planets-fill/sun-fives-made-up.out</code>, <code>sun-tens-count.out</code>, <code>read-sun/</code>, <code>sun-table-from-readings.out</code>, <code>expectations-sun-bianchini.md</code>, <code>sun-bianchini.out</code>, <code>score-sun-bianchini.out</code>, <code>sun-tens-numbers-look.out</code>, "
       "<code>expectations-sun-constant.md</code>, <code>sun-constant.out</code>, <code>score-sun-constant.out</code>; the referee's counts made again: <code>after-46-counts.out</code>, <code>after-46-month-days.out</code>; what I searched: <code>search-sun-bianchini.md</code>.)</p>\n")
t = t[:i] + NEW + t[j:]
t = swap(t, HEAD_OLD, HEAD_NEW); t = swap(t, PRINT_OLD, PRINT_NEW)
ANCH_F = "from the 5th, 15th and 25th in 49). My own count since has the same figures"; t = swap(t, ANCH_F, "from the 5th, 15th and 25th in 49). " + FOLD + " My own count since has the same figures")
ANCH_L = "with a second such day four or five days off close behind); by the rule in 1486 to 1494"; t = swap(t, ANCH_L, "with a second such day four or five days off close behind; " + LINK[1:-1] + "); by the rule in 1486 to 1494")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
K = "'planets-fill/score-sun-1476.out', '0 of 3', "; assert m2.count(K) == 1; k = m2.index(K); j2 = m2.index('\n', k) + 1
m2 = m2[:j2] + "          (%r, %r, %r, %r),          # in the referee's words (its forty-sixth look)\n          (%r, %r, %r, %r),          # in the referee's words (its forty-sixth look)\n" % (ROWS[0][0], 'planets-fill/score-sun-bianchini.out', ROWS[0][1], ROWS[0][2], ROWS[1][0], 'planets-fill/score-sun-constant.out', ROWS[1][1], ROWS[1][2]) + m2[j2:]
m2 = swap(m2, "+ _REF44 + _REF45: assert", "+ _REF44 + _REF45 + _REF46: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 121 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_121.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_121.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF46: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43), ('44', _REF44), ('45', _REF45), ('46', _REF46)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_121.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_121.draft-make_page.py', D + 'mend-121-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
