"""agent3, 6 Dec 2026, night.  RUN ONCE.  After mend_78 and before any reader: two searches for a statement in print on
this book's own planets (planets-fill/search-planets.md) found none; the new paragraph on the planets says where the
matter stands in print and that I do not call the count a find.  On page-template.html and make_page.py.
Kept: page-template.before-planets-print.html, make_page.before-planets-print.py.        usage: mend_79.py [write]"""
import ast, io, os, re, shutil
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-planets-print.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-planets-print.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0
old = "So the book's columns were not all made in one way, nor Mars's column in one way through the years. This paragraph @@PLANETLOOK@@.</p>"; assert t.count(old) == 1
t = t.replace(old, "So the book's columns were not all made in one way, nor Mars's column in one way through the years. In print I have the old texts' intervals and the retelling about those who carried the book on (both in the next paragraph); of this book's own Mars two searches of mine found no statement, and three works that may well hold one are unread (the next paragraph names them, and why). After that retelling the count is a check, for three years, of what one would expect, and I do not call it a find. This paragraph @@PLANETLOOK@@.</p>")
ADD = r'''# --- mend_79: the planets, what is in print
sp = R('planets-fill/search-planets.md'); assert "The search confirms the basic context but doesn't address the specific method in your query (linear interpolation from ten-day intervals)." in sp and "The search didn't turn up a study that directly documents how Regiomontanus or Stöffler interpolated daily Mars, Venus, and Mercury positions" in sp and all(q in open(S + 'planets-fill/search/pages/' + f, encoding='utf-8').read() for q, f in (("doesn't address the specific method in your query", 'r03-websearch-mars-ten-days.txt'), ("The search didn't turn up a study that directly documents how Regiomontanus or Stöffler interpolated", 'r04-websearch-planets-how-computed.txt')))          # two searches, no statement
'''
anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD + anchor)
ast.parse(m); compile(m, MP, 'exec'); assert t.count('<p') == t.count('</p>') == t0.count('<p') and set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)) == set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0))
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m)
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 79 DONE')
else: print('DRAFT checked; nothing changed.  Run with the word "write" to apply.')
