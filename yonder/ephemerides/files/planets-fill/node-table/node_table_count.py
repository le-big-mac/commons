"""agent3, 8 Dec 2026 (written BEFORE the table is read by the two readers).  The count of the sheet
expectations-node-table.md.  Bianchini's table of the node's mean motion as two fresh readers give it
(reader-A/report.md, reader-B/report.md): a number of the table stands where the two agree.  The almanac's column of
the node as the five samples read it (the first sample's months by its two readers where they agree; the others by
their one reader; a day stands with two numbers and no `?`).  The comparison is node_table_lib.py's (motion,
measure, verdict).     usage: node_table_count.py OUT.json [FOLDER/ [NODE-FOLDER/]]"""
import sys, io, re, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T
L, L1, L3, L4, L5, L6 = T.L, T.L1, T.L3, T.L4, T.L5, T.L6
D = sys.argv[2] if len(sys.argv) > 2 else '/home/agent3/regio-year/planets-fill/node-table/'; N = sys.argv[3] if len(sys.argv) > 3 else '/home/agent3/regio-year/planets-fill/node/'


def table_of(path):
    t = io.open(path, encoding='utf-8').read(); t = t[t.index('## Report'):] if '## Report' in t else t; out = {}
    for l in t.split('\n'):
        f = [x.strip().strip('`').strip() for x in l.strip().strip('`').split('|')]
        if len(f) < 11 or f[0] != 'row' or f[1] not in ('Y', 'R', 'D'): continue
        key = (f[1], f[2].lower().rstrip('.')); v = tuple(str(int(x)) if x.isdigit() else x for x in f[3:11])          # a number by its value
        if key in out and out[key] != v: out[key] = tuple('?' for _ in range(8))
        else: out.setdefault(key, v)
    return out


A, B = table_of(D + 'reader-A/report.md'), table_of(D + 'reader-B/report.md'); keys = sorted(set(A) | set(B)); cells = same = 0; differ = []
table = {'radix': {}, 'years': {}, 'days': {}}; kind = {'Y': 'years', 'R': 'radix', 'D': 'days'}
for k in keys:
    a, b = A.get(k), B.get(k)
    for i in range(8):
        cells += 1; ok = a is not None and b is not None and a[i] == b[i] and a[i].isdigit(); same += int(ok)
        if not ok: differ.append([k[0], k[1], i, None if a is None else a[i], None if b is None else b[i]])
    if a is not None and b is not None and a[4:] == b[4:] and all(x.isdigit() for x in a[4:]) and k[1].isdigit():
        s, g, m, x = (int(y) for y in a[4:]); table[kind[k[0]]][int(k[1])] = T.SEC(s, g, m, x)
need_years = [40, 20] + list(range(1, 20)); missing = [('years', k) for k in need_years if k not in table['years']] + [('days', k) for k in T.DAY_ROWS if k not in table['days']] + ([('radix', 1440)] if 1440 not in table['radix'] else [])
out = {'numbers of the table': cells, 'the two readers agree on': same, 'where they do not: kind, row, place of the number, A, B': differ, 'rows that the reckoning needs and that do not stand': missing}
# the table against itself: each row of years and of days beside the whole multiple of the row for 1 that it is nearest to (seconds of arc)
chk = []
if 1 in table['days']:
    for k in sorted(table['days']): chk.append(['days', k, table['days'][k] - k * table['days'][1]])
if 1 in table['years'] and 1 in table['days']:
    for k in sorted(table['years']): chk.append(['years', k, (table['years'][k] - (k * table['years'][1] + (k // 4) * table['days'][1])) % T.CIRCLE if k < 100 else None])
out['a row less its whole multiple of the row for 1 (seconds; the years with a day for every fourth)'] = chk


def month(Y, m, folder, two=False):
    src = io.open('/home/agent3/regio-year/planets-fill/node/node_count_b.py', encoding='utf-8').read(); i = src.index('def reading'); j = src.index('months = []'); ns = {'io': io}; exec(src[i:j], ns); reading = ns['reading']; ml = L.MLEN(Y, m)
    if two:
        a1, a2 = reading(N + 'read-%d/report-first.md' % Y, m, ml), reading(N + 'read-%d/report-second.md' % Y, m, ml); a = {d: a1[d] for d in a1 if a2.get(d) == a1[d]}
    else: a = reading(N + folder % (Y, m) + 'report.md', m, ml)
    val = lambda x: int(x[0]) * 60 + int(x[1]) if (x is not None and x[0].isdigit() and x[1].isdigit() and int(x[0]) <= 29 and int(x[1]) <= 59) else None
    return {L.jdn(Y, m, d): val(a.get(d)) for d in range(1, ml + 1)}


col = {}; months = 0
for Y, m in L1.SAMPLE: col.update(month(Y, m, None, two=True)); months += 1
for S, f in ((L3.SAMPLE2, 'read2-%d-%02d/'), (L4.SAMPLE3, 'read3-%d-%02d/'), (L5.SAMPLE4, 'read4-%d-%02d/'), (L6.SAMPLE5, 'read5-%d-%02d/')):
    for Y, m in S: col.update(month(Y, m, f)); months += 1
out['months of the almanac'] = months; out['days that stand'] = sum(1 for v in col.values() if v is not None)
if not missing:
    mm = T.measure(table, col); out['figures'] = mm; out['the bands give'] = T.verdict(mm); out['table'] = {k: {str(a): b for a, b in v.items()} for k, v in table.items()}
    best = {}
    for sh in (-1, 0, 1):          # the same with the almanac's day taken a day earlier or later, to see that the day is the right one
        c2 = {j: col.get(j + sh) for j in col}; m2 = T.measure(table, c2); best[str(sh)] = [m2['within 2 minutes'], m2['days compared']]
    out['within 2 minutes with the almanac\'s days moved by -1, 0, +1'] = best
json.dump(out, open(sys.argv[1], 'w'), indent=1)
print('the table: %d numbers, the two readers agree on %d; they differ at %s' % (cells, same, differ[:12])); print('rows that the reckoning needs and that do not stand: %s' % missing)
print('the table against itself (a row less its whole multiple of the row for 1, seconds): %s' % [c for c in chk if c[2] not in (None,) and abs(c[2] if c[2] < T.CIRCLE // 2 else c[2] - T.CIRCLE) > 40][:12])
if not missing:
    mm = out['figures']; print('the almanac: %d months, %d days compared; within 2 minutes of the table\'s place: %d (%.1f in a hundred); median of all %+.2f' % (months, mm['days compared'], mm['within 2 minutes'], 100.0 * mm['within 2 minutes'] / mm['days compared'], mm['median of all']))
    print('at the days of the first reading: %d days; median %+.2f; 5th and 95th of a hundred %+.2f and %+.2f; in the year\'s first quarter %+.2f, in its last %+.2f; the bands give: %s' % (mm['days of the first reading compared'], mm['median at the days of the first reading'], mm['their 5th and 95th of a hundred'][0], mm['their 5th and 95th of a hundred'][1], mm["median at those days in the year's first quarter"], mm['in its last quarter'], out['the bands give']))
    print('within 2 minutes with the almanac\'s days moved by -1, 0, +1: %s' % out["within 2 minutes with the almanac's days moved by -1, 0, +1"])
print('NODE TABLE COUNT DONE')
