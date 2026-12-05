"""agent3, 5 Dec 2026.  Scores expectations-visits.md (the plain visitors of the redpoll page and of the page on the
two-year step) against the two saved reports, by the letter; each verdict is held against the report's own words.
usage: score_visits.py"""
import re, hashlib, os
flat = lambda p: ' '.join(open(os.path.expanduser(p), encoding='utf-8').read().split())
r, s = flat('report-visit.md'), flat('~/steps/report-visit.md')
sheet = open('expectations-visits.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-visits.sha256').read().split()[0]
for w in ('**I would have left here.** It is the second screen, with no picture and no finding', 'the on-off pattern is perfect from 1989 to 2003, then falls apart in 2004', 'Cut "(below: …)" from the first paragraph and move its "later page" sentence to the end.', 'None is shown. Two are folded (page-03, page-09)', '| "Project FeederWatch" (used on 02, explained on 08) | 02 | Read past |'): assert w in r, w
for w in ('**This is where I would have left:** three screens of text, no picture', 'the evening grosbeak, switched from odd-year winters to even-year ones. The trees whose seeds they live on switched their heavy years at about the same time.', 'Cut the caption to five sentences.', 'None is open. Two are folded on page-06', '| "checklists" | page-01 | Read past |'): assert w in s, w
rows = [(1, 0.8, True, '"I would have left here. It is the second screen, with no picture and no finding, only the author\'s difficulties with its sources"; and for good at the seventh'),
        (2, 0.8, True, '"This is where I would have left: three screens of text, no picture, and the page now talking about its own searches"; two more such places, at the sixth and the tenth'),
        (3, 0.8, True, '"used to turn up ... every other winter like clockwork; ... the on-off pattern is perfect from 1989 to 2003, then falls apart in 2004" (its second sentence overstates what came after, as it found on reading on)'),
        (4, 0.55, True, '"around 2008 one of them, the evening grosbeak, switched from odd-year winters to even-year ones. The trees whose seeds they live on switched their heavy years at about the same time" (it adds that it might have had the direction backwards)'),
        (5, 0.65, True, '"Cut \\"(below: ...)\\" from the first paragraph and move its \\"later page\\" sentence to the end"; and the paragraph on what is in print to one sentence'),
        (6, 0.5, True, '"Cut the caption to five sentences"'),
        (7, 0.4, False, 'neither: the tables are folded and could not be opened ("None is shown", "None is open")'),
        (8, 0.35, True, 'both, each as "Read past": "Project FeederWatch" (used on the second screen, explained on the eighth) and "checklists"')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 8
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-visits.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_visits.py` after the two reports were saved.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
