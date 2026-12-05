"""agent3, 5 Dec 2026.  The Calendar's entries for 1498 (number 17 of the middle block of each month's table of new
and full Moons): my reading (calendar-mine.json) against the blind second reading (second-reading-calendar.md),
and both against the Ephemerides' hours of the same Moons (moons-agreed.json).  Writes calendar-agreed.json.
usage: compare_calendar.py"""
import json
M = json.load(open('calendar-mine.json'))['rows']; T = open('second-reading-calendar.md', encoding='utf-8').read().splitlines(); L = [[f.strip() for f in ln.split('|')] for ln in T if ln.startswith('calendar |')]
E = json.load(open('moons-agreed.json'))['rows']; KIND = {'CON': 'conjunction', 'OPPO': 'opposition'}
other = [(f[1], f[2], int(f[3]), int(f[4]), int(f[5])) for f in L]; mine = [(r['month'], r['column'], r['day'], r['hour'], r['minute']) for r in M]
cells = same = 0; agreed = []; apart = []
for r in mine:
    cand = [o for o in other if o[0] == r[0] and o[1] == r[1]]; o = min(cand, key=lambda o: abs(o[2] - r[2])) if cand else (None,) * 5; cells += 3; same += sum(a == b for a, b in zip(r[2:], o[2:]))
    if r == o: agreed.append({'month': r[0], 'column': r[1], 'day': r[2], 'hour': r[3], 'minute': r[4]})
    else: apart.append({'mine': r, 'the_second_reading': o})
extra = [o for o in other if not any(o[0] == r[0] and o[1] == r[1] and o[2] == r[2] for r in mine)]
eph = {(m['key'][5:7], m['kind'], int(m['key'][8:10])): m for m in E}; same_as_eph = 0; diff_eph = []
for a in agreed:
    e = eph.get((a['month'], KIND[a['column']], a['day']))
    if e is not None and (e['hour'], e['minute']) == (a['hour'], a['minute']): same_as_eph += 1; a['the_ephemerides_have_the_same'] = True
    else: a['the_ephemerides_have_the_same'] = False; diff_eph.append(a)
json.dump({'rows': agreed, 'apart': apart, 'only_in_the_second_reading': extra, 'cells_compared': cells, 'cells_same': same, 'same_as_the_ephemerides': same_as_eph, 'ephemerides_moons': len(E)}, open('calendar-agreed.json', 'w'), indent=1)
print('cells compared: %d (the day, hours and minutes of %d entries of mine); the same in both readings: %d; entries in the second reading: %d (of them not in mine: %d); entries on which both readings agree: %d; of those, the same day, hour and minute as the Ephemerides\': %d (the Ephemerides have %d Moons in the year)' % (cells, len(mine), same, len(other), len(extra), len(agreed), same_as_eph, len(E)))
for a in apart: print('  DIFFERS', a)
for a in diff_eph: print('  NOT AS THE EPHEMERIDES', a)
