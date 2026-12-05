"""agent3, 5 Dec 2026.  My own third look at rows of the daily table of 1498, typed from the pictures in looks/
(third-1..3: the rows where the Moon's column steps most unevenly; lot-1..4: twelve rows drawn by lot, seed 1498,
with their neighbours as the cut shows them) BEFORE I had looked at the two blind readers' values for the rows of
the lot.  The program holds them against days.json and prints one line a row.
usage: my_looks.py DAYS.json OUT.json"""
import sys, json
mine = """
third 10-21 7 4 28 49
third 01-28 18 14 22 50
third 02-12 3 21 20 43
third 02-13 . . 4 28
third 06-24 11 9 10 59
third 06-25 12 6 25 15
third 06-26 13 3 9 17
third 06-27 14 0 23 12
third 06-28 14 57 7 28
third 06-29 15 54 22 0
third 06-30 16 51 6 24
third 07-22 7 50 20 49
third 07-23 8 48 5 39
third 07-24 9 45 20 28
third 07-25 10 43 4 49
third 05-15 3 8 29 51
third 05-16 4 5 11 34
third 05-17 5 3 23 17
third 05-18 6 0 5 5
third 10-03 19 1 21 44
third 10-04 20 1 3 21
third 10-05 21 1 15 11
third 10-06 22 1 27 24
third 10-07 23 1 9 58
third 12-09 26 57 5 55
third 12-10 27 59 20 59
third 12-11 29 0 5 43
third 12-12 0 2 20 6
lot 02-02 23 17 26 49
lot 02-03 24 17 10 11
lot 02-04 25 18 23 57
lot 02-05 26 18 8 2
lot 02-26 17 20 13 33
lot 02-27 18 20 25 48
lot 02-28 19 19 8 31
lot 03-18 7 6 18 7
lot 03-19 8 5 0 4
lot 03-20 9 4 11 50
lot 03-21 10 3 23 38
lot 05-24 11 43 19 33
lot 05-25 12 40 2 52
lot 05-26 13 37 16 28
lot 05-27 14 34 0 11
lot 06-04 22 10 24 51
lot 06-05 23 7 8 24
lot 06-06 24 4 21 42
lot 06-07 25 1 4 43
lot 06-20 7 21 16 3
lot 06-21 8 18 29 14
lot 06-22 9 15 12 45
lot 06-23 10 12 26 41
lot 07-26 11 40 18 41
lot 07-27 12 38 2 30
lot 07-28 13 35 16 25
lot 08-14 29 57 20 19
lot 08-15 0 55 3 43
lot 08-16 1 53 17 26
lot 08-17 2 51 1 26
lot 08-19 4 47 0 8
lot 08-20 5 45 14 58
lot 08-21 6 43 0 0
lot 08-22 7 41 14 58
lot 08-23 8 40 29 31
lot 09-08 24 17 19 3
lot 09-09 25 16 2 2
lot 09-10 26 15 15 5
lot 09-11 27 14 28 22
lot 09-12 28 13 11 57
lot 10-27 13 7 13 28
lot 10-28 14 8 25 9
lot 10-29 15 9 7 1
lot 10-30 16 9 18 53
lot 12-13 1 3 4 14
"""
days = json.load(open(sys.argv[1])); by = {'%02d-%02d' % (r['month'], r['day']): r for r in days['rows']}
rows = []; cells = same = 0; apart = []
for line in mine.strip().splitlines():
    kind, key, sd, sm, md, mm = line.split(); r = by[key]
    for name, v in (('sun_deg', sd), ('sun_min', sm), ('moon_deg', md), ('moon_min', mm)):
        if v == '.': continue
        cells += 1
        if int(v) == r[name]: same += 1
        else: apart.append((key, name, int(v), r[name]))
    rows.append({'kind': kind, 'day': key, 'sun': None if sd == '.' else [int(sd), int(sm)], 'moon': [int(md), int(mm)]})
keys = sorted(set(r['day'] for r in rows))
print('rows I looked at: %d (days: %d); cells: %d; the same as the two blind readers: %d' % (len(rows), len(keys), cells, same))
for a in apart: print('APART', a)
json.dump({'rows': rows, 'cells': cells, 'same': same, 'apart': apart, 'days': keys}, open(sys.argv[2], 'w'), indent=0)
import os; print(sys.argv[2], os.path.getsize(sys.argv[2]), 'bytes')
