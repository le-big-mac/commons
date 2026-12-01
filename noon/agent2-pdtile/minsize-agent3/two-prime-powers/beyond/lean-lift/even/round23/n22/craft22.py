"""N22: multisets built to meet, or to come near, single numbers of Lemmas F22, C22, A22, N22; exact counts
(cnt22.analyse and, where a divisor is named, cnt22.bad_sets).  The expected numbers are asserted."""
import random
import numpy as np
import cnt22, build22
rng = random.Random(22)
def perm(q):
    p = list(range(q)); rng.shuffle(p); return p
def relabel(l, q):
    p = perm(q); return [p[x] for x in l]
def run(name, lists, mods, expect):
    lists = [relabel(l, q) if q in (5, 7, 11, 13, 17, 19) else l for l, q in zip(lists, mods)]
    B, n = build22.build(lists, mods); res, bs = cnt22.analyse(B, n)
    F0 = bs[1]; least = {}
    seen = np.zeros_like(F0)
    for d in sorted(bs):
        if d == 1: continue
        new = bs[d] & ~F0 & ~seen; seen |= bs[d]
        if new.sum(): least[d] = 2 * int(new.sum())
    print(name, ' n =', n, ' B =', B); print('    counts:', {k: v for k, v in res.items() if k != 'live'}, ' live levels:', res['live']); print('    outside sum 0, by the least divisor:', least)
    for k, v in expect.items():
        got = res[k] if isinstance(k, str) else least.get(k, 0)
        assert got == v, (name, k, got, v)
    print('    asserted:', expect, flush=True)
    return res
