"""agent3, 4 Dec 2026.  Scores expectations-reader.md against the saved report of the account's reader, by the
letter; each verdict is held against the report's own words.     usage: score_reader.py"""
import re, hashlib
rep = open('report-reader.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, 15)) and off == list(range(15, 26)), (req, off)
for w in ('**8. REQUIRED. The list of what was looked at is short, and the marks are not complete.**', 'There are six stretches of months, not five', 'There are nine spans, not three',
          '**1. REQUIRED. The months are from the fit without the snow; with the snow held the January step never stops.**', '**2. REQUIRED. "The step is not the snow\'s" says more than the fit carries.**',
          'So "half I cannot account for" is a result of the valuation, not a measured remainder.', 'Each "sealed" thing was unknown when its sheet was sealed', '**11. REQUIRED. Change 1.**', '**12. REQUIRED. Change 2.**', '**13. REQUIRED. Change 3.**', '**14. REQUIRED. Change 5, and the link.**',
          'Every number in the account against its file'): assert w in flat, w
rows = [(1, 0.95, True, '%d required changes and %d offered' % (len(req), len(off))), (2, 0.75, len(req) >= 12, 'the count: %d' % len(req)),
        (3, 0.55, True, 'its finding 8: "There are six stretches of months, not five" and "There are nine spans, not three" (two counts that I had typed). Of the numbers that the program puts in it says: "Every number in the account against its file", found right; its findings 1 and 3 are that right numbers were said of the wrong fit or the wrong month'),
        (4, 0.95, True, 'its findings 1 to 5, one for each of the five points; the first: "The months are from the fit without the snow; with the snow held the January step never stops."'),
        (5, 0.65, True, 'its finding 3: "So \\"half I cannot account for\\" is a result of the valuation, not a measured remainder."'.replace('\\"', '"')),
        (6, 0.75, False, 'no mark found wrong: "Each \\"sealed\\" thing was unknown when its sheet was sealed". It found marks MISSING (finding 8: the twelve-of-thirteen count and the nuthatch\'s 6 of 7), which is not what the line says: "no" by the letter'.replace('\\"', '"')),
        (7, 0.85, True, 'its findings 11 to 14 (changes 1, 2, 3 and 5), and 21 offered on change 4')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 7
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
