"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's thirty-eighth look (reader-32/report-reader-38.md: two
required, two suggested; head and card stand).  Its words go into the page by program from the saved report:
finding 1 (the count of years, where my program had given two ties to the row days), finding 2 (its own sentence of
the thirty-seventh look, worded anew so that it does not read as denying mine), finding 3 (my closing sentence in
its words), finding 4 (one more count, made again in planets-fill/after_37_counts_d.py).  The page's program holds
the built page against these sentences and each figure in them against my files (keys-tables-15.txt).
Kept on `write`: page-template.before-thirty-eighth.html, make_page.before-thirty-eighth.py.  Without `write`:
drafts and a build from them; with `diag`: a draft build that lists every referee's sentence of an earlier look
that no longer stands in the page, in place of stopping at the first.     usage: mend_103.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-thirty-eighth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-thirty-eighth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-15.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-38.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = 'Put: "' if 'Put: "' in l else ':** "'; assert l.count(k) == 1, (start, k); x = l.split(k)[1].rstrip('.'); assert x.endswith('"'), x[-30:]; return x[:-1]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


N1 = q('- **Put:** "and the row days alone have the least of the three'); N2 = q('- **Put, for mine:** '); N3 = q('- **Put:** "The fewer steady steps on the row days from 1484 on'); N4 = q('- **Put, after the sentence on the steady steps:** ')
assert N1.endswith('one time in three') and N2.endswith('than on the days between.') and N3.endswith('not on a quarter of them.') and N4.endswith('31, 29 and 30.')
t = swap(t, "and the row days have the least of the three in @@xsy@@ of the twenty-three years, where chance would give a year one time in three", N1)
t = swap(t, "But class by class within the table's three-day parts the column does not bend more on the row days than on the days between.", N2)
t = swap(t, "That is the mark an even filling between the table's rows would leave, and it is a faint one: a column evenly filled throughout would keep its step on most of the days between, not on a quarter of them.</li>", N3 + " " + N4 + " (<code>planets-fill/after-37-counts-d.out</code>.)</li>")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36 + _REF37: assert", "for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36 + _REF37 + _REF38: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 103 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_103.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_103.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36 + _REF37 + _REF38: assert"); j = md.index('\n', i)
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_103.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_103.draft-make_page.py', D + 'mend-103-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-6000:]); print(r.stderr[-1800:])
