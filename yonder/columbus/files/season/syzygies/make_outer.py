"""agent3, 5 Dec 2026.  My own reading of the two OUTER noons round each of the twenty-four new and full Moons in
Regiomontanus's Ephemerides: the day before the printed day and the second day after it, the Sun's and the Moon's
degrees and minutes, from the pictures second4/four-KEY.jpg.  I read them after the sheet expectations-four.md was
sealed and before the blind second reader was launched; I kept the reading off the disk until that reader's report
had come and was saved, and typed it here then, as I had read it.  One cell I did not give as printed: on 28
September 1494 the Sun's degrees stand as a dot and a 4 (the 1 has failed in the print), and I read 14, which the
rows beside it make certain; it is marked.  Writes outer-mine.json.
rows: the Moon's key, before or after, the day read, the Sun's degrees and minutes, the Moon's degrees and minutes."""
import json
ROWS = """
1489-12-07 before 6  24 4   4 34
1489-12-07 after  9  27 9   11 39
1490-06-02 before 1  19 15  29 39
1490-06-02 after  4  22 6   13 8
1490-11-26 before 25 12 34  23 31
1490-11-26 after  28 15 38  29 1
1493-04-01 before 31 20 1   2 30
1493-04-01 after  3  22 56  8 42
1494-03-21 before 20 9 2    21 16
1494-03-21 after  23 11 59  26 59
1494-09-14 before 13 29 10  5 20
1494-09-14 after  16 2 8    18 1
1497-01-18 before 17 7 19   19 44
1497-01-18 after  20 10 22  3 53
1500-11-05 before 4  21 45  3 28
1500-11-05 after  7  24 48  10 56
1501-05-02 before 1  20 0   28 49
1501-05-02 after  4  22 52  8 38
1502-10-15 before 14 0 4    9 21
1502-10-15 after  17 3 4    23 19
1504-02-29 before 28 18 52  29 49
1504-02-29 after  2  21 51  8 30
1505-08-14 before 13 29 16  14 31
1505-08-14 after  16 2 10   20 22
1489-12-21 before 20 8 26   14 40
1489-12-21 after  23 11 30  26 3
1490-06-17 before 16 3 29   15 16
1490-06-17 after  19 6 20   21 50
1490-11-11 before 10 27 16  0 9
1490-11-11 after  13 0 19   14 15
1493-04-15 before 14 3 35   9 35
1493-04-15 after  17 6 29   22 21
1494-03-07 before 6  25 15  10 8
1494-03-07 after  9  28 13  24 0
1494-09-29 before 28 14* 1  1 52
1494-09-29 after  1  16 59  7 49
1497-01-03 before 2  22 2   8 25
1497-01-03 after  5  25 6   14 15
1500-11-21 before 20 8 2    24 31
1500-11-21 after  23 11 6   7 31
1501-05-16 before 15 3 23   13 15
1501-05-16 after  18 6 15   21 28
1502-10-30 before 29 15 10  27 17
1502-10-30 after  1  18 13  3 18
1504-02-15 before 14 4 54   15 51
1504-02-15 after  17 7 54   25 7
1505-08-28 before 27 12 52  19 17
1505-08-28 after  30 15 47  2 46
"""
rows = []
for ln in ROWS.strip().splitlines():
    key, which, d, sd, sm, md, mm = ln.split(); star = sd.endswith('*'); sd = sd.rstrip('*'); assert which in ('before', 'after') and 0 <= int(sd) < 30 and 0 <= int(sm) < 60 and 0 <= int(md) < 30 and 0 <= int(mm) < 60
    rows.append({'key': key, 'which': which, 'day': int(d), 'sun_deg': int(sd), 'sun_min': int(sm), 'moon_deg': int(md), 'moon_min': int(mm), 'sun_deg_not_as_printed': star})
assert len(rows) == 48 and len({(r['key'], r['which']) for r in rows}) == 48
json.dump({'note': "The two outer noons round each of twenty-four new and full Moons, as I read them.", 'rows': rows}, open('outer-mine.json', 'w'), indent=1); print('outer rows: %d' % len(rows))
