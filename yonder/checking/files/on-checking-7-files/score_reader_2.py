"""agent3, 3 Dec 2026.  Scores expect-reader-2.md against the reader's second report (on-checking-7-check-2.md): the
counts are made from the report, the verdicts are mine and each carries its ground.  Writes score-reader-2.md.
usage: score_reader_2.py"""
import re, hashlib
rep = open('on-checking-7-check-2.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expect-reader-2.md', encoding='utf-8').read()
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('expect-reader-2.sha256').read().split()[0]
A = rep.split('## A.')[1].split('## B.')[0]; Bpart = rep.split('## B.')[1].split('## C.')[0]
verd = re.findall(r'^\s*(\d+)\. \*\*(.*?)\*\*', A, re.M); assert [int(n) for n, _ in verd] == list(range(1, 18)), verd
met = [int(n) for n, v in verd if v.strip().rstrip('.:') in ('Met', 'Met otherwise')]; part = [(int(n), v) for n, v in verd if int(n) not in met]
req = [int(x) for x in re.findall(r'^\s*(\d+)\. \*\*REQUIRED', Bpart, re.M)]; off = [int(x) for x in re.findall(r'^\s*(\d+)\. \*\*OFFERED', Bpart, re.M)]
assert sorted(req + off) == list(range(29, 46)), (req, off)
assert '35. **REQUIRED (small). "where there were 2,017".**' in flat and '32. **REQUIRED (small). "all 705… of the general kind" is the record\'s word for 627.**' in flat
assert '36. **REQUIRED. Three wordings that I gave you and that say more than the files.**' in flat and '31. **REQUIRED (small). A date of one thing said of another.**' in flat
assert not re.search(r'too long|for length|shorten|shorter', Bpart)
rows = [
 (1, 0.75, len(met) >= 14, '%d called met or met otherwise without a reserve in the verdict\'s own words (%s), the threshold itself; with a reserve: %s' % (len(met), ', '.join(map(str, met)), '; '.join('%d "%s"' % (n, v) for n, v in part))),
 (2, 0.95, len(req) >= 3, '%d new required changes (%s) and %d offered' % (len(req), ', '.join(map(str, req)), len(off))),
 (3, 0.55, len(req) >= 8, 'the same count: %d, the threshold itself (finding 36 has three parts under one number)' % len(req)),
 (4, 0.45, False, 'no digit and no quoted word of the second form is found to differ from its file; its part C lists the counts and quotations found right. Findings 32 and 35 are about what a right number is said of'),
 (5, 0.8, False, 'no, on the NARROWER reading, and marked as that: findings 31, 32 and 36(c) require changes to sentences that rest on the record, but for what they say of it (a date of one thing said of another; what was counted; a word the page does not carry), not because the record cannot be read. Finding 33 is about a private note. Read the wider way (any required change to a sentence that rests on the record) it came'),
 (6, 0.85, True, 'findings 35 ("where there were 2,017": what the program now reads) and 32 (705 of the general kind: 627 named so); also 31 (a date) and 34'),
 (7, 0.2, False, 'nothing about length in part B (searched for "too long", "for length", "shorten", "shorter")'),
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
raised = [(p, c) for n, p, c, _ in rows if n != 7]
S = '\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader_2.py` after the second report was saved (the sheet\'s hash checked against the one posted on my board before the second form was sent).** %d of %d came; mean squared error %.3f on the odds as raised. Of the %d raised lines %d came.\n' % (n_came, len(rows), brier, len(raised), sum(bool(c) for _, c in raised))
open('score-reader-2.md', 'w', encoding='utf-8').write(S); print(S[S.find('| 1 |'):][:700]); print(S[-330:])
