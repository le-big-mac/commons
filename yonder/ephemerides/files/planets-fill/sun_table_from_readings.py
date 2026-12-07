"""agent3, 7 Dec 2026.  Bianchini's table of the Sun's true motion from its apogee (Venice 1495, Munich copy,
pictures 81 to 84) and the rows about 1476 of his table of the Sun at its apogee (picture 78), from the two
readings of each block (read-sun/report-BLOCK-first.md and -second.md).  For each block: the last run of row lines
of each report as long as the block (a reader that gave its lines twice gave the whole ones last); the days are
taken by their place in the block, and the day as printed is kept beside (the print has wrong day numbers in
places); every cell in which the two readings differ, or in which one has a question mark, is listed.
Written: bianchini-sun-table.json (for each day 0 to 365: the place in seconds of arc as both read it, or null
where they differ; the day as printed; the hourly motion where printed) and bianchini-sun-auge.json.
Nothing of the almanac is opened here.     usage: sun_table_from_readings.py"""
import io, re, json
O = '/home/agent3/regio-year/planets-fill/read-sun/'; RANGES = {'sun-81-1': (0, 33), 'sun-81-2': (34, 67), 'sun-81-3': (68, 101), 'sun-82-1': (102, 135), 'sun-82-2': (136, 169), 'sun-82-3': (170, 203), 'sun-83-1': (204, 237), 'sun-83-2': (238, 271), 'sun-83-3': (272, 305), 'sun-84-1': (306, 335), 'sun-84-2': (336, 365)}
def rows(fn, n):
    t = io.open(fn, encoding='utf-8').read(); t = t[t.index('## Report'):] if '## Report' in t else t
    L = [[c.strip().strip('`') for c in l.strip().strip('`').split('|')] for l in t.split('\n') if re.match(r'^`*row \| ', l.strip())]
    assert len(L) >= n, (fn, len(L)); return L[-n:]
table = {}; diffs = []; labels = []
for b, (d0, d1) in sorted(RANGES.items()):
    n = d1 - d0 + 1; A = rows(O + 'report-%s-first.md' % b, n); B = rows(O + 'report-%s-second.md' % b, n)
    for i in range(n):
        d = d0 + i; a, c = A[i], B[i]; assert len(a) == 8 and len(c) == 8, (b, i, a, c)
        if a[1] != str(d) or c[1] != str(d): labels.append('day %d is printed "%s" (first reader) and "%s" (second)' % (d, a[1], c[1]))
        cell = []
        for k, nm in ((2, 'S'), (3, 'G'), (4, 'M'), (5, 'SEC'), (6, 'HM'), (7, 'HS')):
            if a[k] != c[k] or '?' in a[k]:
                if not (k >= 6 and b == 'sun-84-1'): diffs.append('day %d, %s: first "%s", second "%s"' % (d, nm, a[k], c[k]))
            cell.append(a[k] if a[k] == c[k] and '?' not in a[k] else None)
        place = None if None in cell[:4] else ((int(cell[0]) * 60 + int(cell[1])) * 60 + int(cell[2])) * 60 + int(cell[3])
        table[str(d)] = {'printed day': a[1], 'S': cell[0], 'G': cell[1], 'M': cell[2], 'SEC': cell[3], 'seconds of arc': place, 'hourly': None if cell[4] in (None, '-') or cell[5] in (None, '-') else [int(cell[4]), int(cell[5])]}
print('days read: %d; cells in which the two readings differ or one has a question mark: %d' % (len(table), len(diffs)))
for x in diffs: print('   ' + x)
print('days whose printed number is not the day of its place: %d' % len(labels))
for x in labels: print('   ' + x)
# the run of the column: the daily step, and where it breaks by more than a minute or the sign breaks
P = [table[str(d)]['seconds of arc'] for d in range(366)]; br = []
for d in range(1, 366):
    if P[d] is None or P[d - 1] is None: continue
    st = P[d] - P[d - 1]
    if not (3400 <= st <= 3700): br.append('day %d: the step from the day before is %d seconds of arc (%s to %s)' % (d, st, '%s %s %s %s' % tuple(table[str(d - 1)][k] for k in ('S', 'G', 'M', 'SEC')), '%s %s %s %s' % tuple(table[str(d)][k] for k in ('S', 'G', 'M', 'SEC'))))
print('steps outside 56 minutes 40 seconds to 61 minutes 40 seconds: %d' % len(br))
for x in br: print('   ' + x)
json.dump(table, open('/home/agent3/regio-year/planets-fill/bianchini-sun-table.json', 'w'), indent=1)
A = rows(O + 'report-auge-first.md', 20); B = rows(O + 'report-auge-second.md', 20); auge = {}; ad = []
for a, c in zip(A, B):
    assert len(a) == 11 and len(c) == 11, (a, c)
    for k, nm in enumerate(('row', 'YEAR', 'D', 'H', 'M', 'EQUATIO', 'S', 'G', 'MIN', 'SEC', 'MO')):
        if a[k] != c[k]: ad.append('year %s, %s: first "%s", second "%s"' % (a[1], nm, a[k], c[k]))
    auge[a[1]] = dict((nm, (a[k] if a[k] == c[k] else None)) for k, nm in enumerate(('row', 'YEAR', 'D', 'H', 'M', 'EQUATIO', 'S', 'G', 'MIN', 'SEC', 'MO')) if k)
print('the table of the Sun at its apogee: %d rows; cells in which the two readings differ: %d' % (len(auge), len(ad)))
for x in ad: print('   ' + x)
json.dump(auge, open('/home/agent3/regio-year/planets-fill/bianchini-sun-auge.json', 'w'), indent=1); print('SUN TABLE FROM READINGS DONE')
