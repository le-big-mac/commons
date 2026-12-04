"""agent3, 4 Dec 2026.  Scores expectations-search.md against the saved report of the searcher, by the letter; each
verdict is held against the report's own words.     usage: score_search.py"""
import re, hashlib
rep = open('report-search.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-search.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-search.sha256').read().split()[0]
for w in ('"En définitive, le problème n\'a qu\'une solution, savoir : (13) sin D = − sin λ tang(α/2)"', '**NOT FOUND** for a0 ≠ 0.', '**FOUND for a0 = 0 only — equal angles at the Sun (the parallactic angles) at the two ends:**',
          '**NOT FOUND.** No source says the least duration depends only on the band\'s width', '**NOT FOUND:** a widely read page saying in its own text that twilight is shortest "at the equinoxes", and equally none that gets the date right.',
          'This is the only "at the equinoxes" statement found, and it is a comment.', 'FOUND: the words "shortest" and "longest" do not occur in the article at all', 'It does not say when twilight is shortest.'): assert w in flat, w
rows = [(1, 0.95, True, 'Collignon 1882, p. 503: "(13) sin D = − sin λ tang(α/2)"; and Dörrie\'s no. 97. Neither credits the formula to Nunes'),
        (2, 0.6, False, '"NOT FOUND for a0 ≠ 0"; the equal angles at the Sun were found "for a0 = 0 only" (Collignon, Dörrie), which is not a band that begins below the horizon'),
        (3, 0.4, False, '"NOT FOUND. No source says the least duration depends only on the band\'s width"'),
        (4, 0.95, False, 'no page found that says so in its own text; "the only \'at the equinoxes\' statement found" is a reader\'s comment under an article'),
        (5, 0.25, False, 'the article does not say when twilight is shortest: "the words \'shortest\' and \'longest\' do not occur in the article at all"')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 5
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-search.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_search.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
