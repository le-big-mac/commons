# aggmine.py -- adds up the counters of my runs of brute.py (the line of counters of each output).
import sys, json
tot = {}
fails = 0
per = []
best = {}
for fn in sys.argv[1:]:
    lines = open(fn).read().split('\n')
    head = [l for l in lines if l.startswith('family ')]
    js = [l for l in lines if l.startswith('{')]
    fl = [l for l in lines if l.startswith('FAILURES:')]
    assert len(head) == 1 and len(js) == 1 and len(fl) == 1, fn
    c = json.loads(js[0])
    for k, v in c.items():
        tot[k] = tot.get(k, 0) + v
    fails += int(fl[0].split(':')[1])
    per.append((fn, head[0], c['multisets'], c['with_Nprime'], fl[0]))
    for l in lines:
        if l.startswith('(') and ' : ' in l and '|' in l:
            key = l.split(' : ')[0]
            f = [x.strip() for x in l.split(' : ', 1)[1].split('|')]
            cases, ndv, dv = int(f[0]), int(f[1]), int(f[2])
            cur = best.get(key, [0, 0, 1, ''])
            cur[0] += cases
            if ndv * cur[2] > cur[1] * dv:
                cur[1], cur[2], cur[3] = ndv, dv, f[4]
            best[key] = cur
for p in per:
    print(p)
print('runs:', len(per))
for k in tot:
    print('%-28s %d' % (k, tot[k]))
print('FAILURES in all runs:', fails)
print('pattern (p, j, m) | fully live prime powers d with n_d > 0 in all runs | largest n_d | 2^m Direct | quotient | where')
for key in sorted(best, key=lambda s: tuple(int(x) for x in s.strip('()').split(','))):
    cur = best[key]
    print(key, '|', cur[0], '|', cur[1], '|', cur[2], '|', '%.4f' % (cur[1] / cur[2]), '|', cur[3][:90])
print('sum of the cases over the patterns:', sum(c[0] for c in best.values()))
