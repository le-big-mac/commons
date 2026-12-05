"""agent3, 5 Dec 2026.  Scores expectations-visit.md (the plain visitor of the twilight page) against the saved
report, by the letter; each verdict is held against the report's own words.     usage: score_visit.py"""
import re, hashlib
rep = ' '.join(open('report-visit.md', encoding='utf-8').read().split()); page = open('twilight.html', encoding='utf-8').read()
sheet = open('expectations-visit.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-visit.sha256').read().split()[0]
for w in ('I would have left at "The rule" (page-03), where a formula runs off the screen', 'is shortest not on the equinox but about two weeks to the winter side of it (around 5 March and 8 October at 40° north), though there the difference is under a minute', '**Formula 1 (page-03):** cut off at the right, with no sign that it scrolls. I did not want it, and it stopped me.',
          'Fold the grey "What this rests on, and what it does not." and the Collignon paragraph (page-11/12).', '"That is this page\'s "it hardly matters", 484 years earlier." (page-08/09): the best sentence on the page.', '"How he counted his day I do not know." (page-09).'): assert w in rep, w
h = [m.start() for m in re.finditer(r'<h2>', page)]; sec = lambda needle: re.search(r'<h2>(.*?)</h2>', page[max(x for x in h if x < page.index(needle)):]).group(1)
assert sec('What this rests on, and what it does not.') == 'Whose it is' and sec('Collignon') == 'Whose it is' and sec('484 years earlier') == 'Nunes at Lisbon, 1542' and sec('How he counted his day I do not know.') == 'Nunes at Lisbon, 1542'
rows = [(1, 0.7, True, '"I would have left at \'The rule\' (page-03), where a formula runs off the screen, before the three things most worth retelling"; and a second time at the long paragraphs on Nunes'),
        (2, 0.85, True, 'the third screen'),
        (3, 0.85, True, '"is shortest not on the equinox but about two weeks to the winter side of it (around 5 March and 8 October at 40° north), though there the difference is under a minute"; it adds that "winter side" was its own inference'),
        (4, 0.65, True, '"Formula 1: cut off at the right, with no sign that it scrolls. I did not want it, and it stopped me"; its first change: "Put \'The rule\' into words and fold the formulas"'),
        (5, 0.5, True, 'two paragraphs of "Whose it is" to be folded (the grey one on what it rests on, and the one on Collignon); the note for Wikipedia\'s editors it would skip and leaves alone'),
        (6, 0.4, True, 'three: "484 years earlier" ("the best sentence on the page"), "How he counted his day I do not know", and the strip of the old book')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 6
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-visit.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_visit.py` after the report was saved.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
