"""agent3, 5 Dec 2026.  My own reading of the printed eclipses, typed from the page pictures before any second
reader was launched and before any modern time but that of 1504 was reckoned.  Writes transcription-mine.json.
Calendar rows: leaf, box (1 to 6: upper row left to right, then lower row), year, body, day, month, hours, minutes,
half-duration hours, half-duration minutes, points (0 where no line of points is printed).
Zacuto rows: table, year, month, day, digits, feria, hours, minutes, end hours, end minutes."""
import json
CAL = """
28 1 1475 moon 22 3 6 42 1 47 0
28 2 1475 moon 14 9 19 9 1 45 0
28 3 1476 moon 10 3 7 24 1 45 0
28 4 1476 moon 3 9 11 40 1 46 0
28 5 1478 sun 29 7 1 59 0 56 9
28 6 1479 moon 3 7 15 56 1 53 0
29 1 1479 sun 12 12 23 47 1 2 7
29 2 1479 moon 28 12 12 50 1 44 0
29 3 1480 moon 21 6 21 40 1 31 8
29 4 1481 sun 28 5 6 23 0 43 3
29 5 1482 sun 17 5 7 42 0 55 5
29 6 1482 moon 26 10 5 57 1 39 11
30 1 1483 moon 22 4 10 31 1 47 0
30 2 1483 moon 15 10 14 38 1 51 0
30 3 1485 sun 16 3 4 35 1 0 0
30 4 1486 moon 18 2 5 41 1 47 0
30 5 1486 sun 5 3 17 43 1 0 9
30 6 1487 moon 7 2 15 49 1 46 0
31 1 1487 sun 20 7 2 6 0 51 7
31 2 1488 sun 8 7 17 30 0 41 4
31 3 1489 moon 7 12 17 41 1 45 0
31 4 1490 moon 2 6 10 6 1 55 0
31 5 1490 moon 26 11 18 25 1 47 0
31 6 1491 sun 8 5 3 18 1 5 9
32 1 1493 moon 1 4 13 58 1 49 0
32 2 1493 sun 10 10 2 38 1 4 8
32 3 1494 sun 7 3 4 12 0 44 4
32 4 1494 moon 21 3 14 38 1 46 0
32 5 1494 moon 14 9 19 45 1 48 0
32 6 1497 moon 18 1 6 38 1 46 0
33 1 1497 sun 29 7 3 2 0 36 3
33 2 1500 moon 5 11 14 2 1 37 10
33 3 1501 moon 2 5 17 49 1 52 0
33 4 1502 sun 30 9 19 45 1 7 10
33 5 1502 moon 15 10 12 20 1 1 3
33 6 1504 moon 29 2 13 36 1 46 0
34 1 1505 moon 14 8 8 18 1 43 0
34 2 1506 sun 20 7 3 11 0 29 2
34 3 1508 moon 12 6 17 22 1 53 0
34 4 1509 moon 2 6 11 11 1 26 7
34 5 1511 moon 6 10 11 52 1 40 0
34 6 1513 sun 7 3 1 33 0 59 7
35 1 1515 moon 29 1 15 20 1 47 0
35 2 1516 moon 19 1 6 0 1 45 0
35 3 1516 moon 13 7 11 39 1 42 0
35 4 1516 sun 23 12 3 59 0 40 3
35 5 1518 moon 24 5 11 22 1 34 9
35 6 1518 sun 7 6 17 54 1 6 11
36 1 1519 sun 23 10 4 37 0 58 6
36 2 1519 moon 6 11 6 26 1 50 0
36 3 1520 sun 11 10 5 26 0 47 3
36 4 1520 moon 25 10 16 57 1 2 3
36 5 1522 moon 5 9 12 17 1 44 0
36 6 1523 moon 1 3 8 30 1 48 0
37 1 1523 moon 25 8 15 16 1 47 0
37 2 1525 moon 4 7 10 12 0 50 2
37 3 1525 moon 29 12 10 8 1 44 0
37 4 1526 moon 18 12 10 31 1 48 0
37 5 1527 moon 7 12 10 54 0 58 3
37 6 1530 moon 7 10 12 12 1 50 0
"""
ZAC = """
sun 1493 10 10 9 5 0 0 1 20
sun 1502 9 30 8 6 17 28 19 12
sun 1506 7 20 3 2 1 49 3 3
sun 1513 3 7 4 1 23 49 1 9
sun 1518 6 7 10 2 18 22 19 17
sun 1524 1 23 9 2 3 12 4 6
moon 1494 9 14 17 1 17 5 2 33
moon 1497 1 18 17 4 3 50 7 18
moon 1500 11 5 13 5 10 17 13 30
moon 1501 5 2 19 1 15 33 19 6
moon 1502 10 15 14 7 10 15 12 9
moon 1504 2 29 16 5 10 47 14 13
moon 1505 8 14 15 5 5 42 9 6
moon 1508 6 12 23 2 15 21 19 0
moon 1509 6 2 7 7 9 29 2 3
moon 1511 10 6 13 2 9 11 2 25
moon 1514 1 29 16 2 14 20 16 3
moon 1515 1 19 15 7 5 0 6 42
moon 1516 7 13 14 1 10 0 12 30
moon 1519 11 6 20 1 5 50 6 48
moon 1522 9 5 15 6 11 22 12 4
moon 1523 3 1 17 1 7 30 9 14
"""
cal = []
for ln in CAL.strip().splitlines():
    f = ln.split(); assert len(f) == 11, ln
    cal.append(dict(leaf=int(f[0]), box=int(f[1]), year=int(f[2]), body=f[3], day=int(f[4]), month=int(f[5]), hours=int(f[6]), minutes=int(f[7]), half_h=int(f[8]), half_m=int(f[9]), points=int(f[10])))
zac = []
for ln in ZAC.strip().splitlines():
    f = ln.split(); assert len(f) == 10, ln
    zac.append(dict(table=f[0], year=int(f[1]), month=int(f[2]), day=int(f[3]), digits=int(f[4]), feria=int(f[5]), hours=int(f[6]), minutes=int(f[7]), end_h=int(f[8]), end_m=int(f[9])))
assert len(cal) == 60 and sum(r['body'] == 'moon' for r in cal) == 41 and len(zac) == 22
assert [(r['leaf'], r['box']) for r in cal] == [(l, b) for l in range(28, 38) for b in range(1, 7)]
eph = dict(year=1504, day=29, month=2, hours=13, minutes=36, half_h=1, half_m=46)
json.dump(dict(calendar=cal, zacuto=zac, ephemerides=eph), open('transcription-mine.json', 'w'), indent=1)
print('calendar: %d boxes, %d of the Moon; zacuto: %d rows, %d of the Moon; ephemerides: one box' % (len(cal), sum(r['body'] == 'moon' for r in cal), len(zac), sum(r['table'] == 'moon' for r in zac)))
