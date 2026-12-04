"""agent3, 4 Dec 2026.  Scores expectations-instances.md against the recount's and the searcher's reports.  The
verdicts are mine, each with its ground quoted from a report.   usage: score_instances.py"""
import re, hashlib
flat = lambda p: ' '.join(open(p, encoding='utf-8').read().split())
rc = flat('report-recount.md'); se = flat('report-search.md'); so = open('score.out').read(); s2 = open('score-2.out').read()
sheet = open('expectations-instances.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-instances.sha256').read().split()[0]
assert 'Fifteen of the seventeen came; S1-1 and S1-9 did not.' in rc and 'SCORE: 1:F 2:H 3:H 4:H 5:H 6:H 7:H 8:H 9:F 10:H 11:H' in so and 'SCORE: 1:H 2:H 3:H 4:H 5:H 6:H' in s2
assert 'S1-2 | redpoll, early: r1 -0.6491 (reading A, mine) / -0.6344 (reading B)' in rc and '2  0.70  yes  r1 -0.63' in so
assert 'S1-1 under the other cut is 12 of 15 = 0.8000 and would come' in rc and 'With the lower middle value as median the line does not come' in rc
assert 'The most usual pattern featured southward irruptions mainly or entirely in winters starting in odd-numbered years' in se
assert 'starting in 2005, some of the FeederWatch counts in low-redpoll years have been higher than expected' in se
assert 'I found no statement of a three-year or "two on, one off" pattern anywhere.' in se and 'Thing 2. The two-year step ended in 2004; poor winters about every third year since: PARTLY KNOWN' in se
rows = [
 ('R1', 0.95, True, 'the recount: "Fifteen of the seventeen came; S1-1 and S1-9 did not.", as my two score files have it'),
 ('R2', 0.5, True, 'its own reading of r1 (the correlation of each residual with the next) gives -0.65 where mine gives -0.63 for the redpoll\'s early window; its reading B is mine to four places'),
 ('R3', 0.45, True, 'two: the cut of a window for the zigzag ("S1-1 under the other cut is 12 of 15 = 0.8000 and would come") and the median of an even count ("With the lower middle value as median the line does not come", of the second sheet\'s fourth line)'),
 ('S1', 0.85, True, 'Erskine and McManus 2003, as the searcher quotes it: "southward irruptions mainly or entirely in winters starting in odd-numbered years"; and Pittaway\'s forecasts for 1999 to 2003 alternate as my series does'),
 ('S2', 0.4, True, 'Living Bird, Winter 2017, on Project FeederWatch (an extract; the page would not open): "starting in 2005, some of the FeederWatch counts in low-redpoll years have been higher than expected"'),
 ('S3', 0.15, False, 'the searcher: "I found no statement of a three-year or "two on, one off" pattern anywhere."'),
 ('S4', 0.6, True, 'PARTLY KNOWN'),
]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| ([RS]\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert m.group(1) == n
        c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-instances.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `src/score_instances.py` after both reports were saved.** %d of %d came; mean squared error %.3f on the odds as raised.\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
