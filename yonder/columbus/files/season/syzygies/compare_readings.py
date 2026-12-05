"""agent3, 5 Dec 2026.  My reading of the twelve new Moons (hours-mine.json, transcription-mine.json) against the
blind second reading (second-reading.md: a fresh read-only instance that saw only the pictures and a brief, and
found the row of each conjunction itself).  Writes transcription-agreed.json and hours-agreed.json: the rows on
which both readings agree in every field.     usage: compare_readings.py"""
import json
M = json.load(open('transcription-mine.json')); HM = json.load(open('hours-mine.json'))['rows']; T = open('second-reading.md', encoding='utf-8').read().splitlines()
L = [[f.strip() for f in ln.split('|')] for ln in T if ln.startswith('ephemeris |')]; N = [[f.strip() for f in ln.split('|')] for ln in T if ln.startswith('newmoon |')]; assert len(L) == 24 == len(M) and len(N) == 12 == len(HM)
agreed = []; hagreed = []; cells = same = 0; diffs = []
for h, f in zip(HM, N):
    mine = [h['page'], h['day'], h['hour'], h['minute']]; other = [f[1], int(f[2]), int(f[3]), int(f[4])]; assert mine[0] == other[0], (mine, other); cells += 3; same += sum(a == b for a, b in zip(mine[1:], other[1:]))
    if mine == other: hagreed.append(h)
    else: diffs.append((mine, other))
for r, f in zip(M, L):
    mine = [r['page'], r['day'], r['sun_sign'], r['sun_deg'], r['sun_min'], r['moon_sign'], r['moon_deg'], r['moon_min']]; other = [f[1], int(f[2]), f[3], int(f[4]), int(f[5]), f[6], int(f[7]), int(f[8])]; assert mine[0] == other[0], (mine, other)
    cells += 7; same += sum(a == b for a, b in zip(mine[1:], other[1:]))
    if mine == other: agreed.append(r)
    else: diffs.append((mine, other))
json.dump({'rows': agreed, 'cells_compared': cells, 'cells_same': same, 'differing': diffs, 'sun_signs_mine_from_the_date': sum(r['sun_sign_from_date'] for r in M)}, open('transcription-agreed.json', 'w'), indent=1)
json.dump({'note': "The hours of the twelve new Moons on which my reading and the blind second reading agree.", 'rows': hagreed}, open('hours-agreed.json', 'w'), indent=1)
print('cells compared: %d (the day, hours and minutes of 12 new Moons; the day, two signs and four numbers of 24 rows); the same in both readings: %d; rows that agree whole: %d of 24, new Moons that agree whole: %d of 12 (%d of the Sun\'s signs I had taken from the date; the second reader read all of them from the page)' % (cells, same, len(agreed), len(hagreed), sum(r['sun_sign_from_date'] for r in M)))
for d in diffs: print('  DIFFERS', d)
