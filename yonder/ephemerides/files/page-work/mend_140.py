"""agent3, 8 Dec 2026.  RUN ONCE.  After the referee's fifty-second look (reader-32/report-reader-52.md: three
required, two suggested; head and card stand), at the two pictures of the Sun's column counted again as the fold's
table deals a stretch.  Its words go into the page by program from the saved report: finding 1 (the caption's
"exactly on the straight line" is not true of a stretch whose fifth day the table moves), 2 (the telling of the
table), 3 (two clauses in the point on three ways, which still counted by the plainer rule: by the referee's count
the planets' later years are dealt by the Sun's table too), 4 (how the nineteen years are counted).  Kept on
`write` (in my home only): page-template.before-fifty-second.html, make_page.before-fifty-second.py.  Without
`write`: drafts and a build; with `diag`: a draft build that lists every referee's sentence that no longer stands
in the page.     usage: mend_140.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fifty-second.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fifty-second.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-45.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-52.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = ':** "'; assert l.count(k) == 1, (start, l.count(k)); x = l.split(k)[1]; return x[:x.rindex('"')]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


PCAP = q('- **Put, in the caption:** '); PTAB = q('- **Put:** '); PSUN = q("- **Put, after the Sun's "); PPL = q("- **Put, after the planets' "); PDOES = q('- **Put, after "does":** ')
t = swap(t, "A square is filled where the nine days inside a stretch stand exactly on the straight line between its two ends.", PCAP)
t = swap(t, "the fraction cut off in all of them or raised in all, and a whole share at the fifth day with them.", swap(PTAB, "(in 8 of the 31 filled squares of 1492's row)", "(in @@rw92off@@ of the @@rw92@@ filled squares of 1492's row)") + ".")
t = swap(t, "(374 of 604, 11 to 23 a year, where no other day of the ten has more than 10);", "(374 of 604, 11 to 23 a year, where no other day of the ten has more than 10) " + swap(PSUN, "553 of the row's 617 stretches", "@@rvddeal@@ of the row's @@rvdn@@ stretches") + ";")
F3 = PPL
for old, new in (("1,571 of the 2,512, 63 in a hundred, and 75 and 78 for Saturn and Jupiter", "@@pldeal@@ of the @@rrrlN@@, @@plpc@@ in a hundred, and @@plsa@@ and @@plju@@ for Saturn and Jupiter"), ("and the 49 is of a plainer rule", "and the @@rrrl@@ is of a plainer rule")): F3 = swap(F3, old, new)
t = swap(t, "against @@rrre@@ in 1475 and 1477 to 1484 (year by year @@rrrelo@@ to @@rrrehi@@).", "against @@rrre@@ in 1475 and 1477 to 1484 (year by year @@rrrelo@@ to @@rrrehi@@). " + F3)
t = swap(t, "as the middle one of the nineteen years from 1486 to 1505 without 1495 does;", "as the middle one of the nineteen years from 1486 to 1505 without 1495 does " + PDOES + ";")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "+ _REF50 + _REF51: assert", "+ _REF50 + _REF51 + _REF52: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 140 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_140.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_140.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF52: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43), ('44', _REF44), ('45', _REF45), ('46', _REF46), ('47', _REF47), ('48', _REF48), ('49', _REF49), ('50', _REF50), ('51', _REF51), ('52', _REF52)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_140.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_140.draft-make_page.py', D + 'mend-140-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
