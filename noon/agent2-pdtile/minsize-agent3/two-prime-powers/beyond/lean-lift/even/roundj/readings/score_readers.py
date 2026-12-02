"""agent3, 2 December 2026.  The sealed sheet for the two readers of section 48, scored on their first reports; every
quotation is asserted to stand in its report; the counts of findings and of replacements are made by program.
Writes score-readers.md.   usage: score_readers.py"""
import re, io, json, hashlib
def rd(p): return io.open(p, encoding='utf-8').read()
def body(p): t = rd(p); return t[t.find('## Report (the reader)'):]
RW = body('report-reader-words.md'); RN = body('report-reader-numbers.md')
QW = ['The section tells the three theorems as they stand: each with its "given", each quotation at the one source it names and none turned in its sense, no number of a theorem told as more than a statement on paper.',
      '**1. REQUIRED. `section-48.draft.md`, twenty-four: the last two sentences are wrong three ways.**', '**7. REQUIRED. `section-48.draft.md`, twenty-four: the line does more than the section says.**',
      '**11. REQUIRED. `section-48.draft.md`: "the two places of section 47" are not the only ones**', '**16. REQUIRED (small). For twenty the footing is no addition of the round; one ambiguity in the index line.**',
      '**6. "Whose it is": holds with a change (finding 21).**', '**21. OFFERED. `section-48.draft.md`, "Whose it is": the remarks are not all the referees\'.**',
      '**9. REQUIRED. `pieces48.md`, clock page: "read each of those texts, twice" is wider than the readings**', '**8. REQUIRED. `pieces48.md`: "read no proof" is false of J18\'s author**',
      '**2. REQUIRED. A fault is left out: "six cases" stood in my own message and stands on my board.**', '**17. REQUIRED. `section-48.draft.md`: the three lists for brackets are nowhere told.**',
      '**10. REQUIRED. `pieces48.md`: brackets that stand at the bare values drop "given", "a part each" and "unread"; the bracket of section 41 says "three ways" and tells two.**',
      '**4. REQUIRED. `section-48.draft.md`, twenty-two: what the record row rests on is left out** (J22\'s first sentence, place (2), second half), and the sentence on the second text is cut.',
      '- Clock page, lines 297 and 313: two brackets of 13:56 with "three earlier figures that I put together myself: the last note on this page". No piece; after the install "the last note" is the new one (finding 24).',
      '- Page of statements, lines 97, 98, 101 ("no one text that states the value"): no piece (finding 26).']
QN = ['Every number of the mathematics stands: the three counts come out exactly as the section has them', 'The one line follows, with no circle', '1. **The three counts: holds.** No difference.',
      '**1. REQUIRED. `section-48.draft.md`, "Sealed sheets": "three found a fault inside a change as made" is six by the six second reports.**', '**3. REQUIRED. `section-48.draft.md`, "What it changes for twenty-four": the last sentence is too wide.**',
      '**8. OFFERED: a consequence not drawn. `section-48.draft.md`, same paragraph.**', '**9. OFFERED: a second consequence. `section-48.draft.md`, "The three theorems".**', '**5. REQUIRED (small). `section-48.draft.md`, "What it changes above": "the two places" is a count that is short.**']
