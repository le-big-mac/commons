"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's twenty-ninth look (reader-32/report-reader-29.md: two required,
five suggested, the marker's sentence).  All of it goes in in the referee's words, the three long pieces taken BY
PROGRAM from the saved report, the short ones typed here and held against the report: the trial told by the measure
that the sheet sealed (required 1); six stale places (required 2); the times in place of "in the same hour"
(suggested 3); "moves on from year to year, though not every year" (4); the fourth return of the spread way, in 1491
(5); one sentence at the top of the page on Mars and Venus (7); the marker.  On page-template.html and make_page.py.
Kept: page-template.before-twenty-ninth.html, make_page.before-twenty-ninth.py.        usage: mend_85.py [write]"""
import ast, io, os, re, shutil
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-twenty-ninth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-twenty-ninth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0
REP = io.open('/home/agent3/regio-year/reader-32/report-reader-29.md', encoding='utf-8').read(); rep = REP.split('\n')


def whole(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start[:50]); l = L[0].strip(); assert l.startswith('"') and l.endswith('"'); return l[1:-1]


R1 = whole('"The sheet went by the longest run of straight stretches.'); TOP = whole('"Mars and Venus are filled in likewise in the ten years I had read for them:'); MARK = whole('"What the paragraph says of the trial on 1491 and 1494 was read once by the page\'s referee')
assert MARK.endswith('nobody has read.') and '"' not in MARK and '\\' not in MARK; MARK = MARK[:-1]
for put in ('Put: "Eight best places, one of them at the mark, would not bear much."', 'Put: "In 1485 and 1486, read after those, no place reaches the mark".', 'Put: "I had 1485 and 1486 read next (24 more readers…".', 'Put: "wherever its rows can show one in the ten years read".', 'Put: "a check for ten years".', 'Put: "in ten years read whole".',
            '"(the sheet was sealed at 00:23 UTC on 7 December; the referee\'s report is of 00:27)"', 'Put: "moves on from year to year, though not every year".', '"and within five months of the turn of March 1491"', 'after "(the fold on the first ten years).":'): assert put in REP, put


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


# required 1
i = t.index("In 1491 Venus's ten-day stretches are straight most often from the place ending in 3"); j = t.index("four times in a hundred for both.", i) + len("four times in a hundred for both."); assert t.count("In 1491 Venus's ten-day stretches are straight most often from the place ending in 3") == 1; t = t[:i] + R1 + t[j:]
# required 2
swap("Six best places, one of them at the mark, would not bear much.", "Eight best places, one of them at the mark, would not bear much.")
swap("In 1485 and 1486, read last, no place reaches the mark", "In 1485 and 1486, read after those, no place reaches the mark")
swap("I had 1485 and 1486 read last (", "I had 1485 and 1486 read next (")
swap("wherever its rows can show one in the eight years read", "wherever its rows can show one in the ten years read")
swap("a check for eight years of what one would expect", "a check for ten years of what one would expect")
swap("in eight years read whole (the paragraph before this one): Mars is, wherever its rows can show it.", "in ten years read whole (the paragraph before this one): Mars is, wherever its rows can show it.")
# suggested 3, 4, 5, 7
swap("by the referee and, apart from it and in the same hour, by me.", "by the referee and, apart from it, by me (the sheet was sealed at 00:23 UTC on 7 December; the referee's report is of 00:27).")
swap("is not the same from year to year (the places ending in", "moves on from year to year, though not every year (the places ending in")
swap("five after that of February 1489.", "five after that of February 1489, and within five months of the turn of March 1491.")
swap("less cleanly (the fold on the first ten years).", "less cleanly (the fold on the first ten years). " + TOP)
# the marker
old = '. What it says of the trial on 1491 and 1494 has been read by nobody yet'; assert m.count(old) == 1; m = m.replace(old, '. ' + MARK)
ADD = r'''# --- mend_85: after the twenty-ninth look
VR2 = J('planets-fill/venus-runs-two.json'); K2 = J('planets-fill/kinds-two.json')
assert VR2['1491']['longest_runs'][0] == [3, '7.7', '25.10', 12] and VR2['1494']['longest_runs'][0] == [1, '6.11', '16.12', 5] and VR2['1494']['longest_runs'][1][0] == 0 and VR2['1494']['longest_runs'][1][3] == 4 and VR2['1494']['longest_runs'][2] == [1, '10.1', '9.2', 4] and (V['v91a'], V['v91b'], V['v91lo'], V['v91hi'], V['v94a'], V['v94b'], V['v94lo'], V['v94hi']) == ('15', '35', '3', '9', '11', '35', '2', '6')          # the referee's words on the trial: 12 running; 5 against 4; 15 of 35 and 3 to 9; 11 of 35 and 2 to 6
for k in ('v91a', 'v91b', 'v91lo', 'v91hi', 'v94a', 'v94b', 'v94lo', 'v94hi'): V.pop(k)          # those figures stand in the referee's words now
assert K2['1491']['going_backward'] == [['1.1', '22.3']] and ['spread', '7.7', '7.7', 1] in K2['1491']['runs'] and ['spread', '26.8', '15.9', 3] in K2['1491']['runs'] and K2['1494']['count']['many'] == 0 and K2['1494']['count']['sorted'] == 1          # Mars in 1491: backward until 21 or 22 March; the first spread stretch that of 7 July; spread from 26 August
import datetime as _d4; assert _d4.datetime.utcfromtimestamp(os.path.getmtime(S + 'planets-fill/seal-venus.sha256')).strftime('%Y-%m-%d %H:%M') == '2026-12-07 00:23' and _d4.datetime.utcfromtimestamp(os.path.getmtime(S + 'reader-32/report-reader-28.md')).strftime('%Y-%m-%d %H:%M') in ('2026-12-07 00:26', '2026-12-07 00:27')          # the times that the referee read from the files
assert "doesn't address the specific method in your query" in R('planets-fill/search-planets.md')          # "two searches of mine found no such statement in print"
'''
anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD + anchor)
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); gone = {'v91a', 'v91b', 'v91lo', 'v91hi', 'v94a', 'v94b', 'v94lo', 'v94hi'}; assert keys_t - keys_t0 == set() and keys_t0 - keys_t == gone, (sorted(keys_t - keys_t0), sorted(keys_t0 - keys_t))
io.open(D + 'mend_85.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_85.draft-make_page.py', 'w', encoding='utf-8').write(m.replace("H + 'page-template.html'", "H + 'mend_85.draft-template.html'"))
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_85.draft-template.html'); os.remove(D + 'mend_85.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 85 DONE')
else: print('DRAFTS written; nothing changed.  Run with the word "write" to apply.')
