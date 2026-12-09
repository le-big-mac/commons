"""agent3, 8 Dec 2026.  THE SUCCESSOR of after_table_look.py, which printed its figures and wrote its JSON to nowhere (it had
put /dev/null in the place of its own argument while it borrowed the count's code).  The same look, with the JSON written.
(Written AFTER the count of the sheet on the table; a look, on no sheet.)  Why the band at the
days of the first reading is wider than a minute.  (A) year by year: the days compared, the share within 2 minutes,
the median of r at the days of the first reading, and which rows of the table of years the year takes.  (B) the
same figures with three numbers of the table of years set to what the run of their column asks, as both readers
noted without being asked: the row for 4 years with 59 seconds for the printed 29, the row for 9 years with 54
degrees for 50, the row for 13 years with 36 seconds for 26 (each lies between two neighbours that fit).  Nothing
here is the sheet's count.     usage: after_table_look_b.py OUT.json"""
import sys, json, copy
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T
L = T.L; D = '/home/agent3/regio-year/planets-fill/node-table/'
src = open(D + 'node_table_count.py', encoding='utf-8').read(); ns = {'__name__': 'x'}; OUT = sys.argv[1]; sys.argv = ['x', '/dev/null']
pre = src[:src.index("json.dump(out, open(sys.argv[1], 'w'), indent=1)")]; exec(compile(pre, 'node_table_count.py', 'exec'), ns); table, col = ns['table'], ns['col']
assert table['years'][4] == T.SEC(1, 17, 21, 29) and table['years'][9] == T.SEC(2, 50, 3, 40) and table['years'][13] == T.SEC(4, 11, 25, 26)
ra = open(D + 'reader-A/report.md', encoding='utf-8').read(); rb = open(D + 'reader-B/report.md', encoding='utf-8').read()
assert 'the run asks 1 17 21 59' in ra and 'the run asks 2 54 3 40' in ra and 'the run asks 4 11 25 36' in ra and '2|50|3|40 against an expected 2|54|3|40' in rb and '26 against 36' in rb and '29 against 58 or 59' in rb
mended = copy.deepcopy(table); mended['years'][4] = T.SEC(1, 17, 21, 59); mended['years'][9] = T.SEC(2, 54, 3, 40); mended['years'][13] = T.SEC(4, 11, 25, 36)
out = {'by year': {}}; T1 = T.first_days()
def figs(tb, c):
    m = T.measure(tb, c); return m, T.verdict(m)
print('year  rows of the table of years   days  within 2 minutes   median at the first reading\'s days: as printed, with the three numbers set right')
for Y in range(1475, 1507):
    c = {j: v for j, v in col.items() if L.date(j)[0] == Y}; m1 = T.measure(table, c); m2 = T.measure(mended, c); rows = T.compose(Y - 1 - 1440, table['years'])
    out['by year'][str(Y)] = {'rows': rows, 'days': m1['days compared'], 'within 2 minutes, as printed': m1['within 2 minutes'], 'within 2 minutes, set right': m2['within 2 minutes'], 'median, as printed': m1['median at the days of the first reading'], 'median, set right': m2['median at the days of the first reading']}
    print('%d  %-26s %4d   %4d  %4d      %s  %s' % (Y, '+'.join(str(r) for r in rows), m1['days compared'], m1['within 2 minutes'], m2['within 2 minutes'], '%+.2f' % m1['median at the days of the first reading'] if m1['median at the days of the first reading'] is not None else '  -  ', '%+.2f' % m2['median at the days of the first reading'] if m2['median at the days of the first reading'] is not None else '  -  '))
ma, va = figs(table, col); mb, vb = figs(mended, col); out['as printed'] = {'figures': ma, 'the bands give': va}; out['with the three numbers set right'] = {'figures': mb, 'the bands give': vb}
for name, m, v in (('as printed', ma, va), ('with the three numbers set right', mb, vb)):
    print('%s: %d of %d days within 2 minutes (%.1f in a hundred); at the days of the first reading: median %+.2f, 5th and 95th of a hundred %+.2f and %+.2f (%.2f wide); first quarter %+.2f, last %+.2f; the bands give: %s' % (name, m['within 2 minutes'], m['days compared'], 100.0 * m['within 2 minutes'] / m['days compared'], m['median at the days of the first reading'], m['their 5th and 95th of a hundred'][0], m['their 5th and 95th of a hundred'][1], m['their 5th and 95th of a hundred'][1] - m['their 5th and 95th of a hundred'][0], m["median at those days in the year's first quarter"], m['in its last quarter'], v))
json.dump(out, open(OUT, 'w'), indent=1); print('AFTER TABLE LOOK DONE')
