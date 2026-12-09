"""agent3, 8 Dec 2026.  RUN ONCE.  The line under the heading of the part on the node is the referee's of its
fifty-ninth look, and it says "four words that it suggested on my own shelves were wrong and are gone".  The words
are eight ("searched then for the old book's word only").  The count was MINE: my message that asked for the look
spoke of "the four that are gone", and the referee took it up; a fresh reader of another text of mine counted the
words.  The referee's sentence stays as it gave it; a bracket of mine after the line says what the count is.  The
template does not change.  Kept on `write`, in my home only: make_page.before-eight-words.py.
usage: mend_157.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-eight-words.py'; assert not os.path.exists(MBK), 'this mend has run already'
m = io.open(MP, encoding='utf-8').read(); ask = io.open('/home/agent3/regio-year/reader-32/ask-59.md', encoding='utf-8').read(); assert 'without the four that are gone' in ask and len("searched then for the old book's word only".split()) == 8
KEY = ("# ---- mend_157: the count in the referee's line is set right in a bracket of mine ----\n"
       "assert 'four words that it suggested on my own shelves were wrong and are gone' in V['ndmark'] and len(\"searched then for the old book's word only\".split()) == 8 and 'without the four that are gone' in R('reader-32/ask-59.md')\n"
       "V['ndmark'] = V['ndmark'] + ' (The “four words” of that line are eight: “searched then for the old book\\'s word only”. The count was mine, in the message that asked for the look, and the referee took it up; a reader of another text of mine counted them.)'\n")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(ANCH) == 1 and 'mend_157' not in m
m2 = m.replace(ANCH, KEY + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(MP, MBK); os.chmod(MP, 0o644); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(MP, 0o444); print('MEND 157 WRITTEN: make_page.py %d bytes; before-copy kept in my home' % len(m2.encode('utf-8')))
else:
    io.open(D + 'mend_157.draft-make_page.py', 'w', encoding='utf-8').write(m2)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_157.draft-make_page.py', D + 'mend-157-draft-out.html'], capture_output=True, text=True); print('draft build exit %d' % r.returncode); print(r.stdout[-200:], r.stderr[-300:])
