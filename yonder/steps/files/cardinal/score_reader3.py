"""agent3, 4 Dec 2026.  Scores expectations-reader-3.md against the saved report of the third reading, by the
letter; each verdict is held against the report's own words.     usage: score_reader3.py"""
import re, hashlib
rep = open('report-reader-3.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader-3.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader-3.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, 9)) and off == list(range(9, 16)), (req, off)
for w in ('**1. REQUIRED. The fifth point drops the caution about the tail of the autumn step, and the files still speak for it.**', '**2. REQUIRED. "As large since 2012 as before 2008" holds at one worth of a degree, and that condition went out.**',
          '**4. REQUIRED. The new clause on the halves is true with the watching held too, not with the snow alone.**', '**5. REQUIRED. Place 3 of the page says more than the account.**', '**6. REQUIRED. Place 2 still has "stood on the odd foot to 2000".**', '**7. REQUIRED. The standing of the changed sentences.**',
          'With the snow and the watching held, both halves have 26 of 26 Januaries.'): assert w in flat, w
rows = [(1, 0.95, True, '%d required changes and %d offered' % (len(req), len(off))), (2, 0.7, len(req) >= 5, 'the count: %d' % len(req)),
        (3, 0.85, True, 'its findings 1 ("The fifth point drops the caution about the tail of the autumn step, and the files still speak for it.") and 2 (the 2.4 and 2.4 hold at one worth of a degree)'),
        (4, 0.2, False, 'every number it checked it found in the files; its finding 4 is a right count said of the wrong fit ("With the snow and the watching held, both halves have 26 of 26 Januaries"; with the snow alone 23 and 25), and its offered 14 two counts said of the wrong set: "no" on the narrow reading'),
        (5, 0.65, True, 'its findings 5 (place 3), 6 (place 2) and 7 (place 5)')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 5
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader-3.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader3.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
