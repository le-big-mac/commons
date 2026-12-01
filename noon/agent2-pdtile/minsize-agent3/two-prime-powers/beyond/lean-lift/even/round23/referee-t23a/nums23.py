# Referee t23a: the constants of Propositions M1, M2 and of their proofs, recomputed.
from math import comb
from itertools import product

def parts(n, k, mx=None):
    """partitions of n into exactly k parts, each >= 1, nonincreasing"""
    if mx is None: mx = n
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(mx, n - (k-1)), 0, -1):
        if a*k < n: break
        for r in parts(n - a, k - 1, a): yield (a,) + r

out = []
def ck(name, a, b):
    out.append((name, a, b, a == b))

ck('2 C(21,11)', 2*comb(21, 11), 705432)
ck('2 C(19,10)', 2*comb(19, 10), 184756)
ck('2 C(17,9)', 2*comb(17, 9), 48620)
ck('C(21,11)', comb(21, 11), 352716); ck('C(19,10)', comb(19, 10), 92378); ck('C(17,9)', comb(17, 9), 24310)
ck('sum of the three', 705432 + 184756 + 48620, 938808)
ck('C(11,7)', comb(11, 7), 330); ck('C(11,6)', comb(11, 6), 462)
ck('E_357', 2*comb(11, 7) + 6*comb(11, 6), 3432)
ck('660 + 2772', 660 + 2772, 3432)
ck('938808 + 3432', 938808 + 3432, 942240)
# E_p from the definition: S_p one sign e, all signs add up to e p: the 23 - (p - 1) others add up to e
for p, want in ((3, 705432), (5, 184756), (7, 48620)):
    k = 23 - (p - 1)
    ck('E_%d by the other signs' % p, 2*comb(k, (k + 1)//2), want)
    ck('C(24-p,(25-p)/2) p=%d' % p, comb(24 - p, (25 - p)//2), want//2)
# E_357: sums and the count over the eight patterns
sums = sorted(set(3*a + 5*b + 7*c for a, b, c in product((1, -1), repeat=3)))
ck('sums of E_357', sums, [-15, -9, -5, -1, 1, 5, 9, 15])
tot = 0
for a, b, c in product((1, -1), repeat=3):
    t = a + b + c
    tot += comb(11, (11 + t)//2)
ck('E_357 over the patterns', tot, 3432)
# live levels (F3)
ck('floor(22/(q-1)) for 11, 13, 17, 19, 23, 29', [22//(q-1) for q in (11, 13, 17, 19, 23, 29)], [2, 1, 1, 1, 1, 0])
ck('Step 0 counts', (11 + 20, 22 + 11), (31, 33))
ck('sizes of T + b_0 for 13, 17, 19', [23 - (q-1) + 1 for q in (13, 17, 19)], [12, 8, 6])
ck('largest U for 11, 13, 17, 19', [23 - q for q in (11, 13, 17, 19)], [12, 10, 6, 4])
# the levels of 11 with twenty-three elements that are not standard: full groups (partitions into exactly 11 parts)
ways = []
for n1 in range(11, 24):
    for g1 in parts(n1, 11):
        # one full group
        if 1 not in g1: ways.append(((g1,), 23 - n1))
        for n2 in range(11, 24 - n1):
            for g2 in parts(n2, 11):
                if g2 <= g1:
                    ways.append(((g1, g2), 23 - n1 - n2))
                    for n3 in range(11, 24 - n1 - n2):
                        ways.append(('three', n3))
ck('non-standard first live levels of 11 (full groups; elements outside)', sorted(ways),
   sorted([(((3,) + (2,)*10,), 0), (((2,)*11,), 1), (((2,) + (1,)*10, (1,)*11), 0), (((1,)*11, (1,)*11), 1)]))
# for q >= 13: no non-standard level
ns = 0
for q in (13, 17, 19, 23):
    for n1 in range(q, 24):
        for g1 in parts(n1, q):
            if 1 not in g1: ns += 1
            if 23 - n1 >= q: ns += 1
ck('non-standard levels for q >= 13', ns, 0)
# structures of 13 with a piece of ten or eleven elements
st = []
for n1 in range(13, 24):
    for g1 in parts(n1, 13):
        if g1[0] >= 10: st.append((g1[:3], 23 - n1))
ck('structures of 13 with a class of ten or more', sorted(st), sorted([((11, 1, 1), 0), ((10, 2, 1), 0), ((10, 1, 1), 1)]))
# (e), (f): sums and counts
ck('(e1) sum', 12 + 2 - 9, 5); ck('(e2) sum', 11 - 12, -1)
ck('(f1) sums', (-2 + 10 - 11, -2 + 10 + 11), (-3, 19)); ck('(f2) count', 2*2**10, 2048); ck('(f2) sum of S_3 against the rest', 2 - 21, -19)
ck('(f2) all', 2048 + 2, 2050)
bad = [o for o in out if not o[3]]
for o in out: print(('ok   ' if o[3] else 'DIFFERS ') + o[0], ':', o[1] if not o[3] else '', o[2] if len(str(o[2])) < 60 else '')
print('identities checked', len(out), '; differing', len(bad))
