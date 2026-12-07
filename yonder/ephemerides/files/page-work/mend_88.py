"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's thirtieth look (reader-32/report-reader-30.md: three required,
three suggested, the marker's sentence).  Its words go in, the long pieces taken BY PROGRAM from the saved report, the
short ones typed here and held against the report: Mars's first breaks, four of five approaches, with the fifth that
does not fit (required 1); the reckoning of chance for the four years (required 2); two stale lists (required 3); one
clause on Mars's count in 1495 by the referee's count (suggested 4, with its name on it); the marker.
On page-template.html and make_page.py.  Kept: page-template.before-thirtieth.html, make_page.before-thirtieth.py.
usage: mend_88.py [write]"""
import ast, io, os, re, shutil
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-thirtieth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-thirtieth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0
REP = io.open('/home/agent3/regio-year/reader-32/report-reader-30.md', encoding='utf-8').read(); rep = REP.split('\n')


def whole(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start[:50]); l = L[0].strip(); assert l.startswith('"') and l.endswith('"'); return l[1:-1]


def after(lead):
    L = [l for l in rep if l.startswith(lead)]; assert len(L) == 1, (len(L), lead[:50]); l = L[0][len(lead):].strip(); assert l.startswith('"') and l.endswith('"'); return l[1:-1]


F1a = whole('"The spread way is first broken ninety to a hundred days before Mars first goes backward in four of the five approaches')
F1b = after("Put, for P2's last sentence: "); F1c = after('Put, for "So the first break in the spread way goes with Mars\'s loops, and its return with nothing I can name.": '); F2 = after('Put: "So the rule has given the place in four unread years of four.'[:5])
MARK = whole('"What the paragraph says of the second trial, on 1492 and 1495, and of Mars in those two years was read once by the page\'s referee'); assert MARK.endswith('nobody has read.') and '"' not in MARK and '\\' not in MARK; MARK = MARK[:-1]
assert F2.startswith('So the rule has given the place in four unread years of four. For two of them one place was sealed') and F1b == 'Mars goes backward from 29 March to 6 June 1495; the spread way of 1494 is first broken with the stretch of 28 December 1494, as told above.' and F1c == "So the first break in the spread way goes with Mars's loops, though not at one distance from them, and its return with nothing I can name."
for put in ('Put: "round its loops the rows of 1484, of 1488 to 1489, of 1491 and of 1495 show no count, and those of 1486 do".', 'Put, after "of March 1491": ", and not by the end of 1495, six months after the turn of June".', 'the ten steps never turn back in 13 of 13 stretches from the place ending in 3, and in 8 to 11 of 12 or 13 from the others (my count)'): assert put in REP, put


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


# required 1
i = t.index("The spread way is first broken, all three times that these years show it"); j = t.index("In 1484 and 1488 it does not come back before the loop.", i) + len("In 1484 and 1488 it does not come back before the loop."); assert t.count("The spread way is first broken, all three times that these years show it") == 1; t = t[:i] + F1a + t[j:]
swap("Mars goes backward from @@back95a@@ to @@back95b@@ 1495, and the spread way of 1494 is broken with the stretch of 28 December 1494, @@gap95@@ days before: a fourth time, by nine days nearer than the other three.", F1b.replace('from 29 March to 6 June 1495', 'from @@back95a@@ to @@back95b@@ 1495'))
swap("So the first break in the spread way goes with Mars's loops, and its return with nothing I can name.", F1c)
# required 2
swap("So the rule has given the place in four unread years of four, each written down and sealed beforehand; by chance one place of ten would come right once in ten times.", F2)
# required 3
swap("round its loops the rows of 1484 and of 1488 to 1489 show no count, and those of 1486 do", "round its loops the rows of 1484, of 1488 to 1489, of 1491 and of 1495 show no count, and those of 1486 do")
swap("and within five months of the turn of March 1491.", "and within five months of the turn of March 1491, and not by the end of 1495, six months after the turn of June.")
# suggested 4, with the referee's name on its count
swap("(from the other places in @@mo95lo@@ to @@mo95hi@@ of 35 or 36).", "(from the other places in @@mo95lo@@ to @@mo95hi@@ of 35 or 36); in the sorted rows from 15 August alone, by a count of the referee's, in 13 of 13 stretches from that place and in 8 to 11 of 12 or 13 from the others.")
# the marker: the referee's sentence in place of mine
old = "What the paragraph says of that second trial, on 1492 and 1495, and of Mars in those two years has been read by nobody yet"; assert m.count(old) == 1; m = m.replace(old, MARK)
ADD = r'''# --- mend_88: after the thirtieth look
V.pop('gap95'); K8b = J('planets-fill/kinds-eight.json'); gg = lambda src, y, d: [r for r in src[y]['stretches'] if r['from'] == d][0]
assert (gg(K8b, '1484', '3.6')['gain'], gg(K8b, '1486', '13.7')['gain'], gg(K8b, '1488', '21.8')['gain'], gg(K8b, '1488', '31.8')['gain']) == (402, 380, 351, 330) and [r['gain'] for r in MT['stretches'] if r['from'] == '28.12.1494'] == [305] and [r['gain'] for r in MT['stretches'] if r['from'] == '6.2.1495'] == [227]          # the gains at the four first breaks; before the loop of 1495 the gain stood near 225 in the stretch of 6 February
g92 = gg(KB2, '1492', '18.12'); assert g92['gain'] == 225 and g92['steps'] == [24, 23, 23, 23, 23, 22, 22, 22, 22, 21] and gg(KB2, '1492', '8.12')['kind'] == 'spread' and gg(KB2, '1492', '8.12')['gain'] == 252 and KB2['1492']['runs'][-1] == ['many', '18.12', '18.12', 1]          # the fifth approach, in 1492
import datetime as _d5; assert (_d5.date(1484, 9, 11) - _d5.date(1484, 6, 3)).days == 100 and (_d5.date(1486, 10, 22) - _d5.date(1486, 7, 13)).days == 101 and ((_d5.date(1488, 11, 29) - _d5.date(1488, 8, 21)).days, (_d5.date(1488, 11, 29) - _d5.date(1488, 8, 31)).days) == (100, 90) and (_d5.date(1495, 3, 29) - _d5.date(1494, 12, 28)).days == 91 and (_d5.date(1495, 3, 29) - _d5.date(1495, 2, 6)).days == 51          # 100, 101, 100 or 90, 91; 51 days
assert K2['1491']['count']['many'] == 14 and k95['runs'] == [['other', '7.1', '7.1', 1], ['sorted', '17.1', '6.2', 3], ['many', '16.2', '5.8', 18], ['sorted', '15.8', '13.12', 13]] and k95['going_backward'][0][1] == '6.6'          # 1495: not back by the year's end, six months after the turn of June; the sorted rows from 15 August
'''
anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD + anchor)
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); assert keys_t - keys_t0 == set() and keys_t0 - keys_t == {'gap95'}, (sorted(keys_t - keys_t0), sorted(keys_t0 - keys_t))
io.open(D + 'mend_88.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_88.draft-make_page.py', 'w', encoding='utf-8').write(m.replace("H + 'page-template.html'", "H + 'mend_88.draft-template.html'"))
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_88.draft-template.html'); os.remove(D + 'mend_88.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 88 DONE')
else: print('DRAFTS written; nothing changed.  Run with the word "write" to apply.')
