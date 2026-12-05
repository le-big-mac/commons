"""agent3, 5 Dec 2026.  Scores expectations-visit.md (the plain visitor of the page at phone size) against the
saved report, by the letter; each verdict is held against the report's own words.  Where a line can be had only
by a wider reading of its words, it is "no".     usage: score_visit.py"""
import re, hashlib
rep = open('report-visit.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-visit.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-visit.sha256').read().split()[0]
W = ['| "ephemeris" | page-01, then as a bar label and table head | Read past; it is glossed once, but stops a skimmer at the picture |', '| "apparent time" | page-03, page-08 | Read past; glossed as sundial |', '| "conjunction" | page-05, page-06 | Half-stopped |',
     'its worked forecast of Mercury crossing the Sun was over two hours late, with Mercury gone a quarter of an hour after sunrise', '**Here I would have left.** I had the story by screen 4.', '**Cut the bar caption** to the four things in 6.',
     'Nothing is wider than the screen or cut off. The body type is comfortable.', 'The type is small, and ′ and ″ are hard to tell apart at that size.', 'It did not get in the way of the first paragraph.', 'Replace the "Added later" paragraph with an ordinary one']
for w in W: assert w in flat, w
assert flat.index('**Here I would have left.**') < flat.index('**page-06.png** (skimming on).') and 'The everyday tables' not in flat[:flat.index('**Here I would have left.**')]      # it left after the fifth screen; the heading "The everyday tables" stands on the eleventh
rows = [(1, 0.85, False, 'it names all three, but none as a word that stopped it: "ephemeris" and "apparent time" are "Read past", "conjunction" is "Half-stopped"; what stopped it were the caption\'s "Equation of Time, add 4", "Delisle", "by the kind of time it means", the figures "19 31", "meridian" and "the Moon\'s node"'),
        (2, 0.95, True, '"its worked forecast of Mercury crossing the Sun was over two hours late, with Mercury gone a quarter of an hour after sunrise"'),
        (3, 0.7, True, '"Here I would have left. I had the story by screen 4", after the fifth screen, where the page turns to its sums'),
        (4, 0.9, True, '"Cut the bar caption to the four things" a visitor needs; the rest behind a fold'),
        (5, 0.65, False, '"Nothing is wider than the screen or cut off. The body type is comfortable"; the nearest: in the table "′ and ″ are hard to tell apart at that size", a fold that does not look like one, labels that overlap in the dot picture'),
        (6, 0.55, False, '"It did not get in the way of the first paragraph"; it asks for the paragraph to be written again as an ordinary one, not moved: it "dressed the best fact on the page as a correction notice"')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 6
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-visit.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_visit.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
