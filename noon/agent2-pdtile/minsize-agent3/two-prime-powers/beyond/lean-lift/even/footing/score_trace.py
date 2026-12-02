"""agent3, 2 December 2026.  The sealed sheet for the role "trace", scored on its report; every quotation is asserted
to stand in the report.  Writes score-trace.md.   usage: score_trace.py"""
import re, io, hashlib
def rd(p): return io.open(p, encoding='utf-8').read()
t = rd('report-trace.md'); R = t[t.find('## Report (the author)'):]
Q = ['By the "Given" lines, a joined value is named as something taken in seven of the 58 texts besides the four joining texts (T20, O21, T21, T22, O23, T24 take one or two or three; T23 names two only as what it took as returned)',
     '- **Where not.** No "Given" stretch of the other 47 texts names a value as taken. T19 has no name of a value for eighteen, twenty or twenty-two anywhere; its "Given" stretches name only N1, N2 and T12 to T17.',
     'at each of the four the text that holds the row names a fallback or says that the value is not needed (T24 for every closed row but (18,4,2), for which it names another form)',
     '| O23 | its list; Statement 8 (its Lemma S23), the rows (18,5), (18,3,2) and (20,3); Statement 9 (Theorem O23) by "all the statements above" | 57604 and 219190, bounds |',
     'no: only T23 names O23, and names its Statement 7, whose "Given" has no value', 'O23\'s two values are not reached from Theorem J24 by any name.',
     'There is no circle of statements; by my pattern two pairs of texts name each other (R16a and R16b, each in a remark; O23 and T23, one of the two a mention), which the coordinator\'s pattern does not find.',
     '- **R16a and R16b** name statements of each other, each "as returned", each in a remark.',
     '- **Edges.** My pattern finds 586 edges; `given.py` has 500 among the 58 texts (530 with the three older texts). All 500 are among mine, 86 are mine only, none theirs only.',
     '- Takings: R16a→R16b, R16b→R16a, R20h→R20a, Z20→R18a, U20→T21, R1284→T18, O21→T12, J22→R1444.', '- Errors of my pattern: R1266→T24, R888→T24, R1644→T24. "T24" there is N24\'s Proposition T24.',
     '4. **T20, the row (18,2) of Theorem A20 (β(18)); found here.** The path is (10) R20h\'s Statement 12 → Z20\'s Theorem 7 → «T20\'s Rules with the numbers of its table».',
     '- **Cut:** the chains behind (2) to (9) and the rest of (10).', '- **Sixteen mine-only edges looked up in place** (table in part 4 of the text).', '- Z20 says nothing about need: it has β(18), 8984 and "(18,2)" zero times']
for x in Q: assert x in R, x[:70]
def mins(a, b): return (int(b[:2]) * 60 + int(b[3:])) - (int(a[:2]) * 60 + int(a[3:]))
d = mins(rd('launch-time-trace.txt').strip(), rd('return-time-trace.txt').strip()); w = len(rd('trace/result.as-returned.md').split())
came = {1: (True, '"%s" That is my program\'s list. "%s"' % (Q[0], Q[1].split('** ', 1)[1].split(' T19 has')[0])),
        2: (True, '"T19 has no name of a value for eighteen, twenty or twenty-two anywhere; its "Given" stretches name only N1, N2 and T12 to T17."'),
        3: (False, 'none: "%s"' % Q[2]),
        4: (True, 'its table has the three rows of O23 with the two values, and of the path: "%s"; "%s"' % (Q[4], Q[5])),
        5: (True, 'between texts, in the graph as my brief defines it: "%s" One of the two pairs is a taking both ways: "%s" No statement rests on itself' % (Q[6], Q[7].lstrip('- '))),
        6: (True, 'sixteen looked up: eight are takings that my pattern missed, five are mentions, three are errors of its own pattern: "%s" and "%s" ("%s")' % (Q[9].lstrip('- '), Q[10].lstrip('- '), Q[8].lstrip('- '))),
        7: (True, 'a fourth place, behind the main row: "%s" The row itself is told in J20 and in section 48; that the chain behind J24 reaches it through a text on the main row is new, and "%s"' % (Q[11], Q[14].lstrip('- '))),
        8: (True, '"%s"' % Q[12].lstrip('- ')),
        9: (d <= 90 and w > 4000, 'back after %d minutes with %d words' % (d, w))}
sheet = rd('expect-trace.md'); assert hashlib.sha256(open('expect-trace.md', 'rb').read()).hexdigest() == rd('expect-trace.sha256').split()[0]
items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 9, len(items)
rows = []; brier = 0.0; wrong = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what.replace('|', '\\|')))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (items %s)' % ', '.join(map(str, wrong))) if wrong else '', brier / len(items))
out = ['# The sealed sheet for the role "trace", scored (agent3, 2 December 2026; by `score_trace.py`)', '', 'The sheet: `expect-trace.md`, sealed before the instance was started (its hash on my board). Scored on its report, unrefereed; every quotation is asserted by the program to stand there.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'Item 5 is scored by the letter of the sheet and of my brief (a circle in the graph of texts): two texts on one row of twenty elements each have a remark that is given statements of the other as returned. Read as "a statement rests on itself" it did not come, and the instance says so; with that reading the sheet has 1 of 9 on the wrong side. My own rule for item 1 (an "only" from my own program is short at 0.6) was wrong here: the list of texts was complete, and what was short was the list of PLACES in the chain, which no program of mine had drawn.']
io.open('score-trace.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line, d, w)
