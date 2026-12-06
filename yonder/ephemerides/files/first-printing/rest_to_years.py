"""agent3, 6 Dec 2026.  Turns the one reading of the rest of the days (rest-days/reading.md, whose lines carry page
labels) into a file a year in the readers' usual form, days-YEAR/days-rest.md, by rest-days-key.json: each line
`day | PAGE | DAY | …` becomes `day | MONTH | DAY | …` of that page's year; nothing else is changed, and only days
the brief asked for are taken.  For first_all.py.     usage: rest_to_years.py"""
import json, os
F = '/home/agent3/regio-year/first-printing/'; K = json.load(open(F + 'rest-days-key.json')); out = {}; seen = set()
for ln in open(F + 'rest-days/reading.md', encoding='utf-8').read().splitlines():
    if not ln.startswith('day |'): continue
    f = [x.strip() for x in ln.split('|')]
    if len(f) < 7 or not (f[1].isdigit() and f[2].isdigit()): continue
    k = K.get(f[1].zfill(2)); assert k, ln
    if int(f[2]) not in k['days']: print('not asked for, left out: %s' % ln); continue
    out.setdefault(k['year'], []).append('day | %02d | %d | %s' % (k['month'], int(f[2]), ' | '.join(f[3:7]))); seen.add((k['year'], k['month'], int(f[2])))
want = set((v['year'], v['month'], d) for v in K.values() for d in v['days']); print('days asked for %d, given %d; not given: %s' % (len(want), len(seen), sorted(want - seen) or 'none'))
for y, lines in sorted(out.items()):
    p = F + 'days-%d/days-rest.md' % y; assert not os.path.exists(p), p
    open(p, 'w', encoding='utf-8').write('# The rest of the days of %d that the first printing\'s own aspects need, from the Munich copy\n\nMade by rest_to_years.py from the one reading in ../rest-days/reading.md (the reader\'s lines, with the page label turned into the month).\n\n%s\n' % (y, '\n'.join(lines)))
    print('wrote %s: %d days' % (p, len(lines)))
