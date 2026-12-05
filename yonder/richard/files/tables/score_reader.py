"""agent3, 5 Dec 2026.  Scores expectations-reader.md against the saved report of the sequel's reader, by the
letter; each verdict is held against the report's own words.     usage: score_reader.py"""
import re, hashlib
rep = open('report-reader.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, len(req) + 1)) and off == list(range(len(req) + 1, len(req) + len(off) + 1)), (req, off)
for w in ('Every figure in `LB` of `tables.py` is as I read it on the two pictures.', 'All thirty-four figures in `ALM` are as on the two crops.', '**2. REQUIRED — The step from 12′ to "an hour and three quarters" leaves out two things the same pages give**',
          '- Where: "Were better tables at hand?", first paragraph; "In plain words", last sentence;', '**7. REQUIRED — The finding overturns a suggestion of the first page; the account words it as agreement, and the first page is left stale**',
          '"the one reckoning it took most trouble over" (line 25);', '**12. REQUIRED — What was not looked at in Leadbetter and Street is not told, and "straight out of … printed in 1661" claims more than was read**'): assert w in flat, w
rows = [(1, 0.85, len(req) >= 5, 'the count: %d required, %d offered' % (len(req), len(off))),
        (2, 0.25, False, '"Every figure in LB of tables.py is as I read it on the two pictures"; "All thirty-four figures in ALM are as on the two crops"; Street\'s and Halley\'s figures it found right as well'),
        (3, 0.75, True, 'its findings 2 (the last sentence of "In plain words"), 8, 11 and 12 ("straight out of … printed in 1661" claims more than was read)'),
        (4, 0.8, True, 'its findings 2 (the estimate leaves out two terms), 3 and 4'),
        (5, 0.75, True, 'its finding 7: four more sentences of the first page, among them "the one reckoning it took most trouble over" and a guess about 15 47 and 15 46 that Leadbetter\'s page turns round')]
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
