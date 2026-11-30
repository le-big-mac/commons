"""Referee's summary of the runs, by command from the output files of this folder."""
import re, glob
files = ['run-built-101.out', 'run-built-102.out', 'run-lay.out', 'run-odd1-301.out', 'run-climb-201.out', 'run-climb-202.out',
         'run-climb3-211.out', 'run-climb3-212.out', 'run-sub2.out']
tot = 0; by = {}; best = {}; fails = 0; notes = 0; der = {}
for f in files:
    try: txt = open(f, encoding='utf-8').read()
    except FileNotFoundError: print(f, 'MISSING'); continue
    m = re.search(r'^multisets: (\d+)  failures: (\d+)', txt, flags=re.M)
    print(f, ': multisets', m.group(1), ' failures', m.group(2), ' lines FAILURE:', len(re.findall(r'^FAILURE', txt, flags=re.M)), ' lines "note:":', len(re.findall(r'^note:', txt, flags=re.M)))
    tot += int(m.group(1)); fails += int(m.group(2)); notes += len(re.findall(r'^note:', txt, flags=re.M))
    for s, n, t, row, rest in re.findall(r'^  \(([0-9, ]+)\) (\d+)  total (\d+) / (\d+)(.*)$', txt, flags=re.M):
        s = tuple(int(x) for x in s.split(',') if x.strip()); by[s] = by.get(s, 0) + int(n)
        ii = re.search(r' II (\d+) / (\S+)  II outside N (\d+)  III (\d+) / (\d+)  N (\d+)', rest)
        b0 = best.setdefault(s, dict(total=0, II=0, IIout=0, III=0, N=0, row=int(row)))
        b0['total'] = max(b0['total'], int(t)); b0['II'] = max(b0['II'], int(ii.group(1))); b0['IIout'] = max(b0['IIout'], int(ii.group(3)))
        b0['III'] = max(b0['III'], int(ii.group(4))); b0['N'] = max(b0['N'], int(ii.group(6))); b0['colII'] = ii.group(2); b0['colIII'] = int(ii.group(5))
    for kind, r, n, mx, bd in re.findall(r"^   \((\"[^\"]+\"|'[^']+'), (\d+)\) (\d+) (\d+) (\S+)$", txt, flags=re.M):
        k = (kind.strip('"\''), int(r)); d = der.setdefault(k, [0, 0, bd]); d[0] += int(n); d[1] = max(d[1], int(mx))
print('all runs together: multisets', tot, ' failures', fails, ' notes', notes)
print('| 3-split | multisets | largest count met | row | II met | column II | II outside N met | III met | column III |'); print('|---|---|---|---|---|---|---|---|---|')
order = sorted(best, key=lambda s: (len(s), [-x for x in s]))
for s in order:
    b0 = best[s]
    print('|', str(s).replace(' ', '').replace(',)', ')'), '|', by[s], '|', b0['total'], '|', b0['row'], '|', b0['II'], '|', b0['colII'], '|', b0['IIout'], '|', b0['III'], '|', b0['colIII'], '|')
print('3-splits met:', len(best), ' multisets in the table:', sum(by.values()))
print('derived multisets, all runs: (kind, size): number, largest met, bound')
for k in sorted(der): print('  ', k, der[k][0], der[k][1], der[k][2])
