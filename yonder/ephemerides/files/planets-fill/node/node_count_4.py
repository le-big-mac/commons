"""agent3, 8 Dec 2026 (written BEFORE the fourth readings; made from node_count_3.py by program).  The count of the sheet expectations-node-4.md: for each of
the 16 months of the fourth sample ONE fresh reader read the node's column (read4-YYYY-MM/report.md).  A day's value
stands if the reader gives two numbers with no `?` (a number by its value); a day given twice with different
numbers does not stand.  Steps, fours, gaps and places as node_lib_2.py has them (its tally).
usage: node_count_4.py OUT.json [FOLDER/]"""
import sys, io, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_2 as L, node_lib_5 as L5
D = sys.argv[2] if len(sys.argv) > 2 else '/home/agent3/regio-year/planets-fill/node/'
src = io.open('/home/agent3/regio-year/planets-fill/node/node_count_b.py', encoding='utf-8').read(); i = src.index('def reading'); j = src.index('months = []'); ns = {'io': io}; exec(src[i:j], ns); reading = ns['reading']
months = []; per = []; clean = 0
for Y, m in L5.SAMPLE4:
    ml = L.MLEN(Y, m); a = reading(D + 'read4-%d-%02d/report.md' % (Y, m), m, ml); vals = {}
    for d in range(1, ml + 1):
        x = a.get(d); ok = x is not None and x[0].isdigit() and x[1].isdigit() and int(x[0]) <= 29 and int(x[1]) <= 59; vals[L.jdn(Y, m, d)] = int(x[0]) * 60 + int(x[1]) if ok else None
    n = sum(1 for v in vals.values() if v is not None); clean += int(n == ml); months.append((Y, m, vals)); per.append([Y, m, ml, len(a), n])
t = L.tally(months); t['months in which every day stands'] = clean; t['months'] = len(months); t['reader, by month: year, month, days, lines, days that stand'] = per
json.dump(t, open(sys.argv[1], 'w'), indent=1)
print('year month  steps  odd  places of the fours (last figure)   on 0 or 5')
for Y, m, n, o, mine, good in t['by month']: print('%d  %2d     %2d    %d   %-34s %d of %d' % (Y, m, n, o, ' '.join(str(r) for r in mine), good, len(mine)))
f = t['fours']; g = t['fours on a day whose place ends in 0 or 5']
print('steps read %d; neither 3 nor 4: %d; fours %d, on a day whose place ends in 0 or 5: %d (%.0f in a hundred); by place %s; months wholly so: %d of %d; gaps %s; missing fours by place %s; months in which every day stands: %d of %d' % (t['steps read'], t['steps neither 3 nor 4'], f, g, 100.0 * g / max(1, f), t['fours by the last figure of the place'], t['months in which every four is on such a day'], t['months with a four'], t['gaps between fours'], t['the missing four of a ten-day gap, by the last figure of its place'], clean, len(months))); print('NODE COUNT 4 DONE')
