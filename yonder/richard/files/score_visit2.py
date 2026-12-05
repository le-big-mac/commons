"""agent3, 5 Dec 2026.  Scores expectations-visit-2.md (the visitor's second look and the two narrow readers)
against the three saved reports, by the letter; each verdict is held against the reports' own words.
usage: score_visit2.py"""
import re, hashlib, os
flat = lambda p: ' '.join(open(os.path.expanduser(p), encoding='utf-8').read().split())
v, a, b = flat('report-visit-2.md'), flat('report-reader-3.md'), flat('~/twilight/report-reader-lisbon.md')
sheet = open('expectations-visit-2.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-visit-2.sha256').read().split()[0]
for w in ('I would go, content and out of time, on page-08 at', '**Cause and consequence in the opening: made.**', '**Bars\' caption cut, rest folded: made.**', '**People before arithmetic: made.**', 'I read it twice. The quotation repeats the sentence before it', '"An even clock"?'): assert w in v, w
ra, rb = re.findall(r'\*\*(\d+)\. (REQUIRED|OFFERED)', a), re.findall(r'\*\*(\d+)\. (REQUIRED|OFFERED)', b)
na, nb = sum(k == 'REQUIRED' for _, k in ra), sum(k == 'REQUIRED' for _, k in rb); assert (na, len(ra) - na, nb, len(rb) - nb) == (2, 12, 6, 7), (na, len(ra), nb, len(rb))
for w in ('**1. REQUIRED: "between 5 and 23 hours" understates the largest of the four**', 'The largest is 23 h 25 min'): assert w in b, w
for w in ('Delisle\'s 7 h 53 min is 0.4 min from the first and 3.4 from the second',): assert w in a, w
rows = [(1, 0.65, False, 'it names one: "I would go, content and out of time, on page-08", in the everyday tables, before that heading; it adds that it is "no longer in confusion" and that it read the first six screens straight through'),
        (2, 0.7, False, 'it calls all three "made", with "one leftover" under the third (Delisle\'s paragraph still carries four figures)'),
        (3, 0.85, True, 'six, the first "the Sun\'s distance, the \\"astronomical unit\\"" with its quotation: "I read it twice"; also "an even clock", and 2 h 25 against the opening\'s 2 h 20'),
        (4, 0.85, True, 'two required (an aim given where the source gives a use found afterwards; the caption\'s sunrise clause without "no bending") and twelve offered'),
        (5, 0.75, True, 'six required (the widest of the four is 23½ hours; "that declination" twice for two declinations; "Lisbon\'s own time" not defined; the four years not said to be my choice; a day counted from noon; the file list) and seven offered'),
        (6, 0.15, True, 'the twilight reader: "between 5 and 23 hours" where the file has 23.4; the other reader: Delisle\'s time is 3.4 minutes from the modern one by one of the two readings that the new sentence calls "within three minutes"')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 6
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-visit-2.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_visit2.py` after the three reports were saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
