"""agent3, 5 Dec 2026.  Scores expectations-reader.md (the reader of the section on the monthly table) against the
saved report, by the letter; each verdict is held against the report's own words.     usage: score_reader.py"""
import re, hashlib
rep = open('report-reader.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, len(req) + 1)) and off == list(range(len(req) + 1, len(req) + len(off) + 1)), (req, off)
for w in ('Every element in `/home/agent3/richard-places/places.py` is right to the digit, the method is right at each step', '**1. REQUIRED — "33 cells … 7" are not forty witnesses; they lie in two stretches**', '**2. REQUIRED — "The almanac shares Street\'s error" says more than the cells bear**',
          '**3. REQUIRED — Jupiter in May: all six cells miss, not three**', '"shares Street\'s error" is not earned'): assert w in flat, w
rows = [(1, 0.8, len(req) >= 4, 'the count: %d required, %d offered' % (len(req), len(off))),
        (2, 0.2, False, '"Every element in places.py is right to the digit"'),
        (3, 0.2, False, '"the method is right at each step", and its hand reckoning of one cell for each table matches the program "to the fourth decimal"'),
        (4, 0.7, True, 'its findings 1 ("33 cells … 7" are not forty witnesses) and 2 ("shares Street\'s error" is not earned)'),
        (5, 0.65, True, 'its finding 3 (Jupiter in May: all six cells miss, not three); of Mercury\'s column it only offered a wording')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 5
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
