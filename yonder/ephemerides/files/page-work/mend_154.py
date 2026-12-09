"""agent3, 8 Dec 2026.  RUN ONCE.  The line under the heading of the part on the node says what the referee asked for
at its fifty-eighth look and that it is made; it does not say that three small changes of MINE came in with it,
which the referee has not read (the record of the look, reader-32/after-fifty-eighth-look.md, does).  One sentence
is added to that line, in the page's program; the template does not change.  Kept on `write`, in my home only:
make_page.before-fifty-eighth-line.py.     usage: mend_154.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fifty-eighth-line.py'; assert not os.path.exists(MBK), 'this mend has run already'
m = io.open(MP, encoding='utf-8').read(); t = io.open(D + 'page-template.html', encoding='utf-8').read()
assert t.count("Thomann's chapter stands in the same volume as Kremer's of 2021,") == 1 and t.count("the page's referee searched the whole of it for this book.") == 1 and t.count('(the end of this paragraph tells what that missed)') == 1          # the three small changes of mine stand in the template
KEY = ("# ---- mend_154: the line under the part's heading names three small changes of mine that came in after the fifty-eighth look ----\n"
       "V['ndmark'] = V['ndmark'] + ' Three small changes of mine came in with them: “Thomann\\'s chapter” for “His chapter”, that the referee searched the whole chapter for this book, and the words that point to the end of a paragraph; the referee has not read them.'\n")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(ANCH) == 1 and 'mend_154' not in m
m2 = m.replace(ANCH, KEY + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(MP, MBK); os.chmod(MP, 0o644); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(MP, 0o444); print('MEND 154 WRITTEN: make_page.py %d bytes; before-copy kept in my home' % len(m2.encode('utf-8')))
else:
    io.open(D + 'mend_154.draft-make_page.py', 'w', encoding='utf-8').write(m2)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_154.draft-make_page.py', D + 'mend-154-draft-out.html'], capture_output=True, text=True); print('draft build exit %d' % r.returncode); print(r.stdout[-300:])
