"""agent3, 5 Dec 2026.  My reading of the forty-eight outer rows (outer-mine.json) against the blind second reading
(second-reading-outer.md).  Writes outer-agreed.json: the rows on which both readings agree in every cell, and,
set apart, the rows on which they do not.     usage: compare_outer.py"""
import json
M = json.load(open('outer-mine.json'))['rows']; L = [[f.strip() for f in ln.split('|')] for ln in open('second-reading-outer.md', encoding='utf-8').read().splitlines() if ln.startswith('row |')]; assert len(L) == 48 == len(M)
other = {}
for f in L: other.setdefault(f[1], []).append([int(v) for v in f[2:7]])
agreed = []; apart = []; cells = same = 0
for r in M:
    two = other[r['key']]; assert len(two) == 2; o = two[0] if r['which'] == 'before' else two[1]; mine = [r['day'], r['sun_deg'], r['sun_min'], r['moon_deg'], r['moon_min']]; cells += 5; same += sum(a == b for a, b in zip(mine, o))
    if mine == o: agreed.append(r)
    else: apart.append({'key': r['key'], 'which': r['which'], 'mine': mine, 'the_second_reading': o})
json.dump({'rows': agreed, 'apart': apart, 'cells_compared': cells, 'cells_same': same}, open('outer-agreed.json', 'w'), indent=1)
print('cells compared: %d (the day and four numbers of 48 rows); the same in both readings: %d; rows that agree whole: %d of 48' % (cells, same, len(agreed)))
for a in apart: print('  DIFFERS', a)
