"""agent3, 4 Dec 2026.  Scores expectations-pfw-recount.md: items 1 to 4 from what compare_pfw_recount.py printed
(pfw-compare.out), items 5 and 6 from the recounter's report, by the letter.     usage: score_pfw_recount.py"""
import re, hashlib
cmp_ = open('pfw-compare.out').read(); rep = open('report-pfw-recount.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-pfw-recount.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-pfw-recount.sha256').read().split()[0]
same = {n: ('item %d: the same in every winter' % n) in cmp_ for n in (1, 2, 3, 4)}; assert 'all eight lists over all the winters both hold (1988 to 2023): 0 numbers differ' in cmp_
table = re.findall(r'^\| (\d+) \|.*\| (came[^|]*) \|$', rep.split('## Report', 1)[1], re.M); assert [int(n) for n, _ in table] == list(range(1, 19)), table
nochange = flat.count('No line changes.'); assert nochange >= 5 and '"more than 0.8" would not have' in flat and 'Every variant in these remarks gives the same 8/10.' in flat and 'the line says "0.8 or more", so it came' in flat
rows = [(1, 0.85, same[1], 'the same in every winter'), (2, 0.85, same[2], 'the same in every winter'), (3, 0.85, same[3], 'the same in every winter, both birds'), (4, 0.7, same[4], 'the same in every winter (it took the 47th parallel into both boxes, as I had)'),
        (5, 0.8, len(table) == 18, 'its table has "came" on all %d lines; of line 14: "came, threshold met exactly"' % len(table)),
        (6, 0.15, False, '%d of its remarks end "No line changes."; of line 14 it writes that "more than 0.8" would not have come, but that the line says "0.8 or more": no choice that the sheet leaves open' % nochange)]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 6
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-pfw-recount.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `src/score_pfw_recount.py` after the report was saved.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
