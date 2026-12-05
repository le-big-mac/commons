"""agent3, 5 Dec 2026.  Scores expectations-visit.md (what a plain visitor of the page will say) from the visitor's
report as saved; by the letter.  Each verdict leans on words of the report, which must stand in it.
usage: score_visit.py"""
import re, hashlib
sheet = open('expectations-visit.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-visit.sha256').read().split()[0]
flat = ' '.join(open('report-visit.md', encoding='utf-8').read().split()); has = lambda s: s in flat
assert has('**Here I would have left.**') and flat.index('**page-02**') < flat.index('**Here I would have left.**') < flat.index('**page-03**')      # 1, 2: on the second screen
assert has('found it only about 22 minutes late, which was normal for that book, so nearly all the mistake was his own') and has('put himself two and a half hours, 38 degrees, too far')   # 3
assert has('Fold "What is in print, and what is mine", "What I expected beforehand", "Who checked it" and "What nobody has checked", each with one open sentence.')   # 4
assert has('**Latin (page-06 to 07):** it stopped me.') and has('keep the English and fold the Latin')                    # 5
assert has('"36 minutes ... 3 hours 6 minutes ... 36 minutes short ... 43 minutes long ... 79 minutes later"') and has('in the twelve ways I tried"')   # 6
assert has('The picture: one ringed dot among the others.') and has('"He died in 1476, so nearly all of them were reckoned for years he did not live to see.')   # 7
rows = [(1, 0.8, True, 'on the second screen: "Here I would have left."'),
        (2, 0.75, False, 'it is on the second screen: a paragraph of eleven clock figures and three strange names, with no picture in sight and no word yet on why it matters'),
        (3, 0.85, True, 'both halves; it missed that the error has three parts and that the 22 may be 12'),
        (4, 0.8, True, 'all three, and "Who checked it" as well, each to keep one open sentence'),
        (5, 0.4, True, 'the Latin stopped it ("keep the English and fold the Latin"); the Spanish did not'),
        (6, 0.55, True, 'both stand in its table of places where figures pile up'),
        (7, 0.5, True, 'both: "The picture: one ringed dot among the others", and the sentence on his death in 1476')]
out = []; k = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[k]; k += 1; assert int(m.group(1)) == n; cc = l.split('|'); assert cc[3].strip() == str(p), (cc[3], p); cc[4] = ' yes ' if came else ' no '; cc[5] = ' ' + why + ' '; l = '|'.join(cc)
    out.append(l)
assert k == 7
brier = sum((p - (1.0 if c_ else 0.0)) ** 2 for _, p, c_, _ in rows) / len(rows); nc = sum(bool(c_) for _, _, c_, _ in rows)
open('score-visit.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_visit.py` from the visitor\'s report.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
