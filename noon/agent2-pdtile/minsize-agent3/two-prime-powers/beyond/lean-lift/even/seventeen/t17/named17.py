"""The named multisets of result.md (role T17), counted from the definition over all divisors."""
from test17 import *
BR = [241605, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615, 223650, 111825]
def show(name, B, n):
    a = An(B, n); tot = cnt(a.bad)
    by = {}
    for d in sorted(a.bv):
        if a.bv[d].any(): by[d] = cnt(a.bv[d])
    print(name, B, 'on Z_%d' % n); print('  bad signings:', tot, ' 3-split:', a.split, ' N:', cnt(a.N), ' N_q:', {q: cnt(a.Nq[q]) for q in PR})
    print('  bad at d (signings bad at d, not "first at d"):', by)
    return a
a = show('the brief\'s multiset', BR, 255255)
r = check17(BR, 255255, 'named')
print('  check17: y =', r['y'], ' structures (5,7,11,13,17):', r['h'], ' (vii),(viii),(ix):', r['conds'])
C, (u1,), (u2,) = a.parts
h13 = a.heavy(13, 5); h5 = a.heavy(5, 13); h7 = a.heavy(7, 11); h11 = a.heavy(11, 7)
print('  u_1, u_2 (positions):', u1, u2, ' T_13:', h13[1], ' S_5:', h5[2], ' S_7:', h7[2], ' S_11:', h11[2])
# the eight sets and their sums
X = a.bv[3]; sets = {'X': X, 'N_5': a.Nq[5], 'N_7': a.Nq[7], 'N_11': a.Nq[11], 'N_13': a.Nq[13], 'N_17': a.Nq[17],
                     'bad at 105 outside X': a.bv[105] & ~X, 'bad at 165 outside X': a.bv[165] & ~X}
tot = 0
for k, v in sets.items(): print('   ', k, cnt(v), 'sums', a.sums(v)); tot += cnt(v)
un = a.Z.copy()
for v in sets.values(): un |= v
print('  sum of the eight sizes:', tot, ' size of their union:', cnt(un), ' all bad:', cnt(a.bad))
show('the brief\'s multiset reduced modulo 85085', [b % 85085 for b in BR], 85085)
# residues modulo 3 changed
def with3(B, r3): return [crt([r3[i], B[i] % 85085], [3, 85085]) for i in range(17)]
for name, r3 in (('3-split (16,1)', [0] * 16 + [1]), ('3-split (14,2,1)', [0] * 14 + [1, 1, 2])):
    B = with3(BR, r3); a2 = show('the brief\'s multiset with ' + name, B, 255255); check17(B, 255255, 'named')
# (i) to (viii) without (ix): both single elements of 3 into T_13
r13 = [b % 13 for b in BR]; big = max(set(r13), key=r13.count)
free = [x for x in range(13) if x not in r13]
B2 = BR[:]
# u2 is a single element of 13 in the brief's multiset: give it the residue of T_13, and give another element of T_13 (not u1) the residue that u2 had
t = [i for i in h13[1] if i not in (u1, u2)][0]
r13b = r13[:]; r13b[u2], r13b[t] = r13[t], r13[u2]
B2 = [crt([BR[i] % 19635, r13b[i]], [19635, 13]) for i in range(17)]
a3 = show('(i) to (viii) without (ix): the brief\'s multiset with the residues modulo 13 of two elements exchanged', B2, 255255)
r = check17(B2, 255255, 'named'); print('  check17: y =', r['y'], ' (vii),(viii),(ix):', r['conds'])
