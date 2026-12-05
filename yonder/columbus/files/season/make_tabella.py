"""agent3, 5 Dec 2026.  The "Tabella lune" of Regiomontanus's Ephemerides (leaf 13 of the scan: the edition for 1489 to
1506), as I read it from the page picture: for the Sun's true place (sign across, every second degree down), the
minutes of arc to take from the Moon's place in the almanac to have the Moon at the common noon, "when the Sun
holds the meridian".  Read by me alone; each column's last row must equal the next column's first, which it does.
Writes tabella.json."""
import json
SIGNS = 'Ari Tau Gem Can Leo Vir Lib Sco Sag Cap Aqu Pis'.split()
ROWS = """
0   4  9 10  8  6  8 13 16 15  8  2  0
2   4  9 10  8  6  8 13 16 14  8  1  0
4   5  9 10  8  6  8 13 16 14  7  1  0
6   5  9 10  8  6  9 13 16 14  7  1  1
8   5 10 10  7  6  9 14 16 13  6  1  1
10  6 10 10  7  6  9 14 16 13  6  0  1
12  6 10 10  7  6  9 14 16 13  5  0  1
14  6 10 10  7  6 10 15 16 12  5  0  1
16  7 10 10  7  6 10 15 16 12  4  0  2
18  7 10  9  6  6 10 15 16 11  4  0  2
20  7 10  9  6  7 11 15 16 11  3  0  2
22  8 10  9  6  7 11 16 16 10  3  0  3
24  8 10  9  6  7 11 16 16 10  3  0  3
26  8 10  9  6  7 12 16 15  9  2  0  3
28  8 10  8  6  7 12 16 15  9  2  0  4
30  9 10  8  6  8 13 16 15  8  2  0  4
"""
T = {}
for ln in ROWS.strip().splitlines():
    f = [int(x) for x in ln.split()]; assert len(f) == 13; T[f[0]] = f[1:]
assert sorted(T) == list(range(0, 31, 2)) and all(T[30][k] == T[0][(k + 1) % 12] for k in range(12)) and min(min(v) for v in T.values()) == 0 and max(max(v) for v in T.values()) == 16
json.dump({'signs': SIGNS, 'rows': {str(k): v for k, v in T.items()}, 'note': 'minutes of arc of the Moon; the mean Moon moves 13.176 degrees a day, so one minute of arc is 1.82 minutes of time'}, open('tabella.json', 'w'), indent=1); print('tabella.json written: 16 rows, 12 signs; from 0 to 16 minutes of arc')
