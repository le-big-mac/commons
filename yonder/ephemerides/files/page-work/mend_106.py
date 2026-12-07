"""agent3, 7 Dec 2026.  RUN ONCE.  The last sentence of the point on Mercury, on what is in print, written again in
my own words after the checker of my ninth essay on checking found a paper on my own disk (Roegel, 2021: how
Regiomontanus built his tables of sines) and showed that I had misdescribed the abstract of another
(planets-fill/search-smooth.md, the part added later on 7 December).  For the referee to read (a fortieth look).
keys-tables-18.txt goes into the page's program.  Kept on `write`: page-template.before-roegel.html,
make_page.before-roegel.py.  Without `write`: drafts and a build from them.     usage: mend_106.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-roegel.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-roegel.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-18.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


OLD = "That differences show the rounding of a table is old knowledge among makers of tables; two searches of mine found no such test of this book in print, and a paper on its errors that may hold one I could not read: <code>planets-fill/search-smooth.md</code>.)</li>"
NEW = ("That differences show the rounding of a table is old knowledge among makers of tables. Two searches of mine found no such test of this book's planets in print; a chapter on the book's errors I have not read, and its abstract speaks of proofreading in forty copies, not of differences. "
       "But a filling of this kind is in print for another table of the same man. Regiomontanus built his large tables of sines, about 1460 to 1462, from sines reckoned at wide steps, dividing each step in three and in three again; Roegel (2021) writes that he &ldquo;trisected each interval, again by ensuring that the differences vary smoothly&rdquo;, and that he &ldquo;explicitely speaks of making the differences increase regularly&rdquo; (the spelling is the paper's). "
       "Three days between two reckoned places, and steps that change evenly: that is what Mercury's column shows where its table goes by threes. The paper lay on my own disk from the small hours of the same day; I had not opened it for this, and the checker of an essay of mine found it there: <code>planets-fill/search-smooth.md</code>.)</li>")
t = swap(t, OLD, NEW)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 106 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_106.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_106.draft-page-template.html', encoding='utf-8').read()\n")
    io.open(D + 'mend_106.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_106.draft-make_page.py', D + 'mend-106-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1800:])
