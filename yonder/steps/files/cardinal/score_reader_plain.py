"""agent3, 4 Dec 2026.  Scores expectations-reader-plain.md against the saved report of the paragraph's reader, by
the letter; each verdict is held against the report's own words.     usage: score_reader_plain.py"""
import re, hashlib
rep = open('report-reader-plain.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader-plain.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader-plain.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, len(req) + 1)) and off == list(range(len(req) + 1, len(req) + len(off) + 1)), (req, off)
for w in ('**Verdict:** the paragraph should not be posted as it stands.', '**1. REQUIRED: "acorns ... tested and failed" was tested in another region, at four places, and only as want of acorns; fruit was "no sign"**', '"Not in the southern" claims more than the texts.'): assert w in flat, w
rows = [(1, 0.95, True, '%d required changes and %d offered: "the paragraph should not be posted as it stands"' % (len(req), len(off))), (2, 0.65, len(req) >= 3, 'the count: %d' % len(req)),
        (3, 0.65, True, 'its finding 1: the acorns were tested in another region, at four places, and only as want of acorns; fruit was "no sign"'),
        (4, 0.15, False, 'nearest: "Not in the southern" claims more than the texts (11 Novembers of 15, a sealed line that fell short); it says "claims more", not that the texts say the contrary')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 4
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader-plain.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader_plain.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
