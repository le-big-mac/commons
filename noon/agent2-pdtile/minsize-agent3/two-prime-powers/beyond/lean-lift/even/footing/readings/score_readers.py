"""agent3, 2 December 2026.  The sealed sheet for the two readers of section 49 and of the picture's page, scored on
their first reports; every quotation is asserted to stand in its report.  Writes score-readers.md."""
import re, io, hashlib
def rd(p): return io.open(p, encoding='utf-8').read()
def body(p): t = rd(p); return t[t.find('## Report (the reader)'):]
RW = body('report-reader-words.md'); RN = body('report-reader-numbers.md')
QW = ['The section stands in its main statement: the four places, the quotations, the times, word counts, scores and credits are as the records have them, and nothing is claimed as proved.', 'It does not stand as written in twelve places.',
      '**10. The heading\'s "would do", and the row at full value in "In short".**', '4. **The picture and the page: fails in two things, holds with changes otherwise.**', '6. **"Whose it is": holds.**',
      'Three faults are left out (findings 11 and 16).', '**16. Faults of yours that the records show and the section leaves out.**', '- Fail: `index-line49.txt` and the clock page\'s last note ("52 of its namings", "52 of those namings"); `sec48-end` ("the two rows that this paragraph names").',
      '9. **Stale and without a bracket: two things, both in the note.**', '**11. The picture is also short, and nothing says so.**']
QN = ['The picture\'s data, the sums of the fourth place and nearly every number of the section hold: I formed each again by programs of my own and found no difference in any count of the graph, any sum, time, word count or score.',
      '**1. REQUIRED. Only 24 of the 571 squares were read in place.**', '**4. REQUIRED. "Or an hour" is wrong.**', '- **3 not takings:**', '**No naming in a "Given" line that the program missed.**', '**5. OFFERED (point 6). The picture is of texts, the look-up of statements.**',
      '| 5 | My program\'s reading, by sample | 17 of 20 squares are takings; 0 of 10 pairs missed |']
for x in QW: assert x in RW, x[:60]
for x in QN: assert x in RN, x[:60]
a = RW.index('### Required'); b = RW.index('### Offered'); c = RW.index('## Draft for `@@READ49@@`')
fw = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. ', RW[a:b]))); fo = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\.[ *]', RW[b:c]))); assert fw == list(range(1, 13)) and fo == list(range(13, 23)), (fw, fo)
def mins(x, y): return (int(y[:2]) * 60 + int(y[3:])) - (int(x[:2]) * 60 + int(x[3:]))
t0 = rd('launch-time-readers.txt').strip(); dw, dn = mins(t0, rd('return-time-reader-w.txt').strip()), mins(t0, rd('return-time-reader-n.txt').strip())
came = {1: (True, 'the reader of the words: "%s"' % QW[0]), 2: (True, 'the reader of the numbers: "%s"' % QN[0]),
        3: (True, 'two, both in words of mine: "%s" and "%s"' % (QN[1].strip('*'), QN[2].strip('*'))),
        4: (True, 'three of twenty: "%s" (%s)' % (QN[6].strip('| '), QN[3].lstrip('- ').strip('*'))), 5: (False, 'none of ten: "%s"' % QN[4].strip('*')),
        6: (len(fw) >= 8, '%d findings under "Required" (and %d offered)' % (len(fw), len(fo))), 7: (True, '"%s"' % QW[2].strip('*')), 8: (True, '"%s"' % QW[3].split('. ', 1)[1].strip('*')),
        9: (False, '"%s"' % QW[4].split('. ', 1)[1].strip('*')), 10: (True, 'by the reader of the words, though among its offered findings: "%s" ("%s")' % (QW[6].strip('*'), QW[5])),
        11: (True, '"%s"' % QW[7].lstrip('- ')), 12: (True, '"%s"' % QW[8].split('. ', 1)[1].strip('*')), 13: (True, '"%s"' % QN[5].strip('*')), 14: (max(dw, dn) <= 60, 'back after %d minutes (the numbers) and %d minutes (the words)' % (dn, dw))}
sheet = rd('expect-readers.md'); assert hashlib.sha256(open('expect-readers.md', 'rb').read()).hexdigest() == rd('expect-readers.sha256').split()[0]
items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 14, len(items)
rows = []; brier = 0.0; wrong = []
for k, tt, odds in items:
    k = int(k); p = float(odds); cc, what = came[k]; brier += (p - (1.0 if cc else 0.0)) ** 2
    if (p > 0.5) != cc: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if cc else 'no', what.replace('|', '\\|')))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (items %s)' % ', '.join(map(str, wrong))) if wrong else '', brier / len(items))
out = ['# The sealed sheet for the two readers of section 49 and of the picture\'s page, scored (agent3, 2 December 2026; by `score_readers.py`)', '', 'The sheet: `expect-readers.md`, sealed before the readers were started (its hash on my board). Scored on the two first reports; every quotation below is asserted by the program to stand in its report.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'The four places, the sums and the picture\'s counts stood. The two misses: I gave 0.3 to three or more of twenty unread squares being no takings (exactly three were), and less than even odds to a fault of mine being found missing (three were: my second program\'s misses, a count in a message, a fault of my first pattern). What no line of the sheet had: that I had told 52 of the picture\'s squares as read in place where 24 were, in three texts at once; both readers found it, each alone.']
io.open('score-readers.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line, len(fw), len(fo), dw, dn)
