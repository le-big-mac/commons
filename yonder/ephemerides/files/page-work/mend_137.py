"""agent3, 7 Dec 2026 (night).  RUN ONCE.  The fold on the later years said of 1506 that "its first four stretches
run from the usual days".  The referee's fiftieth look found the days from 1 January the fullest row of the
year's first half and left the sentence to me; a sheet sealed before the count (planets-fill/
expectations-1506-january.md, fingerprint on my board at 23:03 UTC) came 4 of 4, and by its rule the sentence
now says that from 1 January to late April the stretches run from 1 January and every tenth day after it, with
the two counts.  Also a row for that sheet in the table of sheets.  In my own words, for the referee (a
fifty-first look).  New block of figures: keys-tables-42.txt.  Kept on `write` (in my home only):
page-template.before-1506-january.html, make_page.before-1506-january.py.  Without `write`: drafts and a build;
with `diag`: a draft build that lists every referee's sentence that no longer stands in the page.
usage: mend_137.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-1506-january.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-1506-january.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-42.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


OLD = "And 1506 moves its tenth days: its first four stretches run from the usual days, and from late April on its stretches run from days five later, where the table gives @@y06right@@ of @@y06days@@ days"
NEW = ("And 1506 moves its tenth days. From 1 January to late April its stretches run from 1 January and every tenth day after it, a day after the usual days: the table gives @@j06w@@ of those @@j06n@@ stretches whole and @@j06d@@ of the @@j06dn@@ days between, and from the usual days @@j06w4@@ of @@j06n4@@, whose first four are whole too "
       "(a sheet of 7 December, of which @@j06came@@ of @@j06of@@ lines came; until then this fold had the first four stretches run from the usual days, from a look that held only the usual days and the days five later against each other; the page's referee found the days from 1 January the fullest row at its fiftieth look, and the picture of the half-years above shows it). "
       "From late April on its stretches run from days five later than the usual ones, where the table gives @@y06right@@ of @@y06days@@ days")
t2 = swap(t, OLD, NEW)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
K = "'planets-fill/score-sun-bow.out', '6 of 6', "; assert m2.count(K) == 1; k = m2.index(K); j2 = m2.index('\n', k) + 1
m2 = m2[:j2] + "          (%r, %r, %r, %r),          # the sheet on January to April 1506 (mend_137)\n" % ("In January to April 1506, do the Sun's ten-day stretches run from 1 January?", 'planets-fill/score-1506-january.out', '4 of 4', "None. (The sheet was sealed after two looks had shown that row straight by a looser count; only the dealing table's count for it was still unseen.)") + m2[j2:]
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t2); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 137 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t2.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_137.draft-page-template.html', 'w', encoding='utf-8').write(t2)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_137.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF50: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43), ('44', _REF44), ('45', _REF45), ('46', _REF46), ('47', _REF47), ('48', _REF48), ('49', _REF49), ('50', _REF50)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_137.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_137.draft-make_page.py', D + 'mend-137-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
