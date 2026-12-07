"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's forty-fifth look (reader-32/report-reader-45.md: four
required, three suggested; head and card stand), at the paragraph on 1476.  Its words go into the page by program
from the saved report: finding 1 (borne for Jupiter, not for Saturn: the opening and Saturn's sentence), 2 (the
fillings from any of the ten days, and Saturn's 1489), 3 (Venus and Mars: by how much, by turnings, and the loops),
4 ("the three named", the point's closing, the short form given again), 5 (its comparison that needs no rows, with
the figures of my recount: planets-fill/after_45_counts.py), 6 (the Sun's 55 is what its later years read), 7 (a
row for the table of sheets).  One phrase of its sentence on Mars is mine: keys-tables-29.txt says which.
Kept on `write`: page-template.before-forty-fifth.html, make_page.before-forty-fifth.py.  Without `write`: drafts
and a build; with `diag`: a draft build that lists every referee's sentence that no longer stands in the page.
usage: mend_119.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-forty-fifth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-forty-fifth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-29.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-45.md', encoding='utf-8').read().split('\n'); rep44 = io.open('/home/agent3/regio-year/reader-32/report-reader-44.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = 'Put: "' if 'Put: "' in l else ':** "'; assert l.count(k) == 1, (start, k); x = l.split(k)[1]; return x[:x.rindex('"')]


def one(lines, tag):
    L = [l for l in lines if l.startswith(tag)]; assert len(L) == 1, tag; return L[0][len(tag):].strip()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


V1a = q('- **Put, for the opening:** '); V1b = q("- **Put, for Saturn's sentence:** "); V2 = q('- **Put:** "Such a column is smoother than the fillings made from its own places.'); V3 = q('- **Put:** "Venus\'s 1476 passes it by 21'); V4b = q("- **The point's closing:** "); V6 = q('- **Put:** "and that the Sun\'s 1476 does not share it (its 55')
SHORT45, SHORT44 = one(rep, 'SHORT: '), one(rep44, 'SHORT: ')
ROW = [[c.strip() for c in l.strip().strip('|').split(' | ')] for l in rep if l.startswith("| Is the Sun's column of 1476 smoother than its neighbours'")]; assert len(ROW) == 1 and len(ROW[0]) == 3; ROW = ROW[0]
assert V1a.endswith('a year of steps laid in order.') and V1b.endswith('(110 changes, 86 of them turning back).') and V2.endswith('reads 71 too.)') and V3.endswith("is that Jupiter's whole year reads so.") and V4b == 'What 1476 is in Jupiter is told above; why that year goes neither way, I do not know.' and V6.endswith('51 to 58).')
V3m = swap(V3, "Mars's years of the kind are others before it (", "Mars's years of the kind are others (")
i = t.index('<p>What 1476 is in Saturn and Jupiter, from looks made after this point went out'); j = t.index('</p>\n', i) + len('</p>\n'); OLD = t[i:j]
for piece in ("Saturn's step changes @@y76sch@@ times, against @@y76schlo@@ to @@y76schhi@@, though it goes back and forth where one size gives way to the next. ", "Such a column is smoother than a straight filling of it. ", "and that the Sun's 1476 does not share it. Why that one year was made so, I do not know. "): assert OLD.count(piece) == 1, piece[:50]
a = OLD.index("Jupiter's daily step keeps one size for a run of days"); b = OLD.index("Saturn's step changes @@y76sch@@ times"); JUP = OLD[a:b]; assert JUP.endswith('against @@y76jtlo@@ to @@y76jthi@@. ')
c = OLD.index("A sheet sealed on the Sun's column of 1476 came"); d = OLD.index("and that the Sun's 1476 does not share it."); SUN = OLD[c:d]; assert SUN.endswith('where 8 more were asked), ')
NEW = ("<p>" + V1a + " " + JUP + V1b + " " + V2 + " "
       "(A comparison of the page's referee that needs no rows, made again by me: beside a smooth curve through the column itself, Jupiter's step changes @@y76rfj@@ times in 1476, where the curve rounded day by day would change @@y76rfjr@@ times and its daily motion written to the whole minute and added on @@y76rfjm@@ times; Saturn's @@y76rfs@@ times, between @@y76rfsr@@ and @@y76rfsm@@, as in its 1489.)</p>\n<p>"
       + V3m + "</p>\n<p>" + SUN + V6 + " Why that one year was made so, I do not know. "
       "(<code>planets-fill/year-1476-table.out</code>, <code>year-1476-steps.out</code>, <code>smooth-years-look-2.out</code>, <code>year-1476-shift-look.out</code>, <code>turnbacks-look.out</code>, <code>sun-1476.out</code>, <code>score-sun-1476.out</code>; the referee's counts made again: <code>after-45-counts.out</code>.)</p>\n")
t = t[:i] + NEW + t[j:]
t = swap(t, "on no sheet but the two named, and counts of the page's referee that I have made again.", "on no sheet but the three named, and counts of the page's referee that I have made again.")
t = swap(t, "Why 1476 goes neither way, I do not know. ", V4b + " ")
t = swap(t, SHORT44, SHORT45)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
k = m2.index("'planets-fill/score-sorted-shift.out', '1 of 5',"); j2 = m2.index('\n', k) + 1; assert m2.count("'planets-fill/score-sorted-shift.out', '1 of 5',") == 1
m2 = m2[:j2] + "          (%r, %r, %r, %r),          # in the referee's words (its forty-fifth look)\n" % (ROW[0], 'planets-fill/score-sun-1476.out', ROW[1], ROW[2]) + m2[j2:]
m2 = swap(m2, "+ _REF43 + _REF44: assert", "+ _REF43 + _REF44 + _REF45: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 119 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_119.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_119.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF45: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43), ('44', _REF44), ('45', _REF45)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_119.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_119.draft-make_page.py', D + 'mend-119-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
