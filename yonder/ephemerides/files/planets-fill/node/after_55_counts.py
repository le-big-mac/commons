"""agent3, 8 Dec 2026.  The counts of the referee's fifty-fifth report made again with a program of my own, before
its words go into the page: (A) December 1485 by the minutes alone, as its reader gave them (the degrees were cut
off; the last day's tens figure is unsure), joined to January 1486: the steps that arrive from 26 December to
3 January, by their last figures; (B) the turns that are read and have not both fours: on which days from
22 December to 6 January a four arrives; (C) "on the day or a day off": in how many read turns a four arrives on
26, 27 or 28 December, and in how many on the new year's day, the day before or the day after; which turns have none
there and whether they go into a common year; (D) December 1493's own four of the 27th; the count of the fourth line;
(E) the two single cells of December 1504 that I had seen on 6 December; (F) the times of the files.
usage: after_55_counts.py OUT.json"""
import sys, io, os, re, json, datetime
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_2 as L, node_lib_6 as L6
D = '/home/agent3/regio-year/planets-fill/node/'; T = lambda f: io.open(D + f, encoding='utf-8').read(); out = {}
# (A)
rep = T('read5-1485-12/report.md'); rep = rep[rep.index('## Report'):]; mins = {}
for l in rep.split('\n'):
    f = [x.strip() for x in l.split('|')]
    if len(f) >= 5 and f[0] == 'day' and f[1] == '12' and f[2].isdigit(): mins[int(f[2])] = f[4]
assert len(mins) == 31 and mins[31] == '?3' and all(mins[d].isdigit() for d in range(1, 31))
jan = T('read5-1486-01/report.md'); jm = {}
for l in jan[jan.index('## Report'):].split('\n'):
    f = [x.strip() for x in l.split('|')]
    if len(f) >= 5 and f[0] == 'day' and f[1] == '01' and f[2].isdigit(): jm[int(f[2])] = f[4]
seq = [mins[d] for d in range(25, 32)] + [jm[d] for d in range(1, 4)]; units = [int(x[-1]) for x in seq]; st = [(units[k] - units[k + 1]) % 10 for k in range(len(units) - 1)]
out['A'] = {'minutes as given, 25 December to 3 January': seq, 'steps arriving 26 December to 3 January, by the last figures': st}
print('A  December 1485 by the minutes: %s -> steps %s' % (' '.join(seq), ' '.join(str(s) for s in st)))
# (B), (C), (D)
t = json.load(open(D + 'node-count-5.json')); rows = t['rows']; col = {}
src = io.open(D + 'node_count_5.py', encoding='utf-8').read(); ns = {}; exec(src[src.index('import sys, io, os, json'):src.index('col = {}; per = []; clean = 0')].replace('D = sys.argv[2] if len(sys.argv) > 2 else ', 'D = '), ns); month = ns['month']
for Y in range(1475, 1506):
    for (y, m) in ((Y, 12), (Y + 1, 1)): col.update(month(y, m)[0])
def fours(Y):
    days = [L.jdn(Y, 12, d) for d in range(21, 32)] + [L.jdn(Y + 1, 1, d) for d in range(1, 7)]; res = []
    for a, b in zip(days, days[1:]):
        if col.get(a) is not None and col.get(b) is not None and (col[a] - col[b]) % 1800 == 4: y, m, d = L.date(b); res.append('%d %s' % (d, 'December' if m == 12 else 'January'))
    return res
B = {}; near27 = nearb = 0; lack = []
for r in rows:
    if r['class'] == 'not read': continue
    Y = r['year']; leap = r['into a leap year']; d27 = L.jdn(Y, 12, 27); db = L.jdn(Y + 1, 1, 2 if leap else 1); f = lambda j: col.get(j - 1) is not None and col.get(j) is not None and (col[j - 1] - col[j]) % 1800 == 4
    a = any(f(j) for j in (d27 - 1, d27, d27 + 1)); b = any(f(j) for j in (db - 1, db, db + 1)); near27 += a; nearb += b
    if not b: lack.append((Y, leap))
    if r['class'] != 'both': B[str(Y)] = {'class': r['class'], 'into a leap year': leap, 'fours arrive on': fours(Y)}
out['B'] = B; out['C'] = {'read turns': sum(1 for r in rows if r['class'] != 'not read'), 'a four on 26, 27 or 28 December': near27, 'a four on the new year\'s day or a day off': nearb, 'without one there: year, into a leap year': lack}
for Y, x in B.items(): print('B  %s (%s; into a %s year): fours arrive on %s' % (Y, x['class'], 'leap' if x['into a leap year'] else 'common', ', '.join(x['fours arrive on'])))
print('C  read turns %d; a four on 26, 27 or 28 December in %d; on the new year\'s day or a day off in %d; without one there %s' % (out['C']['read turns'], near27, nearb, lack))
v93 = month(1493, 12)[0]; s27 = (v93[L.jdn(1493, 12, 26)] - v93[L.jdn(1493, 12, 27)]) % 1800; n = t['boundaries whose December is of the fifth sample']; out['D'] = {'December 1493, the step arriving on the 27th': s27, 'the fourth line': [n['a four on 27 December'], n['boundaries'], n['read']]}; print('D  December 1493: the step arriving on the 27th is %d; the fourth line: %d of %d (%d read)' % (s27, n['a four on 27 December'], n['boundaries'], n['read']))
# (E)
r04 = T('read5-1504-12/report.md'); c = {}
for l in r04[r04.index('## Report'):].split('\n'):
    f = [x.strip() for x in l.split('|')]
    if len(f) >= 5 and f[0] == 'day' and f[1] == '12' and f[2].isdigit(): c[int(f[2])] = (int(f[3]), int(f[4]))
out['E'] = {'2 December 1504': c[2], '27 December 1504': c[27], 'the picture of 6 December is there': os.path.exists('/home/agent3/regio-year/first-printing/odd/weak/sheet-2.jpg')}; print('E  December 1504, as its reader gives it: the 2nd %s, the 27th %s; the picture of 6 December is there: %s' % (c[2], c[27], out['E']['the picture of 6 December is there']))
# (F)
tm = lambda f: datetime.datetime.fromtimestamp(os.path.getmtime(D + f), datetime.timezone.utc).strftime('%H:%M:%S'); reports = sorted(tm('read5-%d-%02d/report.md' % x) for x in L6.SAMPLE5)
out['F'] = {'node_count_5.py': tm('node_count_5.py'), 'expectations-node-5.md': tm('expectations-node-5.md'), 'seal-node-5.sha256': tm('seal-node-5.sha256'), 'score_node_5.py': tm('score_node_5.py'), 'first report saved': reports[0], 'last report saved': reports[-1]}; print('F  %s' % out['F'])
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 55 COUNTS DONE')
