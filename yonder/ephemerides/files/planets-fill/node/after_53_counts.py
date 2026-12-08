"""agent3, 8 Dec 2026.  The counts of the referee's fifty-third report made again with a program of my own, before
its words go into the page: (A) the step from 31 January to 1 February in the eight leap years, across two
readings (January from the second sample; February from the first sample for 1476, 1488 and 1500, where two readers
agree, and from the second sample for the other five); with it the step that arrives on 31 January; (B) which
readers of the Januaries say that the column stands level with the days' numbers, and where the fours of those
months stand; (C) how many cells the first sheet's first counting program (node_count.py), which holds the two
readers' numbers against each other as written, would count as agreed.     usage: after_53_counts.py OUT.json"""
import sys, io, re, json, subprocess
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_2 as L, node_lib_3 as L3
D = '/home/agent3/regio-year/planets-fill/node/'; src = io.open(D + 'node_count_b.py', encoding='utf-8').read(); i = src.index('def reading'); j = src.index('months = []'); ns = {'io': io}; exec(src[i:j], ns); reading = ns['reading']; out = {}
val = lambda x: int(x[0]) * 60 + int(x[1]) if (x is not None and x[0].isdigit() and x[1].isdigit()) else None
A = {}
for Y in L3.LEAP:
    jan = reading(D + 'read2-%d-01/report.md' % Y, 1, 31); v30, v31 = val(jan.get(30)), val(jan.get(31))
    if Y in (1476, 1488, 1500):
        a, b = reading(D + 'read-%d/report-first.md' % Y, 2, 29), reading(D + 'read-%d/report-second.md' % Y, 2, 29); assert a.get(1) == b.get(1); f1 = val(a.get(1))
    else: f1 = val(reading(D + 'read2-%d-02/report.md' % Y, 2, 29).get(1))
    A[str(Y)] = {'30 to 31 January': (v30 - v31) % 1800, '31 January to 1 February': (v31 - f1) % 1800}
out['A'] = A; ok = [Y for Y in A if A[Y]['31 January to 1 February'] in (3, 4)]
print('A  the step from 31 January to 1 February: ' + '; '.join('%s: %d' % (Y, A[Y]['31 January to 1 February']) for Y in A) + '  -> 3 or 4 in %d of 8; a four in %s; a three in %s' % (len(ok), [Y for Y in A if A[Y]['31 January to 1 February'] == 4], [Y for Y in A if A[Y]['31 January to 1 February'] == 3]))
print('A  the step from 30 to 31 January: ' + '; '.join('%s: %d' % (Y, A[Y]['30 to 31 January']) for Y in A) + '  -> a four in %s' % [Y for Y in A if A[Y]['30 to 31 January'] == 4])
c2 = json.load(open(D + 'node-count-2.json')); B = {}
for Y, m in L3.SAMPLE2:
    if m != 1: continue
    t = io.open(D + 'read2-%d-01/report.md' % Y, encoding='utf-8').read(); t = t[t.index('## Report'):]; pair = [l for l in t.split('\n') if 'airing' in l]; assert len(pair) >= 1, Y; p = ' '.join(pair)
    level = bool(re.search(r'stands level|is level|level with', p)) and not re.search(r'higher|lower|above|below', p)
    row = [r for r in (c2['leap months']['by month'] + c2['common Januaries']['by month']) if r[0] == Y and r[1] == 1][0]; B[str(Y)] = {'leap': Y % 4 == 0, 'the reader says level': level, 'fours on the month\'s days': row[5], 'fours': len(row[4])}
out['B'] = B
print('B  leap Januaries whose reader says the column is level: %s' % ', '.join('%s (%d of %d a day late)' % (Y, B[Y]["fours on the month's days"], B[Y]['fours']) for Y in B if B[Y]['leap'] and B[Y]['the reader says level']))
print('B  leap Januaries whose reader says it is not level: %s' % ', '.join('%s (%d of %d)' % (Y, B[Y]["fours on the month's days"], B[Y]['fours']) for Y in B if B[Y]['leap'] and not B[Y]['the reader says level']))
print('B  common Januaries whose reader says it is not level: %s; level: %s' % (', '.join('%s (%d of %d on the common days)' % (Y, B[Y]["fours on the month's days"], B[Y]['fours']) for Y in B if not B[Y]['leap'] and not B[Y]['the reader says level']), ', '.join(Y for Y in B if not B[Y]['leap'] and B[Y]['the reader says level'])))
r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'node_count.py', D + 'node-count-first-program.json'], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-300:]
c0 = json.load(open(D + 'node-count-first-program.json')); c1 = json.load(open(D + 'node-count.json')); out['C'] = {'agreed by the first program': c0['cells on which the two readers agree'], 'agreed by its successor': c1['cells on which the two readers agree'], 'cells': c1['cells']}
print('C  cells agreed: by the first program (numbers as written) %d, by its successor (numbers by their value) %d, of %d: %d more differ as written' % (c0['cells on which the two readers agree'], c1['cells on which the two readers agree'], c1['cells'], c1['cells on which the two readers agree'] - c0['cells on which the two readers agree']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 53 COUNTS DONE')
