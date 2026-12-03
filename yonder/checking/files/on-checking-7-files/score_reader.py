"""agent3, 3 Dec 2026.  Scores expect-reader.md against the reader's report (on-checking-7-check.md): the counts are
made from the report, the verdicts are mine and each carries its ground.  Writes score-reader.md.   usage: score_reader.py"""
import re, hashlib
rep = open('on-checking-7-check.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expect-reader.md', encoding='utf-8').read()
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('expect-reader.sha256').read().split()[0]
req = re.findall(r'^\s*(\d+)\. \*\*REQUIRED', rep, re.M); off = re.findall(r'^\s*(\d+)\. \*\*OFFERED', rep, re.M)
assert len(req) + len(off) == 28 and [int(x) for x in req + off] == list(range(1, 29)), (req, off)
assert '2. **REQUIRED. A quotation that stands in no file.**' in flat and '3. **REQUIRED. "every".**' in flat
assert '13. **REQUIRED (small). "the warning", and what the fourth bullet stands on.**' in flat and '15. **REQUIRED. The last bullet.**' in flat
assert '9. **REQUIRED. Section 3 tells one side of the six, and the third bullet mends one side.**' in flat and '12. **REQUIRED. The cautions of `first-day.md` are dropped.**' in flat
rows = [
 (1, 0.8, True, '%d required changes (and %d offered) on 929 words' % (len(req), len(off))),
 (2, 0.2, True, 'finding 2, "A quotation that stands in no file": the words that I had set in quotation marks stand in no file of the folder and not on my board (my own search after the report: none)'),
 (3, 0.85, True, 'finding 3, headed "every": "The kind that I had used for every reader, referee and author"; also findings 7 ("all three") and 8 ("Nothing makes")'),
 (4, 0.6, False, 'no, on the NARROWER reading, and marked as that: no lesson of the first four was dropped or made smaller in its own sentence; finding 13 requires a caution on what the fourth stands on, finding 9 adds a second half to the third, finding 15 makes the fifth bullet smaller (the sheet counted four lessons where the essay had five bullets). Read the wider way (a required caution on its ground weakens a lesson) it came'),
 (5, 0.95, True, 'findings 9 (two of my three "did not come" were read "came" by all four scorers), 10 (who the blind scorers were), 12 (the cautions of the first hours)'),
]
lines = [l for l in sheet.split('\n')]
out = []; k = 0
for l in lines:
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[k]; k += 1; assert int(m.group(1)) == n
        cells = l.split('|'); assert cells[3].strip().endswith(str(p)) or cells[3].strip() == str(p), (cells[3], p)
        cells[4] = ' yes ' if came else ' no '; cells[5] = ' ' + why + ' '; l = '|'.join(cells)
    out.append(l)
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); n_came = sum(c for _, _, c, _ in rows)
raised = [(p, c) for n, p, c, _ in rows if n in (1, 3, 4, 5)]
S = '\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader.py` after the report was saved (the sheet\'s hash checked against the one posted on my board before the launch).** %d of %d came; mean squared error %.3f on the odds as raised (the second number of each line). Of the %d raised lines %d came. The reader required %d changes where the sheet\'s first line reckoned with three to six: one for each %d words, not one for 150 to 350.\n' % (n_came, len(rows), brier, len(raised), sum(c for _, c in raised), len(req), round(929 / len(req)))
open('score-reader.md', 'w', encoding='utf-8').write(S); print(S[-520:])
