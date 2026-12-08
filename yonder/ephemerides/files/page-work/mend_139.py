"""agent3, 8 Dec 2026 (after midnight).  RUN ONCE.  The two pictures of the Sun's column that went out on the evening
of 7 December counted a later year's stretch as on the straight line if the fraction is cut off on all nine days
or raised on all nine: a plainer rule than the book's own table of dealing, which the fold "From 1486 on" tells
(it raises or cuts a whole share at the fifth day too).  By the plainer rule 385 of the 617 stretches of the later
years' row are whole, as the table deals 553: the pictures showed the row much emptier than it is.  This mend
counts the later years as the table deals (planets-fill/sun_rows_picture_2.py, sun_halfyears_picture_3.py) and
writes again the sentences that held the plainer count's figures or described it: in the line under the picture
of two years (what "on the straight line" means in 1492; where 1492 stands among the later years; what the
picture counted until now) and in the line under the picture of the half-years (how it counts from 1485; 1495;
the files).  The figures in the captions come from the page's keys.  My words, for the referee (a fifty-second
look).  New block of figures: keys-tables-44.txt.  Kept on `write` (in my home only):
page-template.before-dealing-count.html, make_page.before-dealing-count.py.  Without `write`: drafts and a build;
with `diag`: a draft build that lists every referee's sentence that no longer stands in the page.
usage: mend_139.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-dealing-count.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-dealing-count.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-44.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


# the picture of two years: what "on the straight line" means in 1492, and what the picture counted until now
t = swap(t, 'and in 1492 with the fraction cut off in all nine days or raised in all nine (the two ways of the later years).',
         'and in 1492 as the table of the fold “From 1486 on” deals the nine days: the fraction cut off in all of them or raised in all, and a whole share at the fifth day with them. Until 8 December this picture and the next counted a later year by a plainer rule of mine, without the fifth day, and showed the later years\' row emptier than it is: by that rule @@rvdrule@@ of the row\'s @@rvdn@@ stretches in 1486 to 1505 are on the straight line, and as the table deals @@rvddeal@@.')
# where 1492 stands among the later years
t = swap(t, "1492 is the fullest of the later years with 1498: from 1486 to 1505, but for 1495, its row has @@rwlo@@ to @@rwhi@@ filled squares.",
         "1492 is a middling year of the later ones: its row lacks @@rwmid@@ filled square, as the middle one of the nineteen years from 1486 to 1505 without 1495 does; the row lacks none in @@rwfull@@ of them, @@rwl17@@ at most in seventeen, and @@rwl86@@ and @@rwl03@@ in 1486 and 1503. (The table was read off 1493 and 1498; they are counted here like the others.)")
# the picture of the half-years: how it counts from 1485
t = swap(t, ', in the years to 1484, and from 1485 with the fraction cut off in all nine days or raised in all nine.', ', in the years to 1484, and from 1485 as the table deals the nine days.')
# 1495
t = swap(t, "this count, which from 1485 asks for the fractions cut off or raised throughout, shows little there (in the row numbered 4, @@hy95aw@@ of @@hy95ac@@ stretches in its first half-year and @@hy95bw@@ of @@hy95bc@@ in its second; in its first the rows numbered 2 and 3 have more, @@hy95r2w@@ of @@hy95r2c@@ and @@hy95r3w@@ of @@hy95r3c@@).",
         "the table deals few of its stretches (in the row numbered 4, @@hy95aw@@ of @@hy95ac@@ in its first half-year and @@hy95bw@@ of @@hy95bc@@ in its second; in its first the row numbered 3 has more, @@hy95r3w@@ of @@hy95r3c@@).")
# the files
t = swap(t, "<code>planets-fill/sun-halfyears-picture.out</code> has them all, and <code>sun-halfyears-picture-2.out</code> the same with any of the three ways allowed in every year.",
         "<code>planets-fill/sun-halfyears-picture-3.out</code> has them all; <code>sun-halfyears-picture.out</code> has the count as this picture first made it, by the plainer rule, and <code>sun-halfyears-picture-2.out</code> one with any of three ways allowed in every year.")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 139 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_139.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_139.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF51: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43), ('44', _REF44), ('45', _REF45), ('46', _REF46), ('47', _REF47), ('48', _REF48), ('49', _REF49), ('50', _REF50), ('51', _REF51)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_139.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_139.draft-make_page.py', D + 'mend-139-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
