"""agent3, 4 Dec 2026.  Scores expectations-reader-second-2.md against the saved report of the second look at the
second addition, by the letter; each verdict is held against the report's own words.     usage: score_reader_second2.py"""
import re, hashlib
rep = open('report-reader-second-2.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader-second-2.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader-second-2.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, len(req) + 1)) and off == list(range(len(req) + 1, len(req) + len(off) + 1)), (req, off)
for w in ('**1. REQUIRED. The rate is applied where it fails and left out where it fits.**', '**6. REQUIRED. A third reading is missing: something that holds the watcher and is not the birds.**', '- **The fifteen required changes:** all made. Not wholly right: 3 (finding 8), 11 (finding 15), 15 (finding 7), 2 for one sentence (finding 9).',
          '**8. REQUIRED. "Of the resident yard birds none reaches 12": the chickadee has 14 of 15 in the south (rule 2).**', 'Every number in the new section and the third short point agrees with its file.', 'The rate adds nothing sound and is used one-sidedly (finding 1).'): assert w in flat, w
rows = [(1, 0.95, True, '%d required changes and %d offered' % (len(req), len(off))), (2, 0.7, len(req) >= 6, 'the count: %d' % len(req)),
        (3, 0.7, True, 'its finding 1 ("The rate is applied where it fails and left out where it fits"); the sentence itself, it says, "follows from the signs alone"'),
        (4, 0.65, True, 'its finding 6 ("A third reading is missing"): the weather, people at home, what they read'),
        (5, 0.55, True, '"all made. Not wholly right: 3 (finding 8), 11 (finding 15), 15 (finding 7), 2 for one sentence (finding 9)"'),
        (6, 0.5, False, '"Every number in the new section and the third short point agrees with its file." Its finding 8 (the chickadee has 14 of 15 in the south where I wrote that no resident bird reaches 12) is a false "none", which I do not count as a number here')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 6
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader-second-2.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader_second2.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
