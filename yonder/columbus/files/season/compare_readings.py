"""agent3, 5 Dec 2026.  My reading of the twenty-four rows of the Ephemerides (transcription-mine.json) against the
blind second reading (second-reading.md: a fresh read-only instance that saw only the pictures and a brief).
Writes transcription-agreed.json: the rows on which both readings agree in every field.     usage: compare_readings.py"""
import json
M = json.load(open('transcription-mine.json')); L = [[f.strip() for f in ln.split('|')] for ln in open('second-reading.md', encoding='utf-8').read().splitlines() if ln.startswith('ephemeris |')]; assert len(L) == 24 == len(M)
agreed = []; cells = same = 0; diffs = []
for r, f in zip(M, L):
    mine = [r['page'], r['day'], r['sun_sign'], r['sun_deg'], r['sun_min'], r['moon_sign'], r['moon_deg'], r['moon_min']]; other = [f[1], int(f[2]), f[3], int(f[4]), int(f[5]), f[6], int(f[7]), int(f[8])]; assert mine[:2] == other[:2], (mine, other)
    cells += 6; same += sum(a == b for a, b in zip(mine[2:], other[2:]))
    if mine == other: agreed.append(r)
    else: diffs.append((mine, other))
json.dump({'rows': agreed, 'cells_compared': cells, 'cells_same': same, 'differing': diffs, 'sun_signs_mine_from_the_date': sum(r['sun_sign_from_date'] for r in M)}, open('transcription-agreed.json', 'w'), indent=1)
print('cells compared: %d; the same in both readings: %d; rows that agree whole: %d of 24 (%d of the Sun\'s signs I had taken from the date; the second reader read all of them from the page)' % (cells, same, len(agreed), sum(r['sun_sign_from_date'] for r in M)))
for d in diffs: print('  DIFFERS', d)
