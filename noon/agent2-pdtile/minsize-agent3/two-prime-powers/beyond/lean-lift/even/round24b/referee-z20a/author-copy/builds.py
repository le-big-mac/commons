"""Z20: named multisets of twenty elements, each counted exactly by zcnt (all 2^20 signings at every divisor):
|Z(C)| from the definition, the part bad at a power of 3 (Z3), the part bad at no power of 3 (Z0), |N'(C)|,
and the first witness divisors.  With 'x' as second argument the same sets are formed again with the planner's counter
exactn (another criterion: the kernel of Z[Z_d] -> Z[zeta_d]) and compared signing by signing.
usage: builds.py NAME [x]"""
import sys
import numpy as np
import zcnt
def by(res, mods): return [zcnt.crt(list(r), mods) for r in res]
M = {}
# (1) the planner's class with 31848 on Z_2025 (round24/plan/climb25.py, variant a)
M['plan31848'] = ([78, 78, 235, 272, 382, 640, 672, 920, 1312, 1320, 1428, 1428, 1450, 1604, 1604, 1717, 1829, 1829, 1855, 2002], 2025, 31848)
# (2) the same with residues modulo 7: the class of eight (0,0,1,1,2,2,3,3), each class of six (4,4,5,5,6,6)
M['seven31850'] = ([1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462], 14175, 31850)
# (3) first split (16,2,2) under H, built for 22880 + 4*2208 + 72 + 32: (residue modulo 81, modulo 25, modulo 7)
c16 = list(zip([0, 0, 9, 9, 18, 18, 3, 3, 30, 30, 57, 57, 6, 6, 6, 6], [5, 10, 15, 20, 6, 11, 16, 21, 2, 2, 2, 2, 3, 3, 3, 3], [1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]))
M['row1622'] = (by(c16 + [(1, 0, 0), (1, 1, 0), (2, 0, 0), (2, 1, 0)], [81, 25, 7]), 14175, 31816)
# (4) a signing of the kind 5 BELOW the split level: first split (8,6,6) on Z_225; one class of six is a class modulo 5,
#     (2,1,1,1,1) modulo 25, and parts as (4,1,1) modulo 9 with the four single elements together
k8 = [(0, 2)] * 4 + [(0, 3)] * 4
k6 = [(1, 5), (1, 10), (1, 15), (1, 20), (4, 0), (7, 0)]
k6b = [(2, 1)] * 6
M['below'] = (by(k8 + k6 + k6b, [9, 25]), 225, 27232 + 1440)
# (5) section 36's record of twenty as a class (the planner's pieces24.out: ten pairs on Z_2835)
M['record20'] = ([x for x in [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598] for _ in (0, 1)], 2835, 32256)
# (6) the record's class (residues modulo 81 and 5 of (2)) with the residues modulo 7 of (2): no 25 in the modulus
M['seven31778'] = ([zcnt.crt([x % 81, x % 5, x % 7], [81, 5, 7]) for x in M['seven31850'][0]], 2835, 31778)
if __name__ == '__main__':
    name = sys.argv[1]; C, n, expect = M[name]
    S = zcnt.Signings(20)
    res = zcnt.analyse(C, n, S, want_sets=len(sys.argv) > 2)
    sets = res.pop('sets', None)
    print(name, 'on Z_%d:' % n, sorted(C)); print('   classes modulo 5:', sorted([sum(1 for x in C if x % 5 == r) for r in range(5)], reverse=True) if n % 5 == 0 else '-',
          '; modulo 3:', sorted([sum(1 for x in C if x % 3 == r) for r in range(3)], reverse=True))
    print('   ', res); print('    expected before the run: |Z(C)| = %d; found %d' % (expect, res['Z']))
    assert res['Z'] == expect
    if sets is not None:
        sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
        import exactn
        S2 = exactn.Signings(20); same = True; bad2 = {}
        for d in exactn.divisors(n):
            idx = S2.bad_at(C, d); m = np.zeros(1 << 20, dtype=bool); m[idx] = True; bad2[d] = m
            same &= bool((m == sets['bad'][d]).all())
        Z = np.zeros(1 << 20, dtype=bool)
        for d in bad2:
            j = zcnt.v3(d)
            if j == 0: continue
            ok = bad2[d].copy()
            for g in zcnt.divisors(d // 3 ** j): ok &= ~bad2[g]
            Z |= ok
        print('    exactn: the sets of signings bad at d equal mine at every one of the %d divisors: %s; |Z(C)| by exactn: %d' % (len(bad2), same, int(Z.sum())))
        assert same and int(Z.sum()) == expect
