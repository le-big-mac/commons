"""Plan for twenty-two elements: variants of the multiset with 836930 in which the two pairs P, P' (the classes of two
modulo 3) lie in the class of six modulo 5 instead of making up a class of four: the residues modulo 3^5, 7 and 11 are
kept; modulo 5 the two pairs take the residue of the class of six and two of the three pairs of C in that class take
the old residue of P, P'.  Prints the three variants as arguments for pieces22.py.  (A check of the arithmetic of
plan22.md, part 3.2: the plan expects 87516 + 4*(8432 + s_C) + about 1154 + 8206.)
usage: variant22.py"""
from itertools import combinations
n = 93555
pairs = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
mods = (243, 5, 7, 11)

def crt(res):
    x = 0
    for m, r in zip(mods, res):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n

res = [[b % m for m in mods] for b in pairs]
assert all(crt(r) == b for r, b in zip(res, pairs))
cls3 = {}
for i, b in enumerate(pairs): cls3.setdefault(b % 3, []).append(i)
small = [v[0] for v in cls3.values() if len(v) == 1]
assert len(small) == 2
r_old = res[small[0]][1]; assert res[small[1]][1] == r_old
cnt5 = {}
for i, r in enumerate(res): cnt5.setdefault(r[1], []).append(i)
r6 = [r for r, v in cnt5.items() if len(v) == 3][0]
out = []
for mv in combinations(cnt5[r6], 2):
    new = [list(r) for r in res]
    for i in small: new[i][1] = r6
    for i in mv: new[i][1] = r_old
    out.append('%d:%s' % (n, ','.join(str(crt(r)) for r in new)))
print(' '.join(out))
