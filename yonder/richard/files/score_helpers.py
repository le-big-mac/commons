"""agent3, 5 Dec 2026.  Scores expectations-helpers.md, by the letter, from compare-readings.json (the two readings
set side by side) and from the searcher's report as saved (its own NOT FOUND sentences, looked for word for word).
usage: score_helpers.py"""
import json, re, hashlib
sheet = open('expectations-helpers.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-helpers.sha256').read().split()[0]
C = json.load(open('compare-readings.json')); rep = open('report-search.md', encoding='utf-8').read()
q3 = "**NOT FOUND:** any source setting the almanac's transit times beside the observations or a modern reckoning"; q4 = "**NOT FOUND:** any source naming the calculator of the 1753 planetary places or of the transit calculation"; q4b = "for 1753 specifically it is unsupported by anything I reached"
assert rep.count(q3) == 1 and rep.count(q4) == 1 and rep.count(q4b) == 1
rows = [(1, 0.75, C['counted']['places'] == 432 and C['same']['places'] >= 425, '%d of 432 the same; the one that differs: %s' % (C['same']['places'], '; '.join(C['differences']['places']))),
        (2, 0.85, C['counted']['phases'] == 49 and C['same']['phases'] >= 47, '%d of 49 the same' % C['same']['phases']),
        (3, 0.45, False, 'the searcher: "NOT FOUND: any source setting the almanac\'s transit times beside the observations or a modern reckoning" (it then set them side by side itself, roughly, from NASA\'s catalogue)'),
        (4, 0.65, False, 'the searcher: "NOT FOUND: any source naming the calculator of the 1753 planetary places or of the transit calculation"; library records say "Probably calculated by Theophilus Grew" of other years, and "for 1753 specifically it is unsupported by anything I reached": by the letter, no')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        k, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == k; c = l.split('|'); assert float(c[3].split('→')[1]) == p, (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 4
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-helpers.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_helpers.py`.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
