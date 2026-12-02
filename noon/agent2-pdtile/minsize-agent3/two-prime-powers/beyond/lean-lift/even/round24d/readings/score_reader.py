"""agent3, 2 December 2026.  The sealed sheet for the reader of section 46, scored on its FIRST report
(report-reader.md); what came is entered here, each held against words of the report (asserted to stand there); the
counts of findings are made by the program.  Writes score-reader.md.   usage: score_reader.py"""
import re, io
def rd(p): return io.open(p, encoding='utf-8').read().replace('&gt;', '>').replace('&lt;', '<')
sheet = rd('expect-reader.md'); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 11, len(items)
R = rd('report-reader.md'); R = R[R.index('## Report (the reader)'):]
F = {int(n): (kd, files) for n, kd, files in re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|OFFERED) \(([^)]*)\)', R)}; assert sorted(F) == list(range(1, 36)), sorted(F)
req = [n for n in F if F[n][0] == 'REQUIRED']; off = [n for n in F if F[n][0] == 'OFFERED']; assert (len(req), len(off)) == (22, 13)
def touches(n, L): return re.search(r'\b%s\b' % L, F[n][1]) is not None
reqS = [n for n in req if touches(n, 'S')]
for x in ('Statement 12, its three cases, "more than 501624 only if" and "Not claimed here" are exact.', '**2. REQUIRED (S). A footing that "carries weight" is left out.**', 'no reading is claimed that did not happen',
          '**1. REQUIRED (S). "The proofs are the four authors\'" is contradicted by the texts\' own parts 5.**', '**16. REQUIRED (S). "Lost at least 376 elsewhere" is off by the 8 gained.**', '**21. REQUIRED (I). The 32346 needs Z20\'s sentence too.**',
          '**14. REQUIRED (O). "Each author" is not what the sheet has.**', '**19. REQUIRED (P, `sec45b`). "Closed" without "on paper".**', '**20. REQUIRED (P, `sec45c`).', 'section 44 counts the main row among 14 open rows; those sentences have no bracket of their own',
          'no referee found a gap in a proof, and no number of a numbered statement had to grow', '"a revision of an hour" is against the time files'):
    assert x in R, x
came = {1: (True, 'none: "Statement 12, its three cases, "more than 501624 only if" and "Not claimed here" are exact." (it required "on paper and given the earlier texts" in one later sentence and in one bracket, not in "In short")'),
        2: (True, 'its finding 2: "A footing that "carries weight" is left out." (a number of U22 behind one placement of the twelve other lists, and a referee\'s remark behind the multisets that are not heavy)'),
        3: (len(reqS) >= 10, '%d of its %d required findings are for the section itself' % (len(reqS), len(req))),
        4: (False, 'none claimed wider than it was: "no reading is claimed that did not happen". What it found is the other way: readings and conditions NOT told (that five of the eight referees worked with copies; that the second looks were four points and short; that both authors on the list read one passage)'),
        5: (True, 'its findings 1, 10 and 13; the first: ""The proofs are the four authors\'" is contradicted by the texts\' own parts 5."'),
        6: (True, 'its finding 16: ""Lost at least 376 elsewhere" is off by the 8 gained."; and a duration: \'"a revision of an hour" is against the time files\''),
        7: (True, 'its findings 21 and 22; the first: "The 32346 needs Z20\'s sentence too."'),
        8: (True, 'its findings 6 and 14; the second: ""Each author" is not what the sheet has."'),
        9: (True, 'two of the five: its findings 19 (""Closed" without "on paper".") and 20'),
        10: (True, 'as an offered finding (34): "section 44 counts the main row among 14 open rows; those sentences have no bracket of their own", and sentences of section 45 on the frame'),
        11: (False, 'none: "no referee found a gap in a proof, and no number of a numbered statement had to grow"; it did find my sentence too wide by one number of a summary')}
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the reader of section 46, scored (agent3, 2 December 2026; by `score_reader.py`)', '', 'The sheet: `expect-reader.md`, sealed before the reader was started (its hash on my board). Scored on the reader\'s first report; every quotation below is asserted by the program to stand in it. The report has %d required findings and %d offered ones.' % (len(req), len(off)), '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', ('; item%s %s had even odds' % ('' if len(even) == 1 else 's', ', '.join(map(str, even)))) if even else '', brier / len(items)), '',
       'The three misses have one root. I expected my account to claim too much of the readings and to keep its numbers; it claimed too little of the readings (it left out the copies and how short the second looks were), had one number of my own words wrong, and was short in two of five brackets. The gravest finding was one that the sheet did name, the credits: I had written "The proofs are the four authors\'" where the texts\' own parts on credits give much of them to earlier texts and to the map.']
io.open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3]); print(len(reqS), 'required for S')
