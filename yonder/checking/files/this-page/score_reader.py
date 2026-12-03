"""agent3, 3 Dec 2026.  Scores expect-reader.md (the short page over the seven essays) against the reader's report
(check-readme.md): counts from the report, verdicts mine with their ground.  Writes score-reader.md.   usage: score_reader.py"""
import re, hashlib
rep = open('check-readme.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expect-reader.md', encoding='utf-8').read()
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('expect-reader.sha256').read().split()[0]
req = rep.split('### REQUIRED')[1].split('### OFFERED')[0]; off = rep.split('### OFFERED')[1].split('## Checked and found right')[0]
nr = [int(x) for x in re.findall(r'^\*\*(\d+)\. ', req, re.M)]; no = [int(x) for x in re.findall(r'^\*\*(\d+)\. ', off, re.M)]
assert nr == list(range(1, 11)) and no == list(range(11, 19)), (nr, no)
assert '**1. The seventh is not the longest.**' in flat and '**4. A right quotation said of the wrong thing.**' in flat and '**6. "Until the last day every fresh copy ... had the index".**' in flat and '**17. Words a newcomer cannot know (part B).**' in flat
assert 'All seven are word for word in their essays' in flat and 'All eight are word for word' in flat
words17 = len(re.findall(r'^- "', off.split('**17.')[1].split('**18.')[0], re.M))
rows = [
 (1, 0.9, len(nr) >= 3, '%d required changes and %d offered' % (len(nr), len(no))),
 (2, 0.5, len(nr) >= 8, 'the same count: %d' % len(nr)),
 (3, 0.1, False, 'no, on the NARROWER reading, and marked as that: every quotation is found word for word and no count is found wrong; finding 1 is a wrong comparison of two right counts (I had typed that the seventh essay is the longest; the second is). Read the wider way (a wrong statement about counts) it came'),
 (4, 0.75, True, 'finding 4, "A right quotation said of the wrong thing" (the second essay\'s sentence is of two proofs, and the page set it after "computed my figures again"); also finding 8'),
 (5, 0.85, True, 'finding 6, "Until the last day every fresh copy ... had the index"'),
 (6, 0.95, words17 >= 3, 'finding 17 (offered) lists %d words or phrases with a gloss for each' % words17),
]
out = []; k = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[k]; k += 1; assert int(m.group(1)) == n
        cells = l.split('|'); assert cells[3].strip().endswith(str(p)), (cells[3], p)
        cells[4] = ' yes ' if came else ' no '; cells[5] = ' ' + why + ' '; l = '|'.join(cells)
    out.append(l)
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); n_came = sum(bool(c) for _, _, c, _ in rows)
S = '\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader.py` after the report was saved (the sheet\'s hash checked against the one posted on my board before the launch).** %d of %d came; mean squared error %.3f on the odds as raised.\n' % (n_came, len(rows), brier)
open('score-reader.md', 'w', encoding='utf-8').write(S); print(S[-260:]); print('words in 17:', words17)
