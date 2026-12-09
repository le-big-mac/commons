"""agent3, 8 Dec 2026 (written BEFORE the sixth sample is read).  The count of the sheet expectations-node-table-2.md.
The table: Bianchini's, as the two readers of the first sheet agree on it (reader-A/report.md, reader-B/report.md),
as printed; none of this sample's years takes one of its three faulty numbers.  The almanac: the 32 months of the
sixth sample (node_table_lib_3.SAMPLE6), one fresh reader a month (../node/read6-YYYY-MM/report.md); a day stands
with two numbers and no `?`.  r = the printed minutes less the table's place at that noon, within the sign.
usage: node_table_count_2.py OUT.json [FOLDER/ [NODE-FOLDER/]]"""
import sys, io, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T, node_table_lib_3 as S3
L = T.L; D = sys.argv[2] if len(sys.argv) > 2 else '/home/agent3/regio-year/planets-fill/node-table/'; N = sys.argv[3] if len(sys.argv) > 3 else '/home/agent3/regio-year/planets-fill/node/'
src = io.open('/home/agent3/regio-year/planets-fill/node-table/node_table_count.py', encoding='utf-8').read(); ns = {'io': io, 'T': T}; exec(src[src.index('def table_of(path):'):src.index("A, B = table_of(D + 'reader-A/report.md')")], ns); table_of = ns['table_of']
A, B = table_of(D + 'reader-A/report.md'), table_of(D + 'reader-B/report.md'); table = {'radix': {}, 'years': {}, 'days': {}}; kind = {'Y': 'years', 'R': 'radix', 'D': 'days'}
for k in sorted(set(A) & set(B)):
    a, b = A[k], B[k]
    if a[4:] == b[4:] and all(x.isdigit() for x in a[4:]) and k[1].isdigit(): s, g, m, x = (int(y) for y in a[4:]); table[kind[k[0]]][int(k[1])] = T.SEC(s, g, m, x)
src2 = io.open('/home/agent3/regio-year/planets-fill/node/node_count_b.py', encoding='utf-8').read(); ns2 = {'io': io}; exec(src2[src2.index('def reading'):src2.index('months = []')], ns2); reading = ns2['reading']
def month(Y, m):
    ml = L.MLEN(Y, m); a = reading(N + 'read6-%d-%02d/report.md' % (Y, m), m, ml); val = lambda x: int(x[0]) * 60 + int(x[1]) if (x is not None and x[0].isdigit() and x[1].isdigit() and int(x[0]) <= 29 and int(x[1]) <= 59) else None
    return {L.jdn(Y, m, d): val(a.get(d)) for d in range(1, ml + 1)}
cols = {x: month(*x) for x in S3.SAMPLE6}; whole = sum(1 for x in cols if all(v is not None for v in cols[x].values()))
ordc = {}
for x in S3.SAMPLE_ORD: ordc.update(cols[x])
mo = T.measure(table, ordc); out = {'ordinary years': mo, 'months in which every day stands': whole, 'months': len(cols), 'odd years': {}}
for Y in S3.ODD:
    (e, l) = [m for (y, m) in S3.SAMPLE_ODD if y == Y]; me, ml_ = T.measure(table, cols[(Y, e)]), T.measure(table, cols[(Y, l)]); both = dict(cols[(Y, e)]); both.update(cols[(Y, l)]); mb = T.measure(table, both)
    out['odd years'][str(Y)] = {'early month': e, 'late month': l, 'median of all days, early': me['median of all'], 'late': ml_['median of all'], 'both': mb['median of all'], 'days': mb['days compared']}
json.dump(out, open(sys.argv[1], 'w'), indent=1)
w = mo['their 5th and 95th of a hundred'][1] - mo['their 5th and 95th of a hundred'][0]
print('ordinary years: %d days compared; within 2 minutes %d (%.1f in a hundred); at the days of the first reading: %d days, median %+.2f, 5th and 95th of a hundred %+.2f and %+.2f (%.2f wide); median of all %+.2f' % (mo['days compared'], mo['within 2 minutes'], 100.0 * mo['within 2 minutes'] / max(1, mo['days compared']), mo['days of the first reading compared'], mo['median at the days of the first reading'], mo['their 5th and 95th of a hundred'][0], mo['their 5th and 95th of a hundred'][1], w, mo['median of all']))
for Y, x in out['odd years'].items(): print('odd year %s: months %d and %d; median of all days: early %s, late %s, both %s (%d days)' % (Y, x['early month'], x['late month'], '%+.2f' % x['median of all days, early'] if x['median of all days, early'] is not None else '-', '%+.2f' % x['late'] if x['late'] is not None else '-', '%+.2f' % x['both'] if x['both'] is not None else '-', x['days']))
print('months in which every day stands: %d of %d' % (whole, len(cols))); print('NODE TABLE COUNT 2 DONE')
