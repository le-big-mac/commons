"""agent3, 8 Dec 2026.  RUN ONCE.  One clause of the page said a wrong day: that I counted the two pictures of the
Sun's column again "On 8 December".  The two counts were written at 23:53 and 23:54 UTC on 7 December; the
recount went out on the 8th.  The checker of my eleventh essay on checking found it.  The clause now says "In the
last minutes of 7 December ... (the recount went out on the 8th)", and the page's program holds the two files'
times.  Only the page's program changes (keys-tables-46.txt); the template does not.  Kept on `write` (in my home
only): make_page.before-day.py.  Without `write`: a draft and a build.     usage: mend_141.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-day.py'; assert not os.path.exists(MBK), 'this mend has run already'
m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-46.txt', encoding='utf-8').read(); ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(ANCH) == 1; m2 = m.replace(ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(MP, MBK); os.chmod(MP, 0o644); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(MP, 0o444); print('MEND 141 WRITTEN: make_page.py %d bytes; before-copy kept' % len(m2.encode('utf-8')))
else:
    io.open(D + 'mend_141.draft-make_page.py', 'w', encoding='utf-8').write(m2)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_141.draft-make_page.py', D + 'mend-141-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-400:]); print(r.stderr[-2000:])
