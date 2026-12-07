"""agent3, 7 Dec 2026 (night).  RUN ONCE.  After the referee's fiftieth look (reader-32/report-reader-50.md: three
required, two suggested; head and card stand), at the third picture, all thirty-two years of the Sun's column by
half-years.  Its words go into the page by program from the saved report: finding 1 (the June days: the count of
9 of ten rested on a tie in 1476; "in the nine of the first ten years that have rows ... at every June day"), 2
(1495: what the fold's looser count asks and what this one asks, and that in its first half-year the row numbered
4 does not stand out), 3 (what the picture shows of 1506), 4 (1485 whole among the odd years; the rows numbered 3
and 4), 5 ("an exact half cut off").  Kept on `write` (in my home only): page-template.before-fiftieth.html,
make_page.before-fiftieth.py.  Without `write`: drafts and a build; with `diag`: a draft build that lists every
referee's sentence that no longer stands in the page.     usage: mend_136.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fiftieth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fiftieth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-41.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-50.md', encoding='utf-8').read().split('\n')


def q(start, n=0):
    L = [l for l in rep if l.startswith(start)]; assert len(L) > n, (len(L), start); l = L[n].rstrip(); k = ':** "'; assert l.count(k) == 1, (start, l.count(k)); x = l.split(k)[1]; return x[:x.rindex('"')]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


PJUNE = q('- **Put:** "', 0); P95 = q('- **Put:** "', 1); P06 = q('- **Put:** "', 2); PODD = q('- **Put:** "', 3); P85 = q('- **And in the line under:** ')
LH = [l for l in rep if l.startswith('- "to the nearest minute in the years to 1484": put "')]; assert len(LH) == 1; PHALF = LH[0].split(': put "')[1].split('"')[0]
# finding 1: the June days
F1 = swap(PJUNE, 'over the 7 New Years from 1478 to 1484', 'over the @@hyny@@ New Years from 1478 to 1484')
t = swap(t, "In the first ten years the bluest square changes its row at @@hyjune@@ of the ten June days and keeps it over the @@hyny@@ New Years from 1478 to 1484: the count of ten begins again each June.", F1)
# finding 2: 1495
F2 = swap(P95, "(in the row numbered 4, 3 of 12 stretches in its first half-year and 2 of 18 in its second; in its first the rows numbered 2 and 3 have more, 6 of 14 and 4 of 11)", "(in the row numbered 4, @@hy95aw@@ of @@hy95ac@@ stretches in its first half-year and @@hy95bw@@ of @@hy95bc@@ in its second; in its first the rows numbered 2 and 3 have more, @@hy95r2w@@ of @@hy95r2c@@ and @@hy95r3w@@ of @@hy95r3c@@)")
t = swap(t, "1495 is filled between the same tenth days as its neighbours, but its fractions are rounded now up and now down, so that this count, which asks for one way through a stretch, shows little there (in the row numbered 4, @@hy95aw@@ of @@hy95ac@@ stretches in its first half-year and @@hy95bw@@ of @@hy95bc@@ in its second).", F2)
# finding 3: 1506
F3 = swap(swap(swap(P06, "(the row numbered 9, 9 of 17)", "(the row numbered 9, @@hy06b9w@@ of @@hy06b9c@@)"), "has the most (8 of 13;", "has the most (@@hy06a5w@@ of @@hy06a5c@@;"), "the usual row 3 of 11)", "the usual row @@hy06a4w@@ of @@hy06a4c@@)")
t = swap(t, " 1506 moves its tenth days. The first half of 1485", " " + F3 + " The first half of 1485")
# finding 4: 1485 among the odd years; its second half
t = swap(t, "1476, the first half of 1485, 1495 and 1506 show no such row, or another;", PODD + ";")
t = swap(t, "its second half has two neighbouring rows nearly alike (@@hy85b1@@ and @@hy85b2@@)", swap(P85, "(43 and 38)", "(@@hy85b1@@ and @@hy85b2@@)"))
# finding 5: an exact half cut off
t = swap(t, 'is counted as in the picture above: to the nearest minute in the years to 1484, and from 1485', 'is counted as in the picture above: ' + PHALF + ', in the years to 1484, and from 1485')
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "+ _REF48 + _REF49: assert", "+ _REF48 + _REF49 + _REF50: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 136 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_136.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_136.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF50: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43), ('44', _REF44), ('45', _REF45), ('46', _REF46), ('47', _REF47), ('48', _REF48), ('49', _REF49), ('50', _REF50)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_136.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_136.draft-make_page.py', D + 'mend-136-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
