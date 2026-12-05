"""agent3, 5 Dec 2026.  Scores expectations-search.md against the searcher's report as saved, by the letter; each
verdict is held against the report's own words.     usage: score_search.py"""
import re, hashlib
rep = open('report-search.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-search.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-search.sha256').read().split()[0]
for w in ('**Godfrey, Grew, the Leeds family, Taylor, Jerman, Ames, Sherman, Rittenhouse — NOT FOUND.** No page or search summary names the tables any of them used.', 'lent him Mayer\'s tables, Ferguson\'s astronomy, Leadbeater\'s lunar tables',
          '**FOUND — Leadbetter 1731**', 'Anno 1753, on Sunday, April 25th, in the Morning, Mercury will be seen to make a black Spot in the Sun\'s Body, according to the following Calculation.',
          '**NOT FOUND.** No page gives, in a historian\'s words, the Sun\'s eccentricity or Mercury\'s mean distance and eccentricity for Street, Halley or Leadbetter.', 'Street\'s solar eccentricity is 0.01732, taken from Horrocks.'): assert w in flat, w
rows = [(1, 0.5, False, 'by the letter, no: the one statement read on a page is a letter of 1791, quoted in an encyclopedia, that Banneker was "lent" "Mayer\'s tables, Ferguson\'s astronomy, Leadbeater\'s lunar tables"; of the makers named in the brief, "No page or search summary names the tables any of them used"'),
        (2, 0.2, False, '"Godfrey, Grew, … NOT FOUND"'),
        (3, 0.3, True, '"FOUND — Leadbetter 1731": A Treatise of Eclipses of the Sun and Moon (London, 1731), pp. 153 and 154, the transit of 1753 reckoned for London'),
        (4, 0.35, False, '"NOT FOUND. No page gives, in a historian\'s words, the Sun\'s eccentricity … for Street"; it gives 0.01732 as "Remembered only, not read here"')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        k, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == k; c = l.split('|'); assert float(c[3]) == p, (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 4
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-search.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_search.py` after the report was saved.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
