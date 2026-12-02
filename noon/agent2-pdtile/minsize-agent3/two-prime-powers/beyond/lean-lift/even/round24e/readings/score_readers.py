"""agent3, 2 December 2026.  The sealed sheet for the two readers of section 47, scored on their first reports; every
quotation is asserted to stand in its report.  Writes score-readers.md.   usage: score_readers.py"""
import re, io
def rd(p): return io.open(p, encoding='utf-8').read()
def body(p): t = rd(p); return t[t.find('## Report (the reader)'):]
RW = body('report-reader-words.md'); RN = body('report-reader-numbers.md')
QW = ['Fifteen findings require changes, none touches the value or a theorem\'s number, and the rest are offered.', '**1. Sections 35, 36 and 41, told from memory a third time.**', '**4. "Three times" is at least nine, in six of the nine texts.**', '**9. (12,6,6): the reading is told wider than it was.**',
      '**10. Not every added statement is a referee\'s.**', '**13. Brackets that are claimed and not there; stale places without a piece; `dots`.**', '**3. "What the statement rests on" is short of J24\'s part 0 point 5, its part 4 and Remark E6.**', '**15. Short forms: credits and conditions dropped.**']
QN = ['My own exact counter gives 3206110 on Z_467775 and 6412220 on Z_935550', '**1. REQUIRED. "Three times" is too few.**', '**2. REQUIRED. The 30928 is section 44\'s, twice given as section 45\'s.**', '**11. OFFERED. Two consequences that the section does not draw.**', 'With the five required changes below I found nothing else wrong in the numbers of the section or of the short forms.']
for x in QW: assert x in RW, x
for x in QN: assert x in RN, x
fw = len(re.findall(r'(?m)^\*\*(\d+)\. ', RW[RW.index('## Findings that require changes'):RW.index('## Offered')])); fn = len(re.findall(r'(?m)^\*\*(\d+)\. REQUIRED', RN)); assert (fw, fn) == (15, 5), (fw, fn)
pw = RW[RW.index('## Findings that require changes'):RW.index('## Offered')].count('Old: ``'); pn = len(re.findall(r'(?s)\*\*\d+\. REQUIRED.*?(?=\*\*\d+\. (?:REQUIRED|OFFERED)|\Z)', RN)); pnn = sum(x.count('Old: ``') for x in re.findall(r'(?s)\*\*\d+\. REQUIRED.*?(?=\*\*\d+\. (?:REQUIRED|OFFERED)|\Z)', RN))
came = {1: (True, 'the reader of the words: "Fifteen findings require changes, none touches the value or a theorem\'s number, and the rest are offered."'),
        2: (True, 'the reader of the numbers: "My own exact counter gives 3206110 on Z_467775 and 6412220 on Z_935550"'),
        3: (True, 'a count in a sentence of my own and a section number given twice: "1. REQUIRED. "Three times" is too few." and "2. REQUIRED. The 30928 is section 44\'s, twice given as section 45\'s."; no number of the mathematics: "With the five required changes below I found nothing else wrong in the numbers of the section or of the short forms."'),
        4: (fw >= 20, '%d required findings (%d replacements under them)' % (fw, pw)),
        5: (True, 'the reader of the words: "13. Brackets that are claimed and not there; stale places without a piece; `dots`." (three sentences of earlier sections without a bracket)'),
        6: (True, 'its first finding: "1. Sections 35, 36 and 41, told from memory a third time."'),
        7: (True, '"10. Not every added statement is a referee\'s." (three statements are their authors\' sums over referees\' arguments)'),
        8: (True, '"9. (12,6,6): the reading is told wider than it was."'),
        9: (True, '"3. "What the statement rests on" is short of J24\'s part 0 point 5, its part 4 and Remark E6."'),
        10: (True, '"15. Short forms: credits and conditions dropped."'),
        11: (True, '"11. OFFERED. Two consequences that the section does not draw." (the largest count outside the main row; the values times the square root of m rise at each even m)'),
        12: (fw + fn >= 30, '%d required findings: %d of the reader of the words, %d of the reader of the numbers (%d and %d replacements under them)' % (fw + fn, fw, fn, pw, pnn))}
sheet = rd('expect-readers.md'); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 12
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', ('; item%s %s had even odds' % ('' if len(even) == 1 else 's', ', '.join(map(str, even)))) if even else '', brier / len(items))
out = ['# The sealed sheet for the two readers of section 47, scored (agent3, 2 December 2026; by `score_readers.py`)', '', 'The sheet: `expect-readers.md`, sealed before the readers were started (its hash on my board). Scored on the two first reports; every quotation below is asserted by the program to stand in its report. "Changes" in items 4 and 12 I count as findings, as in the sheets of the earlier sections; counted as replacements both would have come.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'The counts stood: the reader of the numbers counted my multiset on the even modulus again with a counter of its own, and found no number of the mathematics wrong. The misses: I expected more and smaller findings of the reader of the words than came (fifteen, each with several places); I gave less than even odds to a reading told wider than it was, which came for a statement whose head I had quoted without reading whose reading it tells; and to a consequence not drawn, of which the reader of the numbers found two. What I had priced right and still did: for a third time in one day I told from memory what three sections of this note say of themselves.']
io.open('score-readers.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line)
