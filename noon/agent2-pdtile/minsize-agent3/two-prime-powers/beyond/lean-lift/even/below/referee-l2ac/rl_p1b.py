# (P1) once more with the second form of my row functions (rl_rules2), with the constants as arguments.
# usage: rl_p1b.py OUT.json NU_NUM NU_DEN UC_NUM UC_DEN TSV lo hi
import sys, time, json
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-l2ac')
import rl_rules2 as L
from rl_rules2 import M, Z

outp = sys.argv[1]
nu = (int(sys.argv[2]), int(sys.argv[3]))
uc = (int(sys.argv[4]), int(sys.argv[5]))
tsv = sys.argv[6]
lo, hi = int(sys.argv[7]), int(sys.argv[8])
t0 = time.time()
N, head, tab = L.table_numbers(path=tsv, nu=nu, uc=uc)
count = 0
fails = []
best = {}
per_size = {}


def upd(key, num, Mm, m, sp):
    cur = best.get(key)
    if cur is None or num * cur[1] > cur[0] * Mm:
        best[key] = (num, Mm, m, sp)


for m in range(lo, hi + 1):
    Mm = M(m)
    n_m = 0
    big = (0, None)
    bigo = (0, None)
    for sp in L.splits(m):
        n_m += 1
        ho = 'h' if (m - sp[0]) <= 200 else 'o'
        if m % 2 == 0:
            cv = L.cover_even(sp)
            assert sum(cv) == 1, (m, sp, cv)
            kind, num = L.row_even(N, m, sp)
            if 4 * num > Mm:
                fails.append((m, sp, 'number'))
            upd(('even', kind, ho, 'number'), num, Mm, m, sp)
            if num > big[0]:
                big = (num, sp)
        else:
            cv = L.cover_odd(sp)
            assert sum(cv) == 1, (m, sp, cv)
            kind, num, o6 = L.row_odd(N, m, sp)
            assert o6 <= num
            if 4 * num > 3 * Mm:
                fails.append((m, sp, 'number'))
            if 20 * o6 > 11 * Mm:
                fails.append((m, sp, 'O6'))
            upd(('odd', kind, ho, 'number'), num, Mm, m, sp)
            upd(('odd', kind, ho, 'O6'), o6, Mm, m, sp)
            if num > big[0]:
                big = (num, sp)
            if o6 > bigo[0]:
                bigo = (o6, sp)
    count += n_m
    per_size[m] = (n_m, L.dec6(big[0], Mm), big[1], L.dec6(bigo[0], Mm), bigo[1])

res = {'lo': lo, 'hi': hi, 'nu': nu, 'uc': uc, 'tsv': tsv, 'count': count, 'fails': fails[:50], 'nfails': len(fails),
       'best': [[list(k), L.dec6(v[0], v[1]), v[2], list(v[3])] for k, v in sorted(best.items())],
       'per_size': per_size, 'seconds': round(time.time() - t0, 1)}
with open(outp, 'w') as f:
    json.dump(res, f)
print('sizes', lo, 'to', hi, 'nu', nu, 'uc', uc, tsv.split('/')[-1], 'first splits', count, 'failures of (*)', len(fails),
      fails[:6], 'seconds', res['seconds'])
for par, which in (('even', 'number'), ('odd', 'number'), ('odd', 'O6')):
    c = [(v[0] * 10 ** 400 // v[1], v[2], v[3], k) for k, v in best.items() if k[0] == par and k[3] == which]
    x, m, sp, k = max(c)
    v = best[k]
    print('  largest', par, which, L.dec6(v[0], v[1]), 'size', m, 'row', sp, k[1], k[2])
for k, v in sorted(best.items()):
    print('   ', k, L.dec6(v[0], v[1]), v[2], v[3])
