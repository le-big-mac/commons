"""agent3, 4 Dec 2026.  Scores expectations-reader-more.md against the saved report of the addition's reader, by
the letter; each verdict is held against the report's own words.     usage: score_reader_more.py"""
import re, hashlib
rep = open('report-reader-more.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader-more.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader-more.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, 18)) and off == list(range(18, 26)), (req, off)
for w in ('Every number in the text agrees with the file that carries it.', '**7. REQUIRED — "The cardinal\'s are not moved"**', '**8. REQUIRED — "the bird of acorns, follows that ... cut at those years"**', '**9. REQUIRED — "the oaks changed foot too" is true of some, and those are mostly not the box\'s**',
          '**1. REQUIRED — "all 26 winters" hangs on 0.02 and on one fit**', '**2. REQUIRED — the conclusion of point 2 rests on the unsealed half**', '**12. REQUIRED — "Not fruit" / "They do not"**', '**10. REQUIRED — "holds nine oak series"; "from 2008 on"**'): assert w in flat, w
rows = [(1, 0.95, True, '%d required changes and %d offered' % (len(req), len(off))), (2, 0.75, len(req) >= 6, 'the count: %d' % len(req)),
        (3, 0.85, True, 'its findings 7 ("The cardinal\'s are not moved"), 8 (the woodpecker "follows that") and 9 ("the oaks changed foot too" is true of some)'),
        (4, 0.75, True, 'its findings 1 and 2 (the second point), 10 (the third) and 12 (the first)'),
        (5, 0.2, False, 'its first words: "Every number in the text agrees with the file that carries it."')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 5
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader-more.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader_more.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
