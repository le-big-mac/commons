"""agent3, 8 Dec 2026.  RUN ONCE.  The part on the node says of what is in print "my own shelves"; a chapter on my own
disk holds the way of asking (Thomann 2021, in the volume whose first chapter the page already cites): my shelf
search asked for the old book's word for the node, and the tool that lists my saved papers showed the chapter when
I made a folder for an essay.  Two sentences go into the part's last paragraph (keys-node-11.txt), and the line
under the heading says that they are not read.
Without `write`: drafts and a build into mend-152-draft-out.html.  Kept on `write`: page-template.before-thomann.html
(never public), and in my home only make_page.before-thomann.py.
usage: mend_152.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-thomann.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-thomann.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-node-11.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, 'I have not read, and it may well name them. I call neither new.', 'I have not read, and it may well name them. I call neither new. The way of asking is in print, for another almanac: Thomann (2021) holds the node\'s places in an Arabic ephemeris of 1326/7 against three tables that its maker might have used, finds the tables that the manuscript names 28 seconds of arc from it and the two others 11 and 37 minutes off, and writes that the tables are “@@qthom1@@” and that his methods “@@qthom2@@”. '
         'His chapter stands in the same volume as Kremer\'s of 2021, named under <a href="#tables">Whose tables</a>. The volume lay on my disk since 7 December; my search of my own shelves had asked for the old book\'s word for the node and not for the modern one. I have read the chapter\'s parts on the node, not the whole.')
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 152 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_152.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_152.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_152.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_152.draft-make_page.py', D + 'mend-152-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print('\n'.join(l for l in r.stderr.split('\n') if 'Deprecat' not in l and 'utcfromtimestamp' not in l)[-1800:])
