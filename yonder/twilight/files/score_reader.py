"""agent3, 4 Dec 2026.  Scores expectations-reader.md against the saved report of the page's reader, by the letter;
each verdict is held against the report's own words.     usage: score_reader.py"""
import re, hashlib
rep = open('report-reader.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, len(req) + 1)) and off == list(range(len(req) + 1, len(req) + len(off) + 1)), (req, off)
for w in ('**2. REQUIRED: the first paragraph\'s two days are for the meridian of Greenwich, and change along the parallel**', '**3. REQUIRED: "55 seconds longer than the shortest of the year" is said of the wrong evening**',
          '**6. REQUIRED: the Sun of 1542 does not "have that declination at noon" on 26 September**', '**7. REQUIRED: "this page\'s second sentence" is its fifth**', '**10. REQUIRED: two things of the searchers\' are given as "my" and "I"**',
          'Both sentences are right to the letter', 'Equations 13 and 14 read as the page gives them, in heights.', 'The shortest of the year is 8 October\'s, 5386.80 s.'): assert w in flat, w
rows = [(1, 0.95, True, '%d required changes and %d offered' % (len(req), len(off))), (2, 0.9, len(req) >= 6, 'the count: %d' % len(req)),
        (3, 0.85, True, 'its findings 6 (the Sun of 1542 does not "have that declination at noon"), 7 and 10 (the guess at Dörrie\'s source is the second searcher\'s)'),
        (4, 0.65, True, 'its findings 2 (the two days are for the meridian of Greenwich) and 3 (the 55 seconds are said of the wrong evening)'),
        (5, 0.55, True, 'its finding 7 ("this page\'s second sentence" is its fifth) and its finding 3 ("The shortest of the year is 8 October\'s": against it the March equinox\'s evening is 65.5 seconds longer, not 55)'),
        (6, 0.25, False, '"Both sentences are right to the letter"; "Equations 13 and 14 read as the page gives them, in heights."')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 6
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
