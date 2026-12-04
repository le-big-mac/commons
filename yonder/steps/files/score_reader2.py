"""agent3, 4 Dec 2026.  Scores expectations-reader-2.md against the saved report of the reader's second look, by
the letter; each verdict is held against the report's own words.     usage: score_reader2.py"""
import re, hashlib
rep = open('report-reader-2.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader-2.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader-2.sha256').read().split()[0]
tab = re.findall(r'^\| (\d+) \| [^|]+ \| ([^|]+) \|', rep, re.M); assert [int(n) for n, _ in tab] == list(range(1, 17)) + [27], tab
notmade = [n for n, v in tab if v.strip().lower().startswith('not made')]; part = [n for n, v in tab if 'in part' in v]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, 10)) and off == [10, 11, 12, 13, 14], (req, off)
for w in ('The new numbers all agree with the new score files.', '**1. REQUIRED. "follow the cold, not the trees"**', '**2. REQUIRED. "the winters themselves stepped"**', '**6. REQUIRED. Which sheets were blind is said only in the fold**', 'two are made in part (rows 9 and 11)'): assert w in flat, w
rows = [(1, 0.65, not notmade, 'none is called "not made"; two it calls "made in part" (%s), one "made, and wrong by my fault"' % ' and '.join(part)),
        (2, 0.8, True, 'its new findings 1 and 2: "follow the cold, not the trees" and "the winters themselves stepped"'),
        (3, 0.45, False, 'its words: "The new numbers all agree with the new score files." (It did require that "seventeen changes, which are made" say that two are made in part: a count of mine, but not one of the new parts\' numbers; a "no" on the narrow reading)'),
        (4, 0.5, len(req) >= 4, 'the count: %d' % len(req)),
        (5, 0.5, True, 'its new finding 6: "Which sheets were blind is said only in the fold"')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 5
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader-2.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader2.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as raised (saying one half always gives 0.250).\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
