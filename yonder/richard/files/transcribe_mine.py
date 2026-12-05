"""agent3, 5 Dec 2026.  My own reading of the head of each month's second page in "Poor Richard improved" for 1753
(crops/head-MM-mon.png, cut from the scan at the Internet Archive): the Moon's phases, the node, and the table
"Planets Places".  Typed by me from the pictures; a second reading by a fresh instance is in transcription-second.json
and compare_readings.py sets the two side by side.  Writes transcription-mine.json.
A place is written as a sign (0 = Aries ... 11 = Pisces) and a whole degree; in the table a sign's mark stands at
the column's head and again wherever the planet enters another sign.  FLAGS name the cells I could not read
cleanly or that the printer seems to have set wrongly.     usage: transcribe_mine.py"""
import json
SIGN = dict(Ar=0, Ta=1, Ge=2, Cn=3, Le=4, Vi=5, Li=6, Sc=7, Sg=8, Cp=9, Aq=10, Pi=11)
BODIES = ['sun', 'saturn', 'jupiter', 'mars', 'venus', 'mercury']
# month: (phases, node, head signs, rows).  A phase is (name, day, hour on the 24-hour clock, the words as printed).
# A row is (day, [six cells], Moon's latitude as printed); a cell is a degree, or (sign, degree) where a sign's mark stands in the cell.
T = {
 1: ([('new', 4, 8, '8 mor.'), ('first', 12, 12, 'at noon'), ('full', 19, 10, '10 mor.'), ('last', 26, 4, '4 mor.')], [(12, 'Sc', 12), (22, 'Sc', 11), (31, 'Sc', 10)], ['Cp', 'Sg', 'Cn', 'Sg', 'Aq', 'Cp'],
     [(1, [12, 29, 11, 7, 15, 26], 'N 2'), (6, [17, 30, 10, 11, 21, 24], '5'), (12, [23, ('Cp', 0), 9, 15, 29, 19], '2'), (17, [28, 1, 8, 19, ('Pi', 5), 14], 'S 4'), (22, [('Aq', 3), 1, 8, 22, 11, 13], '4'), (27, [8, 2, 7, 26, 17, 15], 'N 1')]),
 2: ([('new', 3, 3, '3 mor.'), ('first', 10, 24, '12 aft.'), ('full', 17, 15, '3 aft.'), ('last', 24, 19, '7 aft.')], [(12, 'Sc', 9), (22, 'Sc', 8), (28, 'Sc', 7)], ['Aq', 'Cp', 'Cn', 'Cp', 'Pi', 'Cp'],
     [(1, [13, 2, 7, 0, 23, 19], 'N 5'), (6, [18, 3, 7, 3, 29, 24], '4'), (12, [24, 3, 6, 7, ('Ar', 6), ('Aq', 0)], 'S 3'), (17, [29, 4, 6, 11, 12, 7], '5'), (22, [('Pi', 4), 4, 6, 14, 17, 14], '0'), (27, [9, 4, 6, 18, 23, 22], 'N 4')]),
 3: ([('new', 4, 23, '11 aft.'), ('first', 12, 10, '10 mor.'), ('full', 19, 1, '1 mor.'), ('last', 26, 12, 'at noon')], [(12, 'Sc', 7), (22, 'Sc', 6), (31, 'Sc', 6)], ['Pi', 'Cp', 'Cn', 'Cp', 'Ar', 'Pi'],
     [(4, [14, 5, 6, 22, 29, 0], 'N 4'), (9, [19, 5, 6, 26, ('Ta', 4), 9], 'S 1'), (12, [22, 5, 6, 28, 7, 15], '4'), (17, [27, 5, 6, ('Aq', 2), 12, 25], '4'), (22, [('Ar', 2), 5, 7, 6, 17, ('Ar', 6)], 'N 1'), (27, [7, 6, 7, 19, 23, 16], '5')]),
 4: ([('new', 3, 14, '2 aft.'), ('first', 10, 17, '5 aft.'), ('full', 17, 14, '2 aft.'), ('last', 25, 8, '8 mor.')], [(12, 'Sc', 6), (22, 'Sc', 6), (30, 'Sc', 6)], ['Ar', 'Cp', 'Cn', 'Aq', 'Ta', 'Ar'],
     [(1, [12, 6, 7, 13, 28, 26], 'N 4'), (6, [17, 6, 8, 16, ('Ge', 3), ('Ta', 4)], 'S 1'), (12, [23, 6, 8, 21, 8, 12], '5'), (17, [28, 6, 9, 24, 12, 17], '1'), (22, [('Ta', 3), 6, 9, 28, 15, 19], 'N 4'), (27, [8, 6, 10, ('Pi', 1), 18, 19], '4')]),
 5: ([('new', 3, 2, '2 mor.'), ('first', 9, 22, '10 aft.'), ('full', 17, 2, '2 mor.'), ('last', 24, 24, '12 aft.')], [(12, 'Sc', 6), (22, 'Sc', 6), (31, 'Sc', 5)], ['Ta', 'Cp', 'Cn', 'Pi', 'Ge', 'Ta'],
     [(2, [12, 6, 10, 5, 21, 17], 'N 0'), (7, [17, 6, 11, 9, 23, 14], 'S 5'), (12, [22, 6, 11, 13, 25, 12], '3'), (17, [27, 5, 12, 17, 27, 11], 'N 2'), (22, [('Ge', 2), 5, 14, 20, 26, 11], '5'), (27, [6, 5, 15, 24, 25, 14], '3')]),
 6: ([('new', 1, 12, 'at noon'), ('first', 8, 6, '6 mor.'), ('full', 15, 12, 'at noon'), ('last', 23, 16, '4 aft.'), ('new', 30, 21, '9 aft.')], [(12, 'Sc', 5), (22, 'Sc', 4), (30, 'Sc', 3)], ['Ge', 'Cp', 'Cn', 'Pi', 'Ge', 'Ta'],
     [(1, [11, 5, 16, 27, 23, 18], 'S 3'), (6, [16, 4, 18, ('Ar', 1), 20, 23], '5'), (12, [22, 4, 19, 5, 15, ('Ge', 1)], 'N 1'), (17, [26, 4, 20, 9, 13, 10], '5'), (22, [('Cn', 1), 3, 21, 13, 11, 20], '4'), (27, [6, 3, 22, 16, 10, ('Cn', 1)], 'S 1')]),
 7: ([('first', 7, 12, 'at noon'), ('full', 15, 6, '6 mor.'), ('last', 23, 6, '6 mor.'), ('new', 30, 1, '1 mor.')], [(12, 'Sc', 2), (22, 'Sc', 1), (31, 'Sc', 0)], ['Cn', 'Cp', 'Cn', 'Ar', 'Ge', 'Cn'],
     [(2, [11, 3, 23, 20, 10, 11], 'S 5'), (7, [16, 2, 24, 23, 11, 21], '1'), (12, [20, 2, 25, 26, 12, ('Le', 1)], 'N 4'), (17, [25, 2, 26, 29, 14, 11], '5'), (22, [('Le', 0), 1, 27, ('Ta', 2), 17, 20], '1'), (27, [5, 1, 29, 5, 20, 28], 'S 4')]),
 8: ([('first', 5, 20, '8 aft.'), ('full', 13, 21, '9 aft.'), ('last', 21, 21, '9 aft.'), ('new', 28, 10, '10 mor.')], [(12, 'Li', 29), (22, 'Li', 29), (31, 'Li', 28)], ['Le', 'Cp', 'Le', 'Ta', 'Ge', 'Vi'],
     [(1, [9, 1, 0, 8, 24, 5], 'S 4'), (6, [14, 1, 1, 11, 28, 11], 'N 2'), (12, [20, 0, 2, 15, ('Cn', 4), 17], '5'), (17, [25, 0, 3, 17, 9, 22], '2'), (22, [('Vi', 0), 0, 4, 20, 14, 24], 'S 3'), (27, [4, 0, 5, 23, 19, 25], '5')]),
 9: ([('first', 4, 8, '8 mor.'), ('full', 12, 12, 'at noon'), ('last', 20, 4, '4 mor.'), ('new', 26, 21, '9 aft.')], [(12, 'Li', 28), (22, 'Li', 28), (30, 'Li', 28)], ['Vi', 'Cp', 'Le', 'Ta', 'Cn', 'Vi'],
     [(1, [9, 0, 6, 25, 24, 24], 'N 1'), (6, [14, 0, 7, 27, 29, 20], '5'), (12, [20, 0, 9, 29, ('Le', 6), 14], '3'), (17, [25, 0, 9, ('Ge', 0), 11, 12], 'S 2'), (22, [('Li', 0), 0, 10, 2, 17, 13], '5'), (27, [5, 0, 11, 2, 23, 17], '1')]),
 10: ([('first', 3, 23, '11 aft.'), ('full', 12, 4, '4 mor.'), ('last', 19, 10, '10 mor.'), ('new', 26, 5, '5 mor.')], [(12, 'Li', 28), (22, 'Li', 28), (31, 'Li', 28)], ['Li', 'Cp', 'Le', 'Ge', 'Le', 'Vi'],
     [(2, [9, 1, 12, 3, 28, 24], 'N 4'), (7, [14, 1, 13, 3, ('Vi', 4), ('Li', 2)], '5'), (12, [19, 1, 14, 4, 10, 11], '0'), (17, [24, 1, 14, 3, 16, 20], 'S 4'), (22, [29, 2, 15, 2, 22, 29], '4'), (27, [('Sc', 4), 2, 15, 1, 28, ('Sc', 7)], 'N 2')]),
 11: ([('first', 2, 18, '6 aft.'), ('full', 10, 20, '8 aft.'), ('last', 17, 19, '7 aft.'), ('new', 24, 20, '8 aft.')], [(12, 'Li', 27), (22, 'Li', 27), (30, 'Li', 26)], ['Sc', 'Cp', 'Le', 'Ta', 'Li', 'Sc'],
     [(1, [9, 2, 16, 0, 4, 15], 'N 5'), (6, [14, 3, 16, 28, 10, 23], '3'), (12, [20, 3, 17, 26, 17, ('Sg', 2)], 'S 3'), (17, [25, 4, 17, 24, 23, 10], '5'), (22, [('Sg', 1), 4, 17, 22, 0, 17], '0'), (27, [6, 5, 17, 21, ('Sc', 6), 24], 'N 5')]),
 12: ([('first', 2, 16, '4 aft.'), ('full', 10, 8, '8 mor.'), ('last', 17, 5, '5 mor.'), ('new', 24, 10, '10 mor.')], [(12, 'Li', 25), (22, 'Li', 24), (31, 'Li', 23)], ['Sg', 'Cp', 'Le', 'Ta', 'Sc', 'Cp'],
     [(2, [11, 5, 17, 20, 12, 1], 'N 4'), (7, [16, 6, 17, 19, 18, 7], 'S 1'), (12, [21, 6, 17, 18, 25, 11], '5'), (17, [26, 7, 17, 17, ('Sg', 1), 12], '2'), (22, [('Cp', 1), 8, 16, 18, 7, 8], 'N 3'), (27, [6, 8, 16, 18, 13, 1], '5')]),
}
FLAGS = {
 '2-27-sun': 'the cell looks like "19" or a rule and a 9; the Sun five days after 4 Pisces is at 9, so I read 9',
 '3-27-mars': 'reads "19" (perhaps "10"): Mars was at 6 Aquarius on the 22nd; I keep 19 as printed',
 '11-1-mars': 'reads "0" under the mark of Taurus, after 1 Gemini on 27 October and before 28 Taurus on the 6th: I take it as 0 Gemini (the end of Taurus) and keep the printed form here',
 '11-22-venus': 'reads "0" with no mark, between 23 Libra on the 17th and "Scorpio 6" on the 27th: I take it as 0 Scorpio',
}
out = {'months': {}, 'flags': FLAGS, 'bodies': BODIES}
for m, (phases, node, head, rows) in T.items():
    cur = [SIGN[s] for s in head]; R = []
    for day, cells, mlat in rows:
        vals = []
        for j, c in enumerate(cells):
            if isinstance(c, tuple): cur[j] = SIGN[c[0]]; deg = c[1]
            else: deg = c
            vals.append({'sign': cur[j], 'degree': deg, 'longitude': 30 * cur[j] + deg})
        R.append({'day': day, 'places': dict(zip(BODIES, vals)), 'moon_latitude': mlat})
    out['months'][str(m)] = {'phases': [dict(phase=p, day=d, hour=h, printed=w) for p, d, h, w in phases], 'node': [dict(day=d, sign=SIGN[s], degree=g) for d, s, g in node], 'rows': R}
# the two cells whose sign I supply: 11-1 mars (0 Gemini) and 11-22 venus (0 Scorpio)
out['months']['11']['rows'][0]['places']['mars'].update(sign=2, longitude=60, supplied='0 Gemini for the printed 0 under Taurus')
out['months']['11']['rows'][4]['places']['venus'].update(sign=7, longitude=210, supplied='0 Scorpio for the printed 0 with no mark');
for r in out['months']['11']['rows'][5:]: assert r['places']['venus']['sign'] == 7
n = sum(len(v['rows']) for v in out['months'].values()); assert n == 72
json.dump(out, open('transcription-mine.json', 'w'), indent=1); print('months 12; rows %d; places %d; phases %d; flags %d' % (n, 6 * n, sum(len(v['phases']) for v in out['months'].values()), len(FLAGS)))
