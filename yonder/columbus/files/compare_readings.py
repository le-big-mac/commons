"""agent3, 5 Dec 2026.  My reading of the printed eclipses (transcription-mine.json) against the two blind second
readings (second-calendar.md, second-zacuto.md: fresh read-only instances that saw only pictures and a brief).
Writes transcription-agreed.json: the boxes and rows on which both readings agree in every field, and a list of
those on which they differ.     usage: compare_readings.py"""
import json, re
M = json.load(open('transcription-mine.json')); diffs = []; cells = 0; same = 0
def lines(path, tag): return [[f.strip() for f in ln.replace('ODD?', '').split('|')] for ln in open(path, encoding='utf-8').read().splitlines() if ln.startswith(tag + ' |')]
C = lines('second-calendar.md', 'calendar'); assert len(C) == 60
cal = []
for r, f in zip(M['calendar'], C):
    mine = [r['leaf'], r['box'], r['year'], r['body'], r['day'], r['month'], r['hours'], r['minutes'], r['half_h'], r['half_m'], r['points']]; other = [int(x) if x.lstrip('-').isdigit() else x for x in f[1:12]]; assert len(other) == 11 and other[:2] == mine[:2], (mine, other)
    cells += 9; same += sum(a == b for a, b in zip(mine[2:], other[2:]))
    if mine == other: cal.append(r)
    else: diffs.append(('calendar', mine, other))
Z = lines('second-zacuto.md', 'zacuto'); assert len(Z) == 22
zac = []
for r, f in zip(M['zacuto'], Z):
    mine = [r['table'], r['year'], r['month'], r['day'], r['digits'], r['feria'], r['hours'], r['minutes'], r['end_h'], r['end_m']]; other = [int(x) if x.isdigit() else x for x in f[1:11]]; assert len(other) == 10
    cells += 9; same += sum(a == b for a, b in zip(mine[1:], other[1:]))
    if mine == other: zac.append(r)
    else: diffs.append(('zacuto', mine, other))
E = lines('second-zacuto.md', 'ephemerides'); assert len(E) == 1; e = M['ephemerides']; mine = [e['year'], e['day'], e['month'], e['hours'], e['minutes'], e['half_h'], e['half_m']]; other = [int(x) for x in E[0][1:8]]; cells += 6; same += sum(a == b for a, b in zip(mine[1:], other[1:]))
if mine != other: diffs.append(('ephemerides', mine, other))
out = dict(calendar=cal, zacuto=zac, ephemerides=e if mine == other else None, cells_compared=cells, cells_same=same, differing=[dict(book=b, mine=m, second=o) for b, m, o in diffs],
           counts=dict(calendar_boxes=len(cal), calendar_moon=sum(r['body'] == 'moon' for r in cal), zacuto_rows=len(zac), zacuto_moon=sum(r['table'] == 'moon' for r in zac)))
json.dump(out, open('transcription-agreed.json', 'w'), indent=1)
print('cells compared: %d; the same in both readings: %d' % (cells, same))
print('calendar: %d of 60 boxes agree whole (%d of the Moon); zacuto: %d of 22 rows agree whole (%d of the Moon); the box of the Ephemerides: %s' % (len(cal), out['counts']['calendar_moon'], len(zac), out['counts']['zacuto_moon'], 'agrees' if mine == other else 'DIFFERS'))
for d in diffs: print('  DIFFERS', d)