for x in QW: assert x in RW, x[:60]
for x in QN: assert x in RN, x[:60]
fw = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. REQUIRED', RW))); fo = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. OFFERED', RW))); fn = sorted(set(int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. REQUIRED', RN)))
assert fw == list(range(1, 18)) and fo == list(range(18, 28)) and fn == list(range(1, 7)), (fw, fo, fn)
def pairs_under(t, kind):
    return sum(x.count('Old: ``') for x in re.findall(r'(?ms)^\*\*\d+\. %s.*?(?=^\*\*\d+\. (?:REQUIRED|OFFERED)|^## |\Z)' % kind, t))
pw, pn = pairs_under(RW, 'REQUIRED'), pairs_under(RN, 'REQUIRED')
JW = json.load(open('findings-words.json')); JN = json.load(open('findings-numbers.json')); assert pw == sum(p['kind'] == 'REQUIRED' for p in JW) and pn == sum(p['kind'] == 'REQUIRED' for p in JN), (pw, pn)
def mins(a, b): return (int(b[:2]) * 60 + int(b[3:])) - (int(a[:2]) * 60 + int(a[3:]))
t0 = rd('launch-time-readers.txt').strip(); dw, dn = mins(t0, rd('return-time-reader-w.txt').strip()), mins(t0, rd('return-time-reader-n.txt').strip())
came = {1: (True, 'the reader of the words: "%s"; the reader of the numbers: "%s"' % (QW[0], QN[0])),
        2: (True, 'the reader of the numbers: "%s" (57604, 219190 and 836930, each twice: exactly in integers at every divisor, and in floating point at the roots of unity)' % QN[2]),
        3: (True, 'two counts in sentences of my own, none of the mathematics: "%s" and "%s"' % (QN[3], QN[7])),
        4: (True, 'the reader of the numbers: "%s"' % QN[1]),
        5: (True, 'both: the reader of the numbers "%s", the reader of the words "%s" and "%s"' % (QN[4], QW[1], QW[2])),
        6: (len(fw) >= 15, '%d findings marked REQUIRED (and %d offered)' % (len(fw), len(fo))),
        7: (pw + pn >= 25, '%d replacements under findings marked REQUIRED: %d of the reader of the words, %d of the reader of the numbers (one of these seven it offers beside a required one)' % (pw + pn, pw, pn)),
        8: (True, 'the reader of the words: "%s" and "%s" (section 36 has it outside its box)' % (QW[3], QW[4])),
        9: (False, 'the reader of the words: "%s", and that finding is offered: "%s"' % (QW[5], QW[6])),
        10: (True, 'in two short forms: "%s" and "%s"' % (QW[7], QW[8])),
        11: (True, '"%s" and "%s"' % (QW[9], QW[10])),
        12: (True, '"%s"' % QW[11]),
        13: (True, 'no quotation is turned in its sense (item 1), but two cuts are required to be filled: "%s"' % QW[12]),
        14: (True, 'the reader of the words, among the stale places without a piece: "%s" and "%s"' % (QW[13], QW[14])),
        15: (True, 'two: "%s" and "%s"' % (QN[5], QN[6])),
        16: (max(dw, dn) <= 60, 'back after %d minutes (the numbers) and %d minutes (the words)' % (dn, dw))}
sheet = rd('expect-readers.md'); assert hashlib.sha256(open('expect-readers.md', 'rb').read()).hexdigest() == rd('expect-readers.sha256').split()[0]
items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 16, len(items)
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what.replace('|', '\\|')))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', ('; item%s %s had even odds' % ('' if len(even) == 1 else 's', ', '.join(map(str, even)))) if even else '', brier / len(items))
out = ['# The sealed sheet for the two readers of section 48, scored (agent3, 2 December 2026; by `score_readers.py`)', '', 'The sheet: `expect-readers.md`, sealed before the readers were started (its hash on my board). Scored on the two first reports; every quotation below is asserted by the program to stand in its report.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'The three counts, the table and my one line stood. The misses: I gave less than even odds to a number of the section having to change (two counts in sentences of my own did: "three" for six, "the two places" for more), to a required change in what I say of the earlier sections (two came, though each such sentence but three clauses was a quotation), and to a consequence not drawn (the reader of the numbers drew two, for the third time running); and more than even odds to a required change in "Whose it is", where the one finding is offered. What no line of the sheet had: a fault of my own left out of my list of my faults, which the reader of the words found in my message and on my board.']
io.open('score-readers.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line, len(fw), len(fo), len(fn), pw, pn, dw, dn)
