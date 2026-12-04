"""agent3, 4 Dec 2026.  Scores expectations-reader-2.md against the saved report of the reader's second look, by
the letter; each verdict is held against the report's own words.     usage: score_reader2.py"""
import re, hashlib
rep = open('report-reader-2.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader-2.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader-2.sha256').read().split()[0]
v = dict((int(n), w) for n, w in re.findall(r'^(\d+)\. \*\*(Made in part|Made, and more|Made, with the slip of S4|Made, with the link named|Made)\.?\*\*', rep, re.M)); assert sorted(v) == list(range(1, 15)), sorted(v)
plain = [n for n in v if v[n] in ('Made', 'Made, and more', 'Made, with the link named')]; part = [n for n in v if v[n] == 'Made in part']
tail = {n: re.search(r'^%d\. \*\*[^*]*\*\*(.*)$' % n, rep, re.M).group(1) for n in v}; clean = [n for n in plain if not re.search(r'\bS\d+', tail[n])]       # "Made" with no pointer to a new finding in its line
req = re.findall(r'^\*\*(S\d+)\. REQUIRED', rep, re.M); off = re.findall(r'^\*\*(S\d+)\. OFFERED', rep, re.M); assert req == ['S%d' % i for i in range(1, 11)] and off == ['S11', 'S12']
for w in ('**S1. REQUIRED. "The cold has not stepped since 2012" is true of the three months together, not of January or February.**', '**S2. REQUIRED. The three valuations.**', '**S3. REQUIRED. The two halves: the best pair is quoted, and the counts are missing.**',
          '**S4. REQUIRED. The twelve is a count of Novembers.**', '**S9. REQUIRED. The mark in place 2.**', '**S5. REQUIRED. The Novembers: two points at odds, a lost disclosure, cautions out of the account.**'): assert w in flat, w
assert part == [4, 5] and sorted(clean) == [1, 2, 7, 9, 13, 14], (part, clean)
rows = [(1, 0.5, False, 'two "made in part" (its findings 4 and 5)'),
        (2, 0.95, False, 'twelve are called "Made", but only %d without a reserve in the verdict\'s own line (%s); the other six carry a pointer to a new finding ("with the slip of S4", "Two side clauses slipped", and the like): "no" on the narrow reading' % (len(clean), ', '.join(map(str, sorted(clean))))),
        (3, 0.95, True, '%d further required changes and %d offered' % (len(req), len(off))), (4, 0.8, len(req) >= 6, 'the count: %d' % len(req)),
        (5, 0.95, True, 'S1 ("The cold has not stepped since 2012" is true of the three months together, not of January or February), S2 (the valuations set a worth from one fit against steps of another) and S3 (the best pair of the halves quoted)'),
        (6, 0.75, True, 'S4 (place 1) and S9 (the mark in place 2)'), (7, 0.7, True, 'S1 (point 5), S4 (point 4), S5 (points 2 and 3)')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 7
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader-2.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader2.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
