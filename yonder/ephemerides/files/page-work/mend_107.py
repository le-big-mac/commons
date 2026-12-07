"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's fortieth look (reader-32/report-reader-40.md: one required,
two suggested; head and card stand), at the sentences on what is in print at the end of the point on Mercury.  Its
words go into the page by program from the saved report: finding 1 (the sentence that set Mercury's column beside
the tables of sines said more than the column shows), finding 2 (the first quotation rests on a book I have not
read), finding 3 (the same paper's belief about the last step of those tables: a straight filling).  The page's
program holds the built page against these sentences (keys-tables-19.txt).  Kept on `write`:
page-template.before-fortieth.html, make_page.before-fortieth.py.  Without `write`: drafts and a build from them;
with `diag`: a draft build that lists every referee's sentence of an earlier look that no longer stands in the page.
usage: mend_107.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fortieth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fortieth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-19.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-40.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = 'Put: "' if 'Put: "' in l else ':** "'; assert l.count(k) == 1, (start, k); x = l.split(k)[1].rstrip('.'); assert x.endswith('"'), x[-30:]; return x[:-1]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


O1 = q('- **Put:** "Steps that change evenly are what Mercury'); O2 = q('- **Put, after "(the spelling is the paper\'s)":** '); O3 = q('- **Put, after the sentence with the two quotations:** ')
assert O1.endswith('added to the day before.') and O2.startswith('; the first he gives after') and not O2.endswith('.') and O3.startswith('For the last step') and O3.endswith("as in this book's Sun.")
t = swap(t, "Three days between two reckoned places, and steps that change evenly: that is what Mercury's column shows where its table goes by threes.", O1)
t = swap(t, "(the spelling is the paper's). ", "(the spelling is the paper's" + O2 + "). " + O3 + " ")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36 + _REF37 + _REF38 + _REF39: assert", "for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36 + _REF37 + _REF38 + _REF39 + _REF40: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 107 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_107.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_107.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36 + _REF37 + _REF38 + _REF39 + _REF40: assert"); j = md.index('\n', i)
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_107.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_107.draft-make_page.py', D + 'mend-107-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-1800:])
