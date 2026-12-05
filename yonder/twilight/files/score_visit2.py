"""agent3, 5 Dec 2026.  Scores expectations-visit-2.md (the twilight page's second look, narrow reader and small
search) against the three saved reports, by the letter; each verdict is held against the reports' own words.
usage: score_visit2.py"""
import re, hashlib
flat = lambda p: ' '.join(open(p, encoding='utf-8').read().split()); v, r, q = flat('report-visit-2.md'), flat('report-reader-visit.md'), flat('report-search-3.md'); page = open('twilight.before-reader.html', encoding='utf-8').read()
sheet = open('expectations-visit-2.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-visit-2.sha256').read().split()[0]
for w in ('I read to the end of "Whose it is" and leave by choice at the heading "A note for Wikipedia\'s editors" (page-10)', '**Rule in words, formulas folded: made.**', '**Nunes remade: made.**', '**Signposts and table: made.**'): assert w in v, w
assert page.index('<h2>Nunes at Lisbon, 1542</h2>') < page.index("<h2>A note for Wikipedia's editors</h2>")
nr, no = len(re.findall(r'\*\*\d+\. REQUIRED', r)), len(re.findall(r'\*\*\d+\. OFFERED', r)); assert (nr, no) == (10, 11), (nr, no)
for w in ('**1. REQUIRED — "for a northern latitude" has left the open text of "The rule"**', 'Where: new lines 66–67 (both open paragraphs)', '"moves on northward below the horizon", "sets as far south of due west as it stands north of due west", with no condition', 'The new reasoning holds at every step and every new figure I could reckon is right.'): assert w in r, w
for w in ('**Yes: the remark is in print in its strong form from 1814 onward, so it is not new.**', 'Hence we have at the time of the shortest twilight sin A = sin A\' or the two azimuths are then the supplements of each other to 180°.'): assert w in q, w
rows = [(1, 0.55, True, 'it reads to the end of "Whose it is" and leaves "by choice" at the heading "A note for Wikipedia\'s editors", two sections after that heading: "I am no longer lost anywhere"'),
        (2, 0.35, True, 'all three "made"; under the second it still misses who Nunes was and finds the paragraph under the strip a screen long'),
        (3, 0.85, True, 'ten required, eleven offered: nearly all of them cautions, conditions and credits that had gone from the open text into folds ("for a northern latitude"; Stoll\'s part and Nunes\'s; "if it is counted"; what the 168 cases are; "How he counted his day I do not know"; that the page was corrected)'),
        (4, 0.65, True, 'its first: the condition "for a northern latitude" is wanted in both open paragraphs of "The rule", and it quotes two clauses of this one as standing "with no condition"; the reasoning itself it reckoned by hand and found right at every step'),
        (5, 0.55, True, 'in its strong form from 1814 on: Delambre ("les deux azimuts soient supplémens"), Brünnow 1865 ("the two azimuths are then the supplements of each other to 180°"), Stoll 1883 (a sentence that was already in my second search\'s report), and W. D. Lambert in 1907 with the reason as well'),
        (6, 0.2, False, 'none: "every new figure I could reckon is right"; what it found were things said of too little (the rule "takes two things" where it takes three; 7 March is 6 March in the leap year 1540)')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 6
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if x[2] else 0.0)) ** 2 for f, x in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-visit-2.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_visit2.py` after the three reports were saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
