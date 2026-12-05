"""agent3, 5 Dec 2026.  My own reading of the year 1498 in Regiomontanus's Ephemerides (the edition for 1489 to
1506): every conjunction and opposition of the Sun and the Moon that the twelve pages of aspects print with hours
and minutes, and the Sun's and the Moon's degrees and minutes at four noons round each (the day before the printed
day, the printed day, the two days after), from the pictures looks/sunNNN.jpg and looks/stack-NN.jpg.  I read them
after the sheet was sealed and before the blind second reader was launched; I kept the reading off the disk until
that reader's report had come and was saved, and typed it here then, as I had read it.  Signs are not recorded:
the program finds them.  In May the conjunction's sign stands in the row of day 21 and its numbers in the row of
day 20; I took the day of the numbers, and the daily places bear it out.  Writes moons-mine.json.
A Moon: kind, month, day, hours, minutes; then four rows: day, the Sun's degrees and minutes, the Moon's degrees and minutes."""
import json
MOONS = """
full 01 7 21 26 | 6 25 52 1 56 | 7 26 54 15 24 | 8 27 55 29 10 | 9 28 56 13 10
new 01 22 0 54 | 21 11 8 29 14 | 22 12 9 11 33 | 23 13 10 23 47 | 24 14 11 5 50
full 02 6 8 44 | 5 26 18 8 2 | 6 27 19 22 15 | 7 28 19 6 44 | 8 29 19 21 23
new 02 20 18 37 | 19 10 21 20 41 | 20 11 21 2 42 | 21 12 21 14 38 | 22 13 21 26 33
full 03 7 18 15 | 6 25 16 1 6 | 7 26 16 15 45 | 8 27 15 0 27 | 9 28 14 15 12
new 03 22 12 6 | 21 10 3 23 38 | 22 11 2 5 29 | 23 12 0 17 21 | 24 12 59 29 12
full 04 6 2 35 | 5 24 39 9 25 | 6 25 37 24 8 | 7 26 36 8 46 | 8 27 34 23 15
new 04 21 4 13 | 20 9 11 26 14 | 21 10 9 8 11 | 22 11 6 20 12 | 23 12 4 2 17
full 05 5 10 32 | 4 22 37 3 6 | 5 23 35 17 40 | 6 24 32 1 57 | 7 25 30 16 3
new 05 20 19 23 | 19 6 57 17 3 | 20 7 54 29 7 | 21 8 51 11 31 | 22 9 48 24 1
full 06 3 18 54 | 2 20 16 26 51 | 3 21 13 11 1 | 4 22 10 24 51 | 5 23 7 8 24
new 06 19 6 33 | 18 5 27 20 25 | 19 6 24 3 9 | 20 7 21 16 3 | 21 8 18 29 14
full 07 3 4 41 | 2 18 46 4 2 | 3 19 43 17 19 | 4 20 40 0 21 | 5 21 37 13 9
new 07 18 17 4 | 17 3 3 11 57 | 18 4 1 25 8 | 19 4 58 8 34 | 20 5 55 22 19
full 08 1 16 26 | 31 16 28 26 40 | 1 17 25 9 23 | 2 18 23 21 58 | 3 19 21 4 19
new 08 17 2 32 | 16 1 53 17 26 | 17 2 51 1 26 | 18 3 49 15 38 | 19 4 47 0 8
full 08 31 6 53 | 30 15 29 1 6 | 31 16 27 13 18 | 1 17 26 25 21 | 2 18 25 7 21
new 09 15 11 38 | 14 0 11 10 17 | 15 1 10 24 40 | 16 2 9 9 15 | 17 3 8 23 58
full 09 29 23 44 | 28 14 2 22 29 | 29 15 2 4 19 | 30 16 1 16 13 | 1 17 1 28 4
new 10 14 20 53 | 13 29 1 3 27 | 14 0 2 18 12 | 15 1 2 2 57 | 16 2 2 17 41
full 10 29 18 14 | 28 14 8 25 9 | 29 15 9 7 1 | 30 16 9 18 53 | 31 17 10 0 48
new 11 13 6 52 | 12 29 22 11 53 | 13 0 23 26 34 | 14 1 24 11 5 | 15 2 25 25 27
full 11 28 12 54 | 27 14 40 27 44 | 28 15 42 9 46 | 29 16 43 21 55 | 30 17 44 4 10
new 12 12 18 2 | 11 29 0 5 43 | 12 0 2 20 6 | 13 1 3 4 14 | 14 2 5 18 6
full 12 28 6 16 | 27 15 24 0 50 | 28 16 25 13 22 | 29 17 27 25 59 | 30 18 28 8 50
"""
rows = []
for ln in MOONS.strip().splitlines():
    parts = [p.split() for p in ln.split('|')]; kind, mon, day, h, m = parts[0]; assert kind in ('new', 'full') and len(parts) == 5
    noons = []
    for p in parts[1:]:
        d, sd, sm, md, mm = [int(v) for v in p]; assert 1 <= d <= 31 and 0 <= sd < 30 and 0 <= sm < 60 and 0 <= md < 30 and 0 <= mm < 60; noons.append({'day': d, 'sun_deg': sd, 'sun_min': sm, 'moon_deg': md, 'moon_min': mm})
    assert noons[1]['day'] == int(day) and 0 <= int(h) < 24 and 0 <= int(m) < 60
    rows.append({'key': '1498-%s-%02d' % (mon, int(day)), 'kind': {'new': 'conjunction', 'full': 'opposition'}[kind], 'hour': int(h), 'minute': int(m), 'noons': noons})
assert len(rows) == 25 and len({r['key'] for r in rows}) == 25
json.dump({'note': "Every new and full Moon of 1498 and four noons round each, as I read them.", 'rows': rows}, open('moons-mine.json', 'w'), indent=1); print('Moons: %d; rows: %d' % (len(rows), 4 * len(rows)))
