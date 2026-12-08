"""agent3, 8 Dec 2026 (written BEFORE the fifth readings).  The count of the sheet expectations-node-5.md: the turn of
the year.  For each of the 41 months of the fifth sample ONE fresh reader read the node's column
(read5-YYYY-MM/report.md); for the 18 Januaries and 3 Decembers read for earlier sheets their readings are taken as
they are (the first sample's months by the two readers where they agree).  A day's value stands if the reader gives
two numbers with no `?` (a number by its value); a day given twice with different numbers does not stand.  The
classes of a boundary and the counts are node_lib_6.py's (turn, counts).
usage: node_count_5.py OUT.json [FOLDER/]"""
import sys, io, os, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib as L1, node_lib_2 as L, node_lib_3 as L3, node_lib_5 as L5, node_lib_6 as L6
D = sys.argv[2] if len(sys.argv) > 2 else '/home/agent3/regio-year/planets-fill/node/'
src = io.open('/home/agent3/regio-year/planets-fill/node/node_count_b.py', encoding='utf-8').read(); i = src.index('def reading'); j = src.index('months = []'); ns = {'io': io}; exec(src[i:j], ns); reading = ns['reading']
def value(x): return int(x[0]) * 60 + int(x[1]) if (x is not None and x[0].isdigit() and x[1].isdigit() and int(x[0]) <= 29 and int(x[1]) <= 59) else None
def month(Y, m):
    ml = L.MLEN(Y, m)
    if (Y, m) in L6.SAMPLE5: a = reading(D + 'read5-%d-%02d/report.md' % (Y, m), m, ml); src_ = 'fifth sample'
    elif (Y, m) in L1.SAMPLE:
        a1, a2 = reading(D + 'read-%d/report-first.md' % Y, m, ml), reading(D + 'read-%d/report-second.md' % Y, m, ml); a = {d: a1[d] for d in a1 if a2.get(d) == a1[d]}; src_ = 'first sample, where its two readers agree'
    elif (Y, m) in L3.SAMPLE2: a = reading(D + 'read2-%d-%02d/report.md' % (Y, m), m, ml); src_ = 'second sample'
    elif (Y, m) in L5.SAMPLE4: a = reading(D + 'read4-%d-%02d/report.md' % (Y, m), m, ml); src_ = 'fourth sample'
    else: raise ValueError((Y, m))
    return {L.jdn(Y, m, d): value(a.get(d)) for d in range(1, ml + 1)}, src_
col = {}; per = []; clean = 0
for Y in range(1475, 1506):
    for (y, m) in ((Y, 12), (Y + 1, 1)):
        v, s = month(y, m); col.update(v); n = sum(1 for x in v.values() if x is not None); per.append([y, m, s, len(v), n]); clean += int(n == len(v) and (y, m) in L6.SAMPLE5)
rows = L6.turn(col); new = [Y for Y in range(1475, 1506) if (Y, 12) in L6.SAMPLE5]; t = {'all boundaries': L6.counts(rows), 'boundaries whose December is of the fifth sample': L6.counts(rows, new), 'rows': rows, 'months of the fifth sample in which every day stands': clean, 'months of the fifth sample': len(L6.SAMPLE5), 'by month: year, month, source, days, days that stand': per}
json.dump(t, open(sys.argv[1], 'w'), indent=1)
print('year  into  class                                            steps arriving 26 December to 3 January')
for r in rows: print('%d  %-6s %-48s %s' % (r['year'], 'leap' if r['into a leap year'] else 'common', r['class'], ' '.join('-' if s is None else str(s) for s in r['steps arriving from 26 December to 3 January'])))
for k in ('all boundaries', 'boundaries whose December is of the fifth sample'):
    c = t[k]; print('%s: %d, read %d; a four on 27 December in %d; C1 (the 27th and not the 1st, no four a day off) %d; C2 (the 1st and not the 27th, no four a day off) %d; classes %s' % (k, c['boundaries'], c['read'], c['a four on 27 December'], c['C1'], c['C2'], c['by class']))
print('months of the fifth sample in which every day stands: %d of %d' % (clean, len(L6.SAMPLE5))); print('NODE COUNT 5 DONE')
