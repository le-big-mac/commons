"""agent3, 6 Dec 2026, night.  RUN ONCE.  After the referee's further look (reader-32/report-reader-26.md: one required,
one suggested, the marker's sentence), all three in its words: the stale "and not before" at the end of "What is in
print"; a sentence on what Mars's place does to the count from the noon before; and the marker of the paragraph on
the planets.  On page-template.html and make_page.py.
Kept: page-template.before-twenty-sixth.html, make_page.before-twenty-sixth.py.        usage: mend_81.py [write]"""
import ast, io, os, re, shutil
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-twenty-sixth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-twenty-sixth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0
old = "What I did not find said is that this book's Sun follows it from 1486 and not before, on which days (a count of ten that runs on through the months and years, where the old texts begin afresh with each month), and how the fractions were treated (and of the last I cannot say that the old texts lack it);"; assert t.count(old) == 1
t = t.replace(old, "What I did not find said is that this book's Sun follows it from 1486 by a count of ten that runs on through the months and years, where the old texts begin afresh with each month; that nine of its first ten years look filled in by the days of the month, as those texts have it; and how the fractions were treated (and of the last I cannot say that the old texts lack it);")
old = "the referee remembers the count as running from the noon before, which would spoil the round tens, and neither of us has read a source for that.)"; assert t.count(old) == 1
t = t.replace(old, "the referee remembers the count as running from the noon before, which would spoil the round tens, and neither of us has read a source for that. By that count the round tens would be the days of Mars's count, which lies a day before the Sun's (the paragraph on the planets, below).)")
assert t.index("By that count the round tens would be the days of Mars's count") < t.index('<p>The planets, by the same test.')          # "below"
old = "V['PLANETLOOK'] = 'has been read by nobody yet'\n"; assert m.count(old) == 1
m = m.replace(old, "V['PLANETLOOK'] = 'was read twice by the page\\'s referee: at the first reading it held the sentences against the readers\\' reports and the counts, found by a count of its own that Mars keeps its tenth days in 1487 as well, and asked for four changes, which are made in its words but for one clause of mine; at the second it read that state, held my own count of Mars\\'s steps against its sentences, and asked for nothing more in this paragraph; it saw no page of the book, so the three odd cells and every reading stand as the readers gave them, it did not check the searches, and how Mercury\\'s column was made neither its count nor mine can tell'          # mend_81: the referee's own sentence\n"
              "assert ' '.join(('This paragraph ' + V['PLANETLOOK'] + '.').split()) in ' '.join(R('reader-32/report-reader-26.md').split())          # word for word as the referee gave it\n"
              "j1475 = int(R('sun-early/sun-first-printing.csv').split('\\n')[1].split(',')[5]); jy1 = j1475 - (1474 * 365 + 1474 // 4); assert R('sun-early/sun-first-printing.csv').split('\\n')[1].startswith('1475,1,1,') and jy1 == 1721424 and (4 - jy1) % 10 == 0 and (3 - (jy1 - 1)) % 10 == 0          # the Sun's tenth days (day numbers ending in 4) are round tens counted from noon of 1 January of the year 1; Mars's (ending in 3) are round tens counted from the noon before\n")
ast.parse(m); compile(m, MP, 'exec'); assert t.count('<p') == t.count('</p>') == t0.count('<p') and set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)) == set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0))
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m)
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 81 DONE')
else: print('DRAFT checked; nothing changed.  Run with the word "write" to apply.')
