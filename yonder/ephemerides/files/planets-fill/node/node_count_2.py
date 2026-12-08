"""agent3, 8 Dec 2026 (written BEFORE the second readings).  The count of the sheet expectations-node-2.md: for each of
the 21 months of the second sample ONE fresh reader read the node's column (read2-YYYY-MM/report.md; lines
`day | MM | DD | DEGREES | MINUTES`).  A day's value stands if the reader gives two numbers with no `?` (a number by
its value: 09 is 9); a day given twice with different numbers does not stand.  Steps, fours, gaps and places as
node_lib_3.py has them.     usage: node_count_2.py OUT.json [FOLDER/]"""
import sys, io, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_3 as L3
D = sys.argv[2] if len(sys.argv) > 2 else '/home/agent3/regio-year/planets-fill/node/'
src = io.open('/home/agent3/regio-year/planets-fill/node/node_count_b.py', encoding='utf-8').read(); i = src.index('def reading'); j = src.index('months = []'); ns = {'io': io}; exec(src[i:j], ns); reading = ns['reading']
months = []; per = []; clean = 0
for Y, m in L3.SAMPLE2:
    ml = L3.MLEN(Y, m); a = reading(D + 'read2-%d-%02d/report.md' % (Y, m), m, ml); vals = {}
    for d in range(1, ml + 1):
        x = a.get(d); ok = x is not None and x[0].isdigit() and x[1].isdigit() and int(x[0]) <= 29 and int(x[1]) <= 59; vals[L3.jdn(Y, m, d)] = int(x[0]) * 60 + int(x[1]) if ok else None
    n = sum(1 for v in vals.values() if v is not None); clean += int(n == ml); months.append((Y, m, vals)); per.append([Y, m, ml, len(a), n])
t = L3.tally2(months); t['months in which every day stands'] = clean; t['months'] = len(months); t['reader, by month: year, month, days, lines, days that stand'] = per
json.dump(t, open(sys.argv[1], 'w'), indent=1); g = t['leap months']; c = t['common Januaries']; s = t['step from 1 to 2 January']
print('LEAP MONTHS: year month steps odd places-of-the-fours on-1-or-6')
for r in g['by month']: print('   %d %2d  %2d %d  %-40s %d of %d' % (r[0], r[1], r[2], r[3], ' '.join(str(p) for p in r[4]), r[5], len(r[4])))
print('COMMON JANUARIES: year month steps odd places-of-the-fours on-0-or-5')
for r in c['by month']: print('   %d %2d  %2d %d  %-40s %d of %d' % (r[0], r[1], r[2], r[3], ' '.join(str(p) for p in r[4]), r[5], len(r[4])))
print('leap months: fours from 3 January on %d, on a place ending in 1 or 6: %d (%.0f in a hundred), in 0 or 5: %d; ten-day gaps %d, the missing four at a place ending in 6: %d | common Januaries: %d of %d on 0 or 5 (%.0f in a hundred) | the step from 1 to 2 January: %s | steps read %d, neither 3 nor 4: %d | months in which every day stands: %d of %d' % (
    g['fours from 3 January on'], g['on a place ending in 1 or 6'], 100.0 * g['on a place ending in 1 or 6'] / max(1, g['fours from 3 January on']), g['on a place ending in 0 or 5'], g['ten-day gaps'], g['missing four at a place ending in 6'], c['on a place ending in 0 or 5'], c['fours'], 100.0 * c['on a place ending in 0 or 5'] / max(1, c['fours']), json.dumps(s), t['steps read'], t['steps neither 3 nor 4'], clean, len(months))); print('NODE COUNT 2 DONE')
