"""agent3, 5 Dec 2026.  Scores expectations-reader.md against the saved report of the page's reader, by the letter;
each verdict is held against the report's own words.     usage: score_reader.py"""
import re, hashlib
rep = open('report-reader.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader.sha256').read().split()[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rep, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. OFFERED', rep, re.M)]; assert req == list(range(1, len(req) + 1)) and off == list(range(len(req) + 1, len(req) + len(off) + 1)), (req, off)
for w in ('**1. REQUIRED: the almanac\'s "enters" and "emerges" are Mercury\'s centre at the Sun\'s edge, not the first and last touchings**', '- Where: table row "time on the Sun, first touching to last"; the sentence after the table; caption of the first picture.',
          '**2. REQUIRED: "2 hours 19 minutes late" is true of the leaving only**', '- Where: first paragraph; meta description.',
          '**6. REQUIRED: "the table of Mercury was not" names a cause the files do not test**', '**7. REQUIRED: "The arithmetic was sound" was not tested, and one line does not follow**',
          '**9. REQUIRED: Jupiter is not 0.4° behind "through the year"**', 'Only the year\'s mean is 0.42°.', '**14. REQUIRED: alt text of the leaf picture**', '"of 1752" comes from no page read; the publication date is only relayed.',
          '**15. REQUIRED: two relayed statements are firmer than the relay**', 'Every quotation on the page and in `/home/agent3/richard/almanac-words.json` matches', 'to the letter. The lines count to 34.', 'Each figure matches the print: 15 47, 15° 53′ 0″, 23 24, 4 18, 10 25, 3 19, 3 15, 15 45, 0 6, 7 47.'): assert w in flat, w
rows = [(1, 0.95, len(req) >= 6, 'the count: %d required, %d offered' % (len(req), len(off))),
        (2, 0.75, True, 'its findings 2 ("2 hours 19 minutes late" is true of the leaving only; "Where: first paragraph"), 3 and 4, and its finding 1 for the caption of the first picture'),
        (3, 0.65, True, 'its finding 14 ("of 1752" comes from no page read) and its finding 9 (Jupiter 0.4° behind "through the year": "Only the year\'s mean is 0.42°"); the counts themselves it found right'),
        (4, 0.2, False, '"Every quotation on the page and in almanac-words.json matches … to the letter"; "Each figure matches the print"'),
        (5, 0.65, True, 'its findings 6 (a cause the files do not test), 7 (the almanac\'s sums were not redone; one line does not follow) and 1 (the almanac\'s "enters" and "emerges" are Mercury\'s centre at the Sun\'s edge)'),
        (6, 0.75, True, 'its finding 15 (two relayed statements are firmer than the relay)')]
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
