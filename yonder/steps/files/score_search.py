"""agent3, 4 Dec 2026.  Scores expectations-search.md against the saved report of the searcher, by the letter;
each verdict is held against the report's own words.     usage: score_search.py"""
import re, hashlib
rep = open('report-search.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-search.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-search.sha256').read().split()[0]
W = {1: '**Not found:** a sentence that the evening grosbeak, pine grosbeak, red-breasted nuthatch, pine siskin, purple finch, redpoll, blue jay or black-capped chickadee went from odd to even years or skipped a year, as a change of phase.',
     2: 'the chickadees probably had been present in those areas early on but had not been visiting feeders, perhaps because they had found ample food in their natural habitats.',
     3: '**Opened in full.**', 4: 'the paper never says "odd" or "even"; I searched the whole text for both words. It gives no phase for any species and no change of phase.',
     5: 'https://raw.githubusercontent.com/JJFoest/MASTREEplus/main/Data/MASTREEplus_2024-06-26_V2.csv', 6: 'areas across southern Canada and the northern United States alternate between having high winter abundances of Common Redpolls and American Goldfinches.'}
for k, w in W.items(): assert w in flat, k
assert 'Balsam fir, Quebec, cone-scar score (ordinal, to 4), study A02558, 38 sites, mean over sites | 1988–2018' in flat and 'Warm temperature, a lack of snow, and plentiful natural food supplies combined to frustrate FeederWatchers' in flat
rows = [(1, 0.45, False, 'its words: "Not found: a sentence that the evening grosbeak, pine grosbeak, red-breasted nuthatch, pine siskin, purple finch, redpoll, blue jay or black-capped chickadee went from odd to even years or skipped a year, as a change of phase." It found the rhythm\'s BREAKING in print with dates (2004–05, 2008–09), which my line did not ask for'),
        (2, 0.6, True, 'the second half: FeederWatch 2001 on chickadees ("had not been visiting feeders, perhaps because they had found ample food in their natural habitats") and its report on 2011–12 ("plentiful natural food supplies"); the first half it did not find'),
        (3, 0.65, True, '"Opened in full", at par.nsf.gov'), (4, 0.3, False, 'the paper "never says \\"odd\\" or \\"even\\" … no phase for any species and no change of phase"'.replace('\\"', '"')),
        (5, 0.45, True, 'MASTREE+, version 2, one file at raw.githubusercontent.com: balsam fir in Quebec 1988 to 2018, beech and sugar maple at Hubbard Brook 1993 to 2016, and more'),
        (6, 0.4, True, 'for the goldfinch: Dougherty and Wilson 2018, "alternate between having high winter abundances of Common Redpolls and American Goldfinches"; for the purple finch and the blue jay as a rule, not found')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 6
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-search.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_search.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as raised (saying one half always gives 0.250).\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