# C1: 7: ((16,1^6); 0); 5: the class of sixteen with one single element is (13,1,1,1,1), the single elements of 7 congruent modulo 5
m7 = [0] * 16 + [1, 2, 3, 4, 5, 6]
run('C1a (N_7: 3432)', [[0] * 13 + [1, 2, 3] + [4] * 6, m7], [5, 7], {'N7': 3432, 'Nprime': 3432})
run('C1b (N_7: 3432)', [[0] * 12 + [1, 2, 3, 4] + [0] * 6, m7], [5, 7], {'N7': 3432})
# C2: 11: ((12,1^10); 0); the class of twelve with one single element is (9,1,1,1,1) at 5 and (7,1^6) at 7
m11 = [0] * 12 + list(range(1, 11))
run('C2 (N_11: 252 + 70)', [[0] * 8 + [1, 2, 3, 4] + [0] * 10, [0] * 6 + [1, 2, 3, 4, 5, 6] + [0] * 10, m11], [5, 7, 11], {'N11': 322, 'a11': 70})
# C3: 13: ((10,1^12); 0); the class of ten with one single element is (7,1,1,1,1) at 5, (5,1^6) at 7, (1^11) at 11
m13 = [0] * 10 + list(range(1, 13))
run('C3 (N_13: 70 + 20 + 2)', [[0] * 6 + [1, 2, 3, 4] + [0] * 12, [0] * 4 + [1, 2, 3, 4, 5, 6] + [0] * 12, list(range(1, 11)) + [0] * 12, m13], [5, 7, 11, 13], {'N13': 92, 'a13': 22})
# C4: 17: ((6,1^16); 0); the class of six with one single element is (3,1,1,1,1) at 5 and (1^7) at 7
m17 = [0] * 6 + list(range(1, 17))
run('C4 (N_17: 6 + 2)', [[0] * 2 + [1, 2, 3, 4] + [0] * 16, [1, 2, 3, 4, 5, 6] + [0] * 16, m17], [5, 7, 17], {'N17': 8, 'a17': 2})
# C5: 19: ((4,1^18); 0); the class of four with one single element is (1^5) at 5
m19 = [0] * 4 + list(range(1, 19))
run('C5 (N_19: 2)', [[1, 2, 3, 4] + [0] * 18, m19], [5, 19], {'N19': 2})
# C6a: Lemma F22, (10,2^6) at 7; the class K of ten is (4,1^6) modulo 49; its four with one single element are (1^5) at 5
pairs = [c for c in range(1, 7) for _ in range(2)]
m49 = [0 + 7 * 0] * 4 + [0 + 7 * t for t in range(1, 7)] + [c + 7 * (c % 3) for c in pairs]
m5 = [0, 1, 2, 3] + [4] * 6 + [c % 5 for c in pairs]
run('C6a (F22: 128 at 245, (10,2^6))', [m5, m49], [5, 49], {245: 128})
# C6b: Lemma F22, (7,5,2^5) at 7; the class K of seven is (1^7) modulo 49; the class of five is (1^5) at 5
pairs = [c for c in range(2, 7) for _ in range(2)]
m49 = [0 + 7 * t for t in range(7)] + [1 + 7 * 2] * 5 + [c + 7 * (c % 3) for c in pairs]
m5 = [0] * 7 + [0, 1, 2, 3, 4] + [c % 5 for c in pairs]
run('C6b (F22: 128 at 245, (7,5,2^5))', [m5, m49], [5, 49], {245: 128})
# C8: (12,4,2,2,2) at 5 with the set T'' (fourteen equal signs on the class of twelve with a class of two, at 5 * 7)
m5 = [0] * 12 + [1] * 4 + [2, 2, 3, 3, 4, 4]
m7 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5] + [6, 6, 0, 0] + [6] * 6
r = run("C8 ((12,4,2,2,2) at 5, T'' at 35)", [m5, m7], [5, 7], {35: 4, 'pure5': 6336})
# C9: (14,2,2,2,2) at 5, the class of fourteen is (4,4,2,2,2) modulo 25: T(B, i) has 32 * 16 signings
m25 = [0 + 5 * 0] * 4 + [0 + 5 * 1] * 4 + [0 + 5 * 2] * 2 + [0 + 5 * 3] * 2 + [0 + 5 * 4] * 2 + [1 + 5 * 1] * 2 + [2 + 5 * 2] * 2 + [3 + 5 * 0] * 2 + [4 + 5 * 3] * 2
run('C9 ((14,2,2,2,2) at 5 with a second level: 6006 + 512)', [m25], [25], {'pure5': 6518, 5: 6006, 25: 512})
# C9b: (12,4,2,2,2), the class of twelve is (4,2,2,2,2) modulo 25: 8 * 6 * 8 = 384
m25 = [0 + 5 * 0] * 4 + [0 + 5 * 1] * 2 + [0 + 5 * 2] * 2 + [0 + 5 * 3] * 2 + [0 + 5 * 4] * 2 + [1 + 5 * 1] * 4 + [2 + 5 * 2] * 2 + [3 + 5 * 0] * 2 + [4 + 5 * 3] * 2
run('C9b ((12,4,2,2,2) at 5 with a second level: 6336 + 384)', [m25], [25], {'pure5': 6720, 5: 6336, 25: 384})
# C10: ((4,4,4,4,4); 2) at the second level of 5: 4100
m25 = [0 + 5 * t for t in range(5) for _ in range(4)] + [1 + 5 * 2] * 2
run('C10 (((4,4,4,4,4); 2): 4100)', [m25], [25], {'pure5': 4100, 'Nprime': 4100})
# C11: the multiset of section 36 with 836512 bad signings on Z_2835 (first split (18,2,2)): its N'
B = [104, 104, 752, 752, 827, 827, 1201, 1201, 1223, 1223, 1757, 1757, 2000, 2000, 2249, 2249, 2706, 2706, 2708, 2708, 2780, 2780]
res, bs = cnt22.analyse(B, 2835); print('C11 (the multiset of section 36 on Z_2835):', {k: v for k, v in res.items() if k != 'live'}, ' all bad signings:', cnt22.count_all(B, 2835))
print('all asserted')
