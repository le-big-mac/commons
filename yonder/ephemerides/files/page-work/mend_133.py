"""agent3, 7 Dec 2026 (night).  RUN ONCE.  After the referee's forty-ninth look (reader-32/report-reader-49.md: three
required, two suggested; head and card stand), at the picture in the part on whose tables.  Its words go into the
page by program from the saved report: finding 1 (where the counts behind every column are), 2 ("a day off", with
its two figures, which my recount has the same), 3 ("the bluest squares lie along row 0, plainly for Saturn and
Jupiter and more faintly for Mars and Venus"; ", a pale blue"), 4 (Venus's round of June 1474), 5 (for Venus the
year in which the round begins).  Kept on `write` (in my home only): page-template.before-forty-ninth.html,
make_page.before-forty-ninth.py.  Without `write`: drafts and a build; with `diag`: a draft build that lists every
referee's sentence that no longer stands in the page.     usage: mend_133.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-forty-ninth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-forty-ninth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-38.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-49.md', encoding='utf-8').read().split('\n')


def q(start, n=0):
    L = [l for l in rep if l.startswith(start)]; assert len(L) > n, (len(L), start); l = L[n].rstrip(); k = ':** "'; assert l.count(k) == 1, (start, l.count(k)); x = l.split(k)[1]; return x[:x.rindex('"')]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


PFILE = q('- **Put:** "', 0); POFF = q('- **Put:** "', 1); PBLUE = q('- **Put:** "', 2); PVEN = q('- **Put:** "', 3); PPALE = q('- **And in the line under, after "every row 10":** '); PBR = q('- **Put, in the bracket:** ')
# finding 1: where the counts are (the two file names in the page's code letters)
F1 = swap(swap(PFILE, 'planets-fill/tables-days-picture-2.json', '<code>planets-fill/tables-days-picture-2.json</code>'), 'tables-days-picture.out.', '<code>tables-days-picture.out</code>.')
t = swap(t, "The counts behind every column are in <code>planets-fill/tables-days-picture.out</code>, and the days of each piece in <code>tables-days-picture-2.json</code>.</p>", F1 + "</p>")
# finding 2: a day off, with its figures as the page's keys
F2 = swap(POFF, "(13 to 15 in a hundred over a planet's pieces, where two days off have 6 to 9)", "(@@tdo1lo@@ to @@tdo1hi@@ in a hundred over a planet's pieces, where two days off have @@tdo2lo@@ to @@tdo2hi@@)")
t = swap(t, "The rows next to row 0 are shaded too: a stretch that begins a day or two off is often evenly filled as well.", F2)
# finding 3: the bluest squares; a pale blue
t = swap(t, "The blue squares lie along row 0: of the @@tdshow@@ pieces", PBLUE + ": of the @@tdshow@@ pieces")
t = swap(t, "an even spread would give every row 10. Where the tables' day has the most", "an even spread would give every row 10" + PPALE + ". Where the tables' day has the most")
# finding 4: Venus's round of June 1474 (my clause on the short pieces stays after it)
t = swap(t, "Venus's round begun in 1474 is not drawn: no year of the book reckons its beginning; nor are @@tdshort@@ pieces", PVEN + "; nor are @@tdshort@@ pieces")
# finding 5: for Venus, which year
t = swap(t, "(this is told further down)", PBR)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "+ _REF47 + _REF48: assert", "+ _REF47 + _REF48 + _REF49: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 133 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_133.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_133.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF49: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43), ('44', _REF44), ('45', _REF45), ('46', _REF46), ('47', _REF47), ('48', _REF48), ('49', _REF49)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_133.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_133.draft-make_page.py', D + 'mend-133-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
