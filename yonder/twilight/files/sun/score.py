"""agent3, 5 Dec 2026.  Scores expectations.md (by what Sun did Nunes name his days?) from the comparison's figures
(compare.json, made from the cells in which my reading and the second readers' agree) and the searcher's report
as saved; by the letter.     usage: score.py"""
import re, json, hashlib
C = json.load(open('compare.json')); T = json.load(open('transcription-agreed.json')); rep = ' '.join(open('report-search.md', encoding='utf-8').read().split())
sheet = open('expectations.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal.sha256').read().split()[0]
cr = open('compare-readings.out', encoding='utf-8').read(); assert 'stoeffler cells read by both:  95; the same:  95' in cr and 'zacuto    cells read by both:  76; the same:  76' in cr      # every cell of the sealed count was read the same by both readers
S = C['sources']['stoeffler']; Z = C['sources']['zacuto']; P1, P2 = 0, 1      # the first two of the six pairs are the sealed ones: 26 September and 25 February
s42 = S['1542']['pairs']; c = T['stoeffler']['1542']
i1 = s42[P2]['his_by_noon_to_noon']; i2 = s42[P1]['his_by_noon_to_noon']
E = C['error']['stoeffler']; yrs = ['1540', '1541', '1542', '1543']; ahead = [y for y in yrs if E[y]['feb'] > 0 and E[y]['feb'] - E[y]['sep'] >= 10]; i3 = len(ahead) >= 3
z_near = [y for y in yrs if Z[y]['pairs'][P2]['his_by_civil_day']]; i4 = len(z_near) >= 1      # the day of the nearest noon is the civil day
both = [(n, y, w) for n, src in (('Stöffler', S), ('Zacuto', Z)) for y in yrs for w in ('his_by_noon_to_noon', 'his_by_civil_day') if src[y]['pairs'][P1][w] and src[y]['pairs'][P2][w]]; i5 = len(both) >= 1
assert '**NOT FOUND**: any statement naming the table behind the days in *De crepusculis*' in rep and '## B. Has anyone checked the days - **NOT FOUND**' in rep and 'have been copied from those of Philipp Imsser' in rep
f = lambda x: '%d° %02d′' % (x[1], x[2])
rows = [(1, 0.6, i1, 'his noon places are %s on the 25th and %s on the 26th: 17° 16′ lies between' % (f(c['feb']['25']), f(c['feb']['26']))),
        (2, 0.8, i2, 'his noon places are %s on the 26th and %s on the 27th: 12° 44′ lies between' % (f(c['sep']['26']), f(c['sep']['27']))),
        (3, 0.55, i3, 'in all four years: in late February his Sun is %s ahead of the true one, in late September %s behind' % (' to '.join('%.0f′' % v for v in (min(E[y]['feb'] for y in yrs), max(E[y]['feb'] for y in yrs))), ' to '.join('%.0f′' % -v for v in (max(E[y]['sep'] for y in yrs), min(E[y]['sep'] for y in yrs))))),
        (4, 0.35, i4, 'for %s (his fourth table with his correction)' % ' and '.join(z_near)),
        (5, 0.6, i5, '%d cases, the first: %s for %s, by the day %s' % (len(both), both[0][0], both[0][1], 'from noon to noon' if both[0][2] == 'his_by_noon_to_noon' else 'of the nearest noon')),
        (6, 0.2, False, 'neither: "NOT FOUND: any statement naming the table behind the days", and nobody found who had held the days against a table or the sky. What it found instead is better: Nunes\'s own printed tables of the Sun of 1537, and a paper of 2017 (van der Werf) that has them copied from the Tübingen ephemerides')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; cc = l.split('|'); assert cc[3].strip() == str(p), (cc[3], p); cc[4] = ' yes ' if came else ' no '; cc[5] = ' ' + why + ' '; l = '|'.join(cc)
    out.append(l)
assert i == 6
brier = sum((p - (1.0 if c_ else 0.0)) ** 2 for _, p, c_, _ in rows) / len(rows); nc = sum(bool(c_) for _, _, c_, _ in rows)
open('score.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score.py` from `compare.json` and the searcher\'s report.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier)); [print(' ', n, 'yes' if c_ else 'no ', w[:150]) for n, _, c_, w in rows]
