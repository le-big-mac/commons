"""Role T19.  Systems of the kind in which the single elements of 3, 5, 7 are NOT pairwise disjoint (Theorem 1's
fourth case, bound 65284; (Z0): |Z_11| <= 278), built so that as much as possible lies in the class of nine of 11 and
in the class of seven of 13.  Exact counts (lib19); the exact set against the predicted set (setm19.predict)."""
import lib19, setm19
from named19 import system
P7 = [3, 5, 7, 11, 13, 17, 19]
def comp(T): return [t for t in range(19) if t not in T]
def fill(core, size): return sorted(core) + [x for x in range(18, -1, -1) if x not in core][:size - len(core)]
best = 0; n = 0
for S3, S5, S7, name in (
    ([0, 1], [2, 3, 4, 5], [2, 3, 4, 6, 7, 8], 'S_5 and S_7 share three'),
    ([0, 1], [2, 3, 4, 5], [2, 3, 4, 5, 6, 7], 'S_5 inside S_7'),
    ([0, 1], [2, 3, 4, 5], [2, 3, 6, 7, 8, 9], 'S_5 and S_7 share two'),
    ([0, 1], [2, 3, 4, 5], [2, 6, 7, 8, 9, 10], 'S_5 and S_7 share one'),
    ([0, 1], [0, 2, 3, 4], [5, 6, 7, 8, 9, 10], 'S_3 and S_5 share one'),
    ([0, 1], [0, 1, 2, 3], [4, 5, 6, 7, 8, 9], 'S_3 inside S_5'),
    ([0, 1], [2, 3, 4, 5], [0, 6, 7, 8, 9, 10], 'S_3 and S_7 share one'),
    ([0, 1], [2, 3, 4, 5], [0, 1, 6, 7, 8, 9], 'S_3 inside S_7'),
    ([0, 1], [0, 1, 2, 3], [0, 1, 2, 3, 4, 5], 'S_3 inside S_5 inside S_7')):
    for t11 in ('all three', 'S_3 and S_5'):
        core11 = set(S3) | set(S5) | (set(S7) if t11 == 'all three' else set())
        if len(core11) > 9: continue
        T11 = fill(core11, 9); T13 = fill(set(S3) | set(S5), 7) if len(set(S3) | set(S5)) <= 7 else fill(set(S3), 7)
        sing = {3: S3, 5: S5, 7: S7, 11: comp(T11), 13: comp(T13), 17: comp([16, 17, 18]), 19: list(range(1, 19))}
        B, mod = system(sing, P7)
        pr = setm19.predict(B, mod); assert pr is not None and not pr['disjoint']
        exact = lib19.badset(B, mod); assert (exact == pr['all']).all()
        c = 2 * int(exact.sum()); z = {q: 2 * int(pr['Z'][q].sum()) for q in pr['Z']}
        assert c <= 65284 and z[11] <= 278 and z[13] <= 76 and 2 * int(pr['W'].sum()) == 64922
        best = max(best, c); n += 1
        print('%s; in T_11: %s: %d bad signings; |Z_q| = %s' % (name, t11, c, z))
print('systems: %d; in every one the exact set = the predicted set, |W| = 64922, |Z_11| <= 278, |Z_13| <= 76, count <= 65284; the largest count: %d' % (n, best))
