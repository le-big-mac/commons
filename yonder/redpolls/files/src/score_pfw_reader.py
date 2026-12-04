"""agent3, 4 Dec 2026.  Scores expectations-pfw-reader.md against the saved report of the reader of the feeder
parts, by the letter: a finding counts for a line where its Where or What names the sentence or the thing.
usage: score_pfw_reader.py"""
import re, hashlib
rep = open('report-pfw-reader.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-pfw-reader.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-pfw-reader.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED\.?\*\*', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, 17)) and off == list(range(17, 26)), (req, off)
def finding(n): return ' '.join(rep.split('**%d. ' % n, 1)[1].split('\n**%d. ' % (n + 1), 1)[0].split())
for n, w in ((2, 'The quotient of the two shares is told only for winters that were not poor.'), (3, '"Both counts are of presence … I trust the one with a fixed protocol"'), (5, 'Both cannot stand.'), (6, 'Plain counts give one in 118 (110 of 12,972) and one in 380 (46 of 17,480).'),
             (6, 'The text counts 36 winters; the table and picture hold 35.'), (15, 'A reader takes that CC0 for the licence of the files used.'), (8, 'Made stale by the insertion.'), (9, 'Both "only" are no longer true.')): assert w in finding(n), (n, w)
assert 'two kinds, with nothing between' not in flat and 'first "afterwards" bullet' in finding(6)
rows = [
 (1, 0.95, True, '%d required changes and %d offered' % (len(req), len(off))),
 (2, 0.65, True, 'findings 2 and 3: "The quotient of the two shares is told only for winters that were not poor"; "The quotient shows that the two shares moved apart, not which moved."'),
 (3, 0.55, False, 'no finding is about the claim; finding 6 names that bullet, but for its count of winters ("The text counts 36 winters; the table and picture hold 35."): a "no" on the narrow reading of my line'),
 (4, 0.55, True, 'finding 5 (the north box\'s factor given as "about 5" and as "about 4": "Both cannot stand.") and finding 6 ("one in 118 … and one in 380" by plain counts)'),
 (5, 0.6, True, 'finding 15: "A reader takes that CC0 for the licence of the files used."'),
 (6, 0.75, True, 'findings 8 and 9: "Made stale by the insertion."; "Both \\"only\\" are no longer true."'.replace('\\"', '"')),
 (7, 0.6, True, 'the count: %d' % len(req)),
]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 7
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-pfw-reader.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `src/score_pfw_reader.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as raised (saying one half always gives 0.250).\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
