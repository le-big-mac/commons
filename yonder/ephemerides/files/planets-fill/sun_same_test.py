"""agent3, 6 Dec 2026.  The Sun's column of the first printing (sun-early/sun-first-printing.csv, read whole earlier)
put through the SAME test as the planets (count_planets.py: its two functions kind and stands are taken from that
file's own text), for the three years of the planets' reading, at the spacing of ten days by the running count of
days.  An offset is the Julian day number of a stretch's first day, modulo ten.  A LOOK made after the planets'
count, to put a figure to "Mars's count lies one day before the Sun's"; no line of the sheet.
usage: sun_same_test.py OUT.json"""
import sys, io, re, csv, json, statistics
src = io.open('/home/agent3/regio-year/planets-fill/count_planets.py', encoding='utf-8').read()
m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?^def stands\(sh\):.*?\n(?=J0, J1)', src); assert m; exec(m.group(0))
rows = list(csv.DictReader(io.open('/home/agent3/regio-year/sun-early/sun-first-printing.csv', encoding='utf-8'))); out = {}
for Y in (1498, 1487, 1483):
    V = {}; prev = None
    for r in rows:
        if int(r['year']) != Y or not r['degrees'].strip().isdigit() or not r['minutes'].strip().isdigit(): continue
        v = int(r['degrees']) * 60 + int(r['minutes'])
        if prev is not None: v += 1800 * round((prev - v) / 1800.0)
        V[int(r['julian_day_number'])] = v; prev = v
    J0, J1 = min(V), max(V); N = 10; st = [[0, 0] for e in range(N)]
    for a0 in range(J0, J1 - N + 1):
        if all(a0 + k in V for k in range(N + 1)): st[a0 % N][1] += 1; st[a0 % N][0] += kind(V, a0, N)
    sh = [a / b if b else 0.0 for a, b in st]; best, sb, med, so = stands(sh)
    out[str(Y)] = {'days': len(V), 'by_offset': st, 'best_offset': best, 'best_share': sb, 'middle_of_the_others': med, 'stands_out': so}
    print('%d Sun: %d days; spacing 10 by day count: best offset %d with %.2f (%d of %d), the others\' middle %.2f%s; by offset 0 to 9: %s' % (Y, len(V), best, sb, st[best][0], st[best][1], med, '  STANDS OUT' if so else '', ' '.join('%d/%d' % (a, b) for a, b in st)))
json.dump(out, io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('SUN SAME TEST DONE')
