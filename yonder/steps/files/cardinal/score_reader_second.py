"""agent3, 4 Dec 2026.  Scores expectations-reader-second.md against the saved report of the second addition's
reader, by the letter; each verdict is held against the report's own words.     usage: score_reader_second.py"""
import re, hashlib
rep = open('report-reader-second.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader-second.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader-second.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, len(req) + 1)) and off == list(range(len(req) + 1, len(req) + len(off) + 1)), (req, off)
W = {1: '**1. REQUIRED. The "watchers\' part" does not follow, and the sealed sheet said beforehand that it would not.**',
     4: '**4. REQUIRED. "The total of November records steps too" is mostly two leaps, and the six birds\' own records hardly step.**',
     5: '**5. REQUIRED. "Nine birds were on the sealed sheet" (rule 3).**',
     7: '**7. REQUIRED. "Made by other people" is not counted, and the sheet\'s own condition is dropped (rules 11, 15).**',
     10: '**10. REQUIRED. Two hunt figures are said of the wrong set (rule 4).**',
     14: '**14. REQUIRED. Short point 3 says more than was cut.**'}
for w in list(W.values()) + ['has nine lines on eight birds (the cardinal twice)', '4.2 is the north\'s alone; the south\'s is 4.52', 'So the rhythm is not a thing of FeederWatch\'s files or protocol alone.', 'Every number in the two tables and in the sealed tallies agrees with its file.']: assert w in flat, w
rows = [(1, 0.95, True, '%d required changes and %d offered' % (len(req), len(off))), (2, 0.8, len(req) >= 8, 'the count: %d' % len(req)),
        (3, 0.85, True, 'its finding 7 (for "not FeederWatch\'s own": "not a thing of FeederWatch\'s files or protocol alone") and its finding 4 (the total of records "is mostly two leaps")'),
        (4, 0.85, True, 'its findings 1 (the "watchers\' part" does not follow) and 14 (the third point "says more than was cut")'),
        (5, 0.2, True, 'its findings 5 (the sheet "has nine lines on eight birds" where I wrote of nine birds) and 10 (4.2 "is the north\'s alone; the south\'s is 4.52"); of the tables and the tallies it says: "Every number in the two tables and in the sealed tallies agrees with its file."')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 5
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader-second.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader_second.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
