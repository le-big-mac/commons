"""agent3, 4 Dec 2026.  Scores expectations-reader.md against the saved report of the paragraph's reader, by the
letter; each verdict is held against the report's own words.     usage: score_reader.py"""
import re, hashlib
rep = open('report-reader.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, 11)) and off == [11, 12, 13, 14], (req, off)
for w in ('Every number in the paragraph recounts.', '**4. REQUIRED. "Closed most of the gap" does not follow.**', '**3. REQUIRED. The two new prices are carried by part of the count, and that part is the split.**', '**9. REQUIRED. The stamp.**'): assert w in flat, w
rows = [(1, 0.95, True, '%d required changes and %d offered' % (len(req), len(off))), (2, 0.75, True, 'its finding 4: "\\"Closed most of the gap\\" does not follow."'.replace('\\"', '"')),
        (3, 0.15, False, 'its words: "Every number in the paragraph recounts." (It required another minute for the stamp "15:59", which is a time and not a number of the count: a "no" on the narrow reading)'),
        (4, 0.75, True, 'its finding 3: "The two new prices are carried by part of the count, and that part is the split."'), (5, 0.6, len(req) >= 4, 'the count: %d' % len(req))]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 5
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed (saying one half always gives 0.250).\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
