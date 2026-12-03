# (P1) by the referee's own program: every first split of every size lo..hi (201 <= lo <= hi <= 600),
# table numbers for the sizes up to 200, hypothesis numbers (text's part 1) above; comparison in integers.
# usage: rl_p1.py lo hi out.json [nu_num nu_den]
import sys, time, json
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-l2ac')
from rl_rules import *

lo, hi, outp = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
nu = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (NU_NUM, NU_DEN)
t0 = time.time()
N, head, tab = table_numbers()
add_hypothesis(N, hi, nu_num=nu[0], nu_den=nu[1])

count = 0
fails = []
best = {}      # (parity, kind, h/o, which) -> (num, M(m), m, split)
per_size = {}


def upd(key, num, Mm, m, sp):
    cur = best.get(key)
    if cur is None or num * cur[1] > cur[0] * Mm:
        best[key] = (num, Mm, m, sp)


for m in range(lo, hi + 1):
    Mm = M(m)
    n_m = 0
    big = 0
    bigo = 0
    for sp in splits(m):
        n_m += 1
        ho = 'h' if (m - sp[0]) <= 200 else 'o'
        if m % 2 == 0:
            cv = cover_even(sp)
            assert sum(cv) == 1, (m, sp, cv)
            kind, num = row_even(N, m, sp)
            if 4 * num > Mm:
                fails.append((m, sp, 'number'))
            upd(('even', kind, ho, 'number'), num, Mm, m, sp)
            if num > big:
                big = num
        else:
            cv = cover_odd(sp)
            assert sum(cv) == 1, (m, sp, cv)
            kind, num, o6 = row_odd(N, m, sp)
            assert o6 <= num
            if 4 * num > 3 * Mm:
                fails.append((m, sp, 'number'))
            if 20 * o6 > 11 * Mm:
                fails.append((m, sp, 'O6'))
            upd(('odd', kind, ho, 'number'), num, Mm, m, sp)
            upd(('odd', kind, ho, 'O6'), o6, Mm, m, sp)
            if num > big:
                big = num
            if o6 > bigo:
                bigo = o6
    count += n_m
    per_size[m] = (n_m, str(big), str(bigo))

res = {'lo': lo, 'hi': hi, 'nu': nu, 'count': count, 'fails': fails,
       'best': [[list(k), str(v[0]), v[2], list(v[3])] for k, v in sorted(best.items())],
       'per_size': per_size, 'seconds': round(time.time() - t0, 1)}
with open(outp, 'w') as f:
    json.dump(res, f)
print('sizes', lo, 'to', hi, 'first splits', count, 'fails', len(fails), 'seconds', res['seconds'])
