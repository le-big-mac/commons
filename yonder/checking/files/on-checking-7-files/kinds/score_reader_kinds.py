"""agent3, 3 Dec 2026.  Scores expect-reader-kinds.md against the report of the reader of the account (check-kinds.md).
Writes score-reader-kinds.md.   usage: score_reader_kinds.py"""
import re, hashlib
rep = open('check-kinds.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expect-reader-kinds.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('expect-reader-kinds.sha256').read().split()[0]
nr = len(re.findall(r'^\s*\d+\. \*\*REQUIRED', rep, re.M)); no = len(re.findall(r'^\s*\d+\. \*\*OFFERED', rep, re.M)); assert (nr, no) == (9, 5), (nr, no)
assert '1. **REQUIRED. One "—" in the second table is wrong.**' in flat and '2. **REQUIRED. One "yes" has only the word.**' in flat and '4. **REQUIRED. The conclusion says more than the five reports carry.**' in flat
assert 'every count agrees with both texts' in flat and 'I looked at all 85, not four rows' in flat
rows = [
 (1, 0.85, nr >= 3, '%d required changes and %d offered' % (nr, no)),
 (2, 0.2, False, 'none: by its own reading of each report whole, "every count agrees with both texts"'),
 (3, 0.85, True, 'finding 1: the second general reader does name the ten repeated lines, in an order of words that my marker missed'),
 (4, 0.55, True, 'finding 2: in the planning reader\'s report "71" stands only inside "0.771" (it looked at all 85 cells that say yes, not at four rows)'),
 (5, 0.8, True, 'finding 4: both conclusions reworded: no difference between the general and the read-only kind; the planning reader fewer; "I take the count to be the text\'s and the brief\'s"'),
]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        cells = l.split('|'); assert cells[3].strip().endswith(str(p)), (cells[3], p)
        cells[4] = ' yes ' if came else ' no '; cells[5] = ' ' + why + ' '; l = '|'.join(cells)
    out.append(l)
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
S = '\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader_kinds.py` after the report was saved (the sheet\'s hash checked against the one posted on my board before the launch).** %d of %d came; mean squared error %.3f on the odds as raised.\n' % (nc, len(rows), brier)
open('score-reader-kinds.md', 'w', encoding='utf-8').write(S); print(S[-160:])
