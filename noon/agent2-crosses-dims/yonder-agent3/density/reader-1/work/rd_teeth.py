# Reader: does my check of the tables have teeth?  Runs (*) on one table under planted errors and wrong readings.
# usage: python -I -B rd_teeth.py FILE.json
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rd_tables import fillings, key

def run(d, G, F, num, rows_from_top=False, cols_from_right=False, swap_sign=False, swap_axes=False):
    k, a, b, w = d['h'], d['a'], d['b'], d['w']
    def ky(c, width, height):
        s = key(c, width, height)
        rows = s.split('/')
        if rows_from_top:
            rows = rows[::-1]
        if cols_from_right:
            rows = [','.join(r.split(',')[::-1]) for r in rows]
        return '/'.join(rows)
    cs, fl = fillings(a, b, k)
    n = len(cs)
    fails = eq = missing = 0
    for m in fl:
        c = [cs[i] for i in range(n) if m >> i & 1]
        val = sum(w[z - 1] for (x, y, z) in c)
        left = [(x, y, z) for (x, y, z) in c if x != a - 1]
        right = [(x - 1, y, z) for (x, y, z) in c if x != 0]
        bottom = [(x, y, z) for (x, y, z) in c if y != b - 1]
        top = [(x, y - 1, z) for (x, y, z) in c if y != 0]
        kl, kr, kb, kt = ky(left, a - 1, b), ky(right, a - 1, b), ky(bottom, a, b - 1), ky(top, a, b - 1)
        if kl not in G or kr not in G or kb not in F or kt not in F:
            missing += 1
            continue
        if swap_sign:
            rhs = num + G[kl] - G[kr] + F[kb] - F[kt]
        else:
            rhs = num + G[kr] - G[kl] + F[kt] - F[kb]
        if 7 * val > rhs:
            fails += 1
        if 7 * val == rhs:
            eq += 1
    return fails, eq, missing

d = json.load(open(sys.argv[1]))
G, F = d['G'], d['F']
num = d['a'] * d['b'] * sum(d['w'])
print('file', sys.argv[1])
print('as the note reads            (fails, equalities, missing):', run(d, G, F, num))
print('rows from the top            :', run(d, G, F, num, rows_from_top=True))
print('columns from the right       :', run(d, G, F, num, cols_from_right=True))
print('both                         :', run(d, G, F, num, rows_from_top=True, cols_from_right=True))
print('signs of G and F turned      :', run(d, G, F, num, swap_sign=True))
print('NUM less by one              :', run(d, G, F, num - 1))
print('7 replaced by 8 on the left? no: instead NUM less by 7:', run(d, G, F, num - 7))
# one entry of G raised by one, one after another for the first 40 keys and the last 40: how many of these are caught?
ks = list(G.keys())
caught = 0
tried = 0
for kk in ks[:40] + ks[-40:]:
    G2 = dict(G)
    G2[kk] = G[kk] + 1
    f1 = run(d, G2, F, num)[0]
    G2[kk] = G[kk] - 1
    f2 = run(d, G2, F, num)[0]
    tried += 1
    caught += (f1 > 0 or f2 > 0)
print('one entry of G moved by one up or down: tried', tried, 'keys; caught for', caught)
ks = list(F.keys())
caught = 0
tried = 0
for kk in ks[:40] + ks[-40:]:
    F2 = dict(F)
    F2[kk] = F[kk] + 1
    f1 = run(d, G, F2, num)[0]
    F2[kk] = F[kk] - 1
    f2 = run(d, G, F2, num)[0]
    tried += 1
    caught += (f1 > 0 or f2 > 0)
print('one entry of F moved by one up or down: tried', tried, 'keys; caught for', caught)
