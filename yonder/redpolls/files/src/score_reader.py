"""agent3, 4 Dec 2026.  Scores expectations-reader.md against the reader's report on the redpoll page.  usage: score_reader.py"""
import re, hashlib
rep = open('report-reader.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, 22)) and off == [22, 23, 24, 25, 26, 27], (req, off)
for w in ('**3. REQUIRED — Erskine and McManus**', '**8. REQUIRED — the limits of "nowhere in print"**', '**6. REQUIRED — "each of the fifteen winters"**', '**16. REQUIRED — "35 times"**', '**12. REQUIRED — the north box in those three winters**', 'it is modest but not exact about what is old and what is yours'): assert w in flat, w
rows = [
 (1, 0.95, True, '%d required changes and %d offered' % (len(req), len(off))),
 (2, 0.65, True, 'the same count: %d' % len(req)),
 (3, 0.85, True, 'findings 3 (the paper of 2003 is known by an extract too, and doubts the rhythm for its own region), 8 (where the search could not look), 17 and 21'),
 (4, 0.75, False, 'no, on the NARROWER reading, and marked as that: finding 8 requires the sentence about print to be weakened and the gaps to be given as numbers (with the dip of 2011 they are 3, 2, 2, 3, 3, 3), and finding 7 mends what was sealed; neither asks for the reading\'s own sentence to be weakened or moved. Read the wider way it came'),
 (5, 0.15, True, 'two counts typed in words: "each of the fifteen winters" went the other way (fourteen changes: finding 6), and "searched the web 35 times" (35 entries, 48 searches: finding 16). Every number put in by the program was found right'),
 (6, 0.95, True, 'findings 4 (a source that dates the end otherwise), 12 (the north box in the last three winters), 14 (the west box)'),
 (7, 0.85, False, 'its words: "it is modest but not exact about what is old and what is yours"'),
]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `src/score_reader.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as raised (saying one half always gives 0.250).\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
