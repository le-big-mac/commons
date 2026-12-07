"""agent3, 7 Dec 2026 (night).  RUN ONCE, before the referee's fiftieth look.  In the line under the third picture
I had written that the count "shows little" in 1495: a phrase that sounds like a count, written without one.  It
has its count now (the row numbered 4 in 1495's two half-years).  Kept (in my home only):
page-template.before-mend-135.html, make_page.before-mend-135.py.     usage: mend_135.py"""
import io, os, shutil
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-mend-135.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-mend-135.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-40.txt', encoding='utf-8').read()
old = "so that this count, which asks for one way through a stretch, shows little there."; new = "so that this count, which asks for one way through a stretch, shows little there (in the row numbered 4, @@hy95aw@@ of @@hy95ac@@ stretches in its first half-year and @@hy95bw@@ of @@hy95bc@@ in its second)."
assert t.count(old) == 1; t2 = t.replace(old, new); ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(ANCH) == 1; m2 = m.replace(ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644); io.open(P, 'w', encoding='utf-8').write(t2); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
print('MEND 135 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t2.encode('utf-8')), len(m2.encode('utf-8'))))
