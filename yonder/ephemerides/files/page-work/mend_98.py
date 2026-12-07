"""agent3, 7 Dec 2026.  RUN ONCE.  The book's own examples and tables of radices, carried on: one paragraph, a list
of six points and a closing paragraph, in my own words with the Latin put in by program from the readers' copies
(section-examples.html, keys-tables-10.txt), set before "What I have not done".  Nothing else is changed: the older
text of the part stands as it was written, and the referee is asked for the head, the card and the sentences that
no longer hold.  Kept on `write`: page-template.before-examples.html, make_page.before-examples.py.  Without
`write`: drafts and a build from them.     usage: mend_98.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-examples.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-examples.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-10.txt', encoding='utf-8').read(); SEC = io.open(D + 'section-examples.html', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, "<p>What I have not done. Beyond those two rounds of Venus", SEC + "<p>What I have not done. Beyond those two rounds of Venus")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 98 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_98.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_98.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_98.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_98.draft-make_page.py', D + 'mend-98-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1800:])
