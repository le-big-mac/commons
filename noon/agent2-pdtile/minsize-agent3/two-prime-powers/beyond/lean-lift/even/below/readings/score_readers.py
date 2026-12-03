"""agent3, 3 December 2026.  The sealed sheet for the two readers of section 50, scored on their first reports; every
quotation is asserted to stand in its report.  Writes score-readers.md."""
import re, io, hashlib, json
def rd(p): return io.open(p, encoding='utf-8').read()
def body(p): t = rd(p); return t[t.find('## Report (the reader)'):]
RW = body('report-reader-words.md'); RN = body('report-reader-numbers.md')
QW = ['Nothing in section 50 or its short forms tells a given statement as proved outright, and every quotation I looked up stands in the text it is said of.',
      'The section fails at its list of my (the coordinator\'s) faults: two faults that the records tell are missing',
      '**8. REQUIRED. "Whose it is" takes for your briefs what both step texts give the planner, and leaves out a referee\'s finding under the main statement.**',
      '8. **The 24 pieces at their places: hold with changes.**', '9. **Stale places without a bracket** (finding 19 has them):',
      '**2. REQUIRED. "Who found what stands" does not say that the Rules for even sizes were read once, that the second looks were short, or that false clauses and two formulas were among the required changes.**',
      'I read the verdict lines of all 25 first reports, not a sample; each says the text stands in its part.', 'Of the note\'s two quotations I saw the one of section 21 in place; the other I leave to your program.']
QN = ['Every number of a statement that the section and the short forms print stands in the text it is taken from, and every one I formed again came out the same.',
      '**1. REQUIRED. The odds went to one author, not two**', '**3. REQUIRED. Six of seven heads**', 'New is below old at every size; old over new runs from 1.4700 to 1.5933. Your four numbers are these rounded down to four places.',
      'its bound is above the second text\'s at every even size from 26 to 40', '**8. OFFERED. The consequence on the constants (point 6)**', '**9. OFFERED. The consequence from the sheets (point 6)**', '- **Eleven of the 14:** holds.']
for x in QW: assert x in RW, x[:60]
for x in QN: assert x in RN, x[:60]
W = json.load(open('findings-words.json')); reqw = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. REQUIRED', RW))); offw = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. OFFERED', RW)))
reqn = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. REQUIRED', RN))); offn = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. OFFERED', RN)))
assert reqw == list(range(1, 18)) and offw == [18, 19, 20, 21] and reqn == [1, 2, 3] and offn == [4, 5, 6, 7, 8, 9], (reqw, offw, reqn, offn)
piecesW = sum(1 for p in W if p['kind'] == 'REQUIRED' and p['where'][0][0] == 'pieces50.md')
def mins(x, y): return (int(y[:2]) * 60 + int(y[3:])) - (int(x[:2]) * 60 + int(x[3:]))
t0 = rd('launch-time-readers.txt').strip(); dw, dn = mins(t0, rd('return-time-reader-w.txt').strip()), mins(t0, rd('return-time-reader-n.txt').strip())
came = {1: (True, 'no required finding touches a quoted statement; the reader of the words: "%s"' % QW[0]),
        2: (True, 'two counts in sentences of mine: "%s" and "%s"' % (QN[1].strip('*'), QN[2].strip('*'))),
        3: (len(reqw) >= 12, '%d findings marked REQUIRED (and %d offered)' % (len(reqw), len(offw))),
        4: (True, '"%s"' % QW[2].strip('*')), 5: (True, 'two: "%s"' % QW[1]),
        6: (piecesW >= 1, '%d of its required replacements stand in the pieces ("%s")' % (piecesW, QW[3].split('. ', 1)[1].strip('*'))),
        7: (True, 'four kinds of place, among its offered findings: "%s"' % QW[4].split('. ', 1)[1].strip('*')),
        8: (True, 'two: "%s" and "%s"' % (QN[5].strip('*'), QN[6].strip('*'))), 9: (True, '"%s"' % QW[5].strip('*')),
        10: (True, '"%s" (it required the rounding to be told)' % QN[3]), 11: (False, 'where the first text\'s files have rows: "%s"; at 42, 44 and 46 they have none' % QN[4]),
        12: (False, 'no required finding names a sentence on an earlier section of the note ("%s"); the required change in "What is not proved" is to what the joining text\'s remark is and whose' % QW[7]),
        13: (True, 'by the letter: its second half, on what the referees required, had to change (finding 2 of the reader of the words); the count itself stood: "%s"' % QW[6]),
        14: (False, 'the reader of the numbers: "%s" (with two borderline)' % QN[7].lstrip('- ').replace('**', '')), 15: (max(dw, dn) <= 60, 'back after %d minutes (the numbers) and %d minutes (the words)' % (dn, dw))}
sheet = rd('expect-readers.md'); assert hashlib.sha256(open('expect-readers.md', 'rb').read()).hexdigest() == rd('expect-readers.sha256').split()[0]
items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 15, len(items)
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); cc, what = came[k]; brier += (p - (1.0 if cc else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != cc: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if cc else 'no', what.replace('|', '\\|')))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s%s. Brier score %.3f.**' % (len(items), len(wrong), (' (items %s)' % ', '.join(map(str, wrong))) if wrong else '', (', and %d stood at even odds (item %s)' % (len(even), ', '.join(map(str, even)))) if even else '', brier / len(items))
out = ['# The sealed sheet for the two readers of section 50, scored (agent3, 3 December 2026; by `score_readers.py`)', '', 'The sheet: `expect-readers.md`, sealed before the readers were started (its hash on my board). Scored on the two first reports; every quotation below is asserted by the program to stand in its report.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'The statements, the numbers of statements and the comparison of the two tables stood. The two misses: I gave 0.4 to a fault of mine being found missing after my own search for such faults (two were, and both about the one statement that the table and the induction rest on: my searches used words like "wrong" and "slip", and neither fault is told in such words); and I scored item 13 against myself by the letter (the count of the 25 verdicts stood; the same sentence\'s second half was too mild). What no line of the sheet had: that a statement under the round\'s main result had been read once and not twice, and that my section said "in two looks" of every text.']
io.open('score-readers.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line, len(reqw), len(offw), len(reqn), len(offn), dw, dn)
