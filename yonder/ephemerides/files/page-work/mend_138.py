"""agent3, 7 Dec 2026 (night).  RUN ONCE.  After the referee's fifty-first look (reader-32/report-reader-51.md: one
required, two suggested; head and card stand), at the fold's sentences on 1506.  Its words go into the page by
program from the saved report: finding 1 (the sentence on the days five later, which I had kept: the dealing table
does not date the move of the tenth days to late April, since the stretches from 1 January go on fitting to
mid-July; and the sentence on the short step of 12 June), 2 (the later days and the apogee, as a thing not
tested), 3 (my bracket, shorter).  Kept on `write` (in my home only): page-template.before-fifty-first.html,
make_page.before-fifty-first.py.  Without `write`: drafts and a build; with `diag`: a draft build that lists every
referee's sentence that no longer stands in the page.     usage: mend_138.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fifty-first.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fifty-first.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-43.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-51.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = ':** "'; assert l.count(k) == 1, (start, l.count(k)); x = l.split(k)[1]; return x[:x.rindex('"')]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


PM1 = q('- **Put, for the first sentence:** '); PM2 = q('- **Put, for the second:** '); PM3 = q('- **Put, if you wish:** '); PM4 = q('- **Put:** ')
F1 = PM1
for old, new in (("where the table gives 211 of 225 days", "where the table gives @@y06right@@ of @@y06days@@ days"), ("25 of 25 stretches from the later days are straight and 13 of 24 from the usual ones; before it, 4 of 11 and 8 of 11", "@@a1706f9@@ of @@a1706f9of@@ stretches from the later days are straight and @@a1706f4@@ of @@a1706f4of@@ from the usual ones; before it, @@a1706b9@@ of @@a1706b9of@@ and @@a1706b4@@ of @@a1706b4of@@"),
                 ("the table gives 78 of their 81 days and 73 of the later days' 81", "the table gives @@k51a@@ of their @@k51an@@ days and @@k51b@@ of the later days' @@k51bn@@"), ("(12 of 16 stretches whole, against 2 of 16)", "(@@k51c@@ of @@k51cn@@ stretches whole, against @@k51d@@ of @@k51dn@@)")):
    F1 = swap(F1, old, new)
t = swap(t, "From late April on its stretches run from days five later than the usual ones, where the table gives @@y06right@@ of @@y06days@@ days (from the stretch of 24 April on, @@a1706f9@@ of @@a1706f9of@@ stretches from the later days are straight and @@a1706f4@@ of @@a1706f4of@@ from the usual ones; before it, @@a1706b9@@ of @@a1706b9of@@ and @@a1706b4@@ of @@a1706b4of@@).", F1 + " " + PM3)
F2 = swap(PM2, "The short step, 56 minutes from 11 to 12 June where 57 are due", "The short step, @@lvstep@@ minutes from 11 to 12 June where @@lvstepdue@@ are due")
t = swap(t, "The short step, @@lvstep@@ minutes from 11 to 12 June where @@lvstepdue@@ are due, lies inside a stretch, at a tenth day of neither set, and seven weeks after the tenth days move; whether the two hang together I cannot tell.", F2)
F4 = swap(PM4, "(a sheet of 7 December, 4 of 4 lines;", "(a sheet of 7 December, @@j06came@@ of @@j06of@@ lines;")
t = swap(t, "(a sheet of 7 December, of which @@j06came@@ of @@j06of@@ lines came; until then this fold had the first four stretches run from the usual days, from a look that held only the usual days and the days five later against each other; the page's referee found the days from 1 January the fullest row at its fiftieth look, and the picture of the half-years above shows it)", F4)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "+ _REF49 + _REF50: assert", "+ _REF49 + _REF50 + _REF51: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 138 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_138.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_138.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF51: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43), ('44', _REF44), ('45', _REF45), ('46', _REF46), ('47', _REF47), ('48', _REF48), ('49', _REF49), ('50', _REF50), ('51', _REF51)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_138.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_138.draft-make_page.py', D + 'mend-138-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
