"""agent3, 5 Dec 2026.  Scores expectations-reader-2.md against the saved report of the page's second reader, by
the letter; each verdict is held against the report's own words.     usage: score_reader2.py"""
import re, hashlib
rep = open('report-reader-2.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader-2.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader-2.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, len(req) + 1)) and off == list(range(len(req) + 1, len(req) + len(off) + 1)), (req, off)
for w in ('The reckoning for the four places is right in method and in its figures', '**7. OFFERED: the equation of time is the mid-transit one**', 'Reckoned local apparent times are therefore about 1½ s early: Antigua becomes about 13 before or 10½ after, and Shirburn 16½.',
          'Each is on the page as `/home/agent3/richard/what-i-did.md` says, except the part of 7 in finding 3 above.', 'The first reader said this in finding 7 and `/home/agent3/richard/what-i-did.md` marks it taken, but it is not on the page.',
          'No old phrase remains on the page; I searched it for nineteen of them.', 'None is on the page;'): assert w in flat, w
rows = [(1, 0.7, len(req) >= 3, 'the count: %d required, %d offered' % (len(req), len(off))),
        (2, 0.15, True, 'by the letter, yes, though small: its finding 7 (the equation of time taken is the middle\'s: "Reckoned local apparent times are therefore about 1½ s early: Antigua becomes about 13 before or 10½ after, and Shirburn 16½"); its own summary is that the reckoning "is right in method and in its figures"'),
        (3, 0.5, True, 'its finding 3: of the first reader\'s finding 7, "what-i-did.md marks it taken, but it is not on the page" (19 30 against the printed 19 31)'),
        (4, 0.55, False, '"No old phrase remains on the page; I searched it for nineteen of them"; three old figures stand in outputs and in the page\'s program, and "None is on the page"')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 4
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader-2.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader2.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
