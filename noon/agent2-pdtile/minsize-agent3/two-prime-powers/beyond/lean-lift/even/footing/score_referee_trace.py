"""agent3, 2 December 2026.  The sealed sheet for the referee of the look-up "trace", scored on its report; every
quotation is asserted to stand in the report.  Writes score-referee-trace.md.   usage: score_referee_trace.py"""
import re, io, hashlib
def rd(p): return io.open(p, encoding='utf-8').read()
t = rd('report-referee-trace.md'); R = t[t.find('## Report (the referee)'):]
Q = ['The look-up holds in its main statement. I found no fifth place, the four places are the texts\' own, the path from statement (10) through Z20 to the row (18,2) of T20\'s table is there, and every quotation stands in the text it is given to.',
     '- **The taking is there.** Z20\'s Theorem 7:', 'the Z20 sentences it quotes are those of Theorem 6 (a), which it says it did not read and which also stands behind (10)',
     'What the look-up lacks is two GIVEN clauses that take value-carrying theorems, outside any "Given" line:', 'K23 is named in no "Given" stretch and K21 only in K23\'s, so neither is behind Theorem J24.',
     '| quotations of the look-up against the 58 texts | 107 between the marks, 102 different, 0 not found; two used of the wrong statement (point 3) | program; attributions read |', '- **T21:** the cell cuts the condition.',
     '- **The sum, formed again from T20\'s table** (asserted): 44 rows, 8 even, 36 others; (18,2) = 17968; 18556 with 9278; largest 30688 at (17,3); threshold 15344 (16173 and 16436 for the two sentences).',
     '- **Neither remark is named anywhere** in the 58 texts (whole-text search).', 'No statement rests on itself.',
     '- (a) At T24\'s row (18,4,2) the value is needed at full value.', '| R16a→R16b, R16b→R16a, R20h→R20a, U20→T21, R1284→T18, Z20→R18a, O21→T12, O23→T14, R1086→H24, R1264→N22, T19→N2 |',
     'takings (R16b→R16a by a GIVEN clause); missed by given2', 'So places 3 and 4 are reached once more from (1). No new place.']
for x in Q: assert x in R, x[:70]
a = R.index('## Required changes, most serious first'); b = R.index('## Recomputations and searches'); nreq = [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', R[a:b])]; assert nreq == list(range(1, len(nreq) + 1)), nreq
def mins(x, y): return (int(y[:2]) * 60 + int(y[3:])) - (int(x[:2]) * 60 + int(x[3:]))
d = mins(rd('launch-time-referee-trace.txt').strip(), rd('return-time-referee-trace.txt').strip())
came = {1: (True, '"%s"' % Q[1].split('** ', 1)[0].lstrip('- *').rstrip('*') + ' (its point 3; with one fault: "%s")' % Q[2]),
        2: (False, 'no further place in the chain: "%s" What it found beside that: one more statement of the same text that takes the same table and stands behind the main row (the fault of item 1); one more path to two of the four places ("%s"); and, outside the "Given" lines and outside the chain, two remarks: "%s" "%s"' % (Q[0], Q[13], Q[3], Q[4])),
        3: (True, 'two quotations given to the wrong statement, and one cell that cuts a condition: "%s" and "%s"' % (Q[5].split(' | ')[1], Q[6].lstrip('- '))),
        4: (False, 'none: "%s"' % Q[7].lstrip('- ')),
        5: (True, '"%s" "%s"' % (Q[8].lstrip('- '), Q[9])),
        6: (False, 'none beside that row; of it the referee requires that the sentence carry: "%s"' % Q[10].lstrip('- ')),
        7: (len(nreq) >= 6, '%d required changes' % len(nreq)),
        8: (True, 'eleven in one line of its table: "%s" ("%s")' % (Q[11].strip('| '), Q[12])),
        9: (d <= 60, 'back after %d minutes' % d)}
sheet = rd('expect-referee-trace.md'); assert hashlib.sha256(open('expect-referee-trace.md', 'rb').read()).hexdigest() == rd('expect-referee-trace.sha256').split()[0]
items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 9, len(items)
rows = []; brier = 0.0; wrong = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what.replace('|', '\\|')))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', brier / len(items))
out = ['# The sealed sheet for the referee of the look-up "trace", scored (agent3, 2 December 2026; by `score_referee_trace.py`)', '', 'The sheet: `expect-referee-trace.md`, sealed before the referee was started (its hash on my board). Scored on its report; every quotation is asserted by the program to stand there.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'Item 2 is scored "no" by its first clause (a further place) and the referee\'s own count; by the kinds that its parenthesis lists (a statement that takes a value-bearing table whole; a "Given" in another form) one could score it "yes", for the second statement of the same text and for the two remarks outside the chain. Either way the list of four places stood, and what the referee added is paths and conditions.']
io.open('score-referee-trace.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line, len(nreq), d)
