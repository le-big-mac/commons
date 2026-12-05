"""agent3, 5 Dec 2026.  My own reading of Regiomontanus's Calendar of 1474 for the year 1498: in each month's table of
new and full Moons, every entry numbered 17 in the middle block (headed 1494), under CON and under OPPO: the day
(the row), hours and minutes, from the pictures looks/calNN.jpg.  January's two I read while learning the table's
layout, before the sheet expectations-calendar.md was sealed (it says so); the rest after it.  I kept the reading
off the disk until the blind second reader's report had come and was saved, and typed it here then, as I had read
it.  Writes calendar-mine.json.     rows: month, column, day, hours, minutes."""
import json
ROWS = """
01 OPPO 7 21 26
01 CON 22 0 54
02 OPPO 6 8 44
02 CON 20 18 37
03 OPPO 7 18 15
03 CON 22 12 6
04 OPPO 6 2 35
04 CON 21 4 13
05 OPPO 5 10 32
05 CON 20 19 23
06 OPPO 3 18 54
06 CON 19 6 33
07 OPPO 3 4 41
07 CON 18 17 4
08 OPPO 1 16 26
08 CON 17 2 32
08 OPPO 31 6 53
09 CON 15 11 38
09 OPPO 29 23 44
10 CON 14 20 53
10 OPPO 29 18 14
11 CON 13 6 52
11 OPPO 28 12 54
12 CON 12 18 2
12 OPPO 28 6 16
"""
rows = []
for ln in ROWS.strip().splitlines():
    mon, col, d, h, m = ln.split(); assert col in ('CON', 'OPPO') and 1 <= int(d) <= 31 and 0 <= int(h) < 24 and 0 <= int(m) < 60; rows.append({'month': mon, 'column': col, 'day': int(d), 'hour': int(h), 'minute': int(m)})
assert len(rows) == 25
json.dump({'note': "The Calendar's entries for 1498 (number 17 of the middle block), as I read them.", 'rows': rows}, open('calendar-mine.json', 'w'), indent=1); print('entries: %d' % len(rows))
