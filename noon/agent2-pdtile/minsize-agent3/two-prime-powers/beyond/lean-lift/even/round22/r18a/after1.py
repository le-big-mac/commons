"""R18a, after the reports: the referees' named multisets counted by my own programs (lib22.py with exactn.py; the
record without pairs also by float22.py, which shares no code with them).  Every number below is ASSERTED."""
import sys, time
import numpy as np
import lib22, chk22, float22

t0 = time.time()


def sprime(C, n):
    """for a class C with three classes: |E|, |S'(C)|, |III(C) minus F_0(C)|, and the set S'(C)"""
    bs = lib22.badsets(C, n)
    j1, parts = lib22.split3(C)
    N = 1 << len(C)
    F0 = bs[1]
    II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)
    for d, a in bs.items():
        if d % 3 == 0 and lib22.v3(d) == j1: II |= a
        if d % 3 == 0 and lib22.v3(d) > j1: III |= a
    sg = [lib22.sigma_bits(len(C), p) for p in parts]
    eq = (sg[0] == sg[1]) & (sg[1] == sg[2])
    return int((II & ~F0 & eq).sum()), int((II & ~F0 & ~eq).sum()), int((III & ~F0).sum()), II & ~F0 & ~eq, tuple(len(p) for p in parts)


# (a) the second referee's multiset on Z_105: not heavy, |S| = 2178
B = [81, 81, 51, 90, 90, 18, 18, 75, 75, 84, 84, 57, 24, 24, 27, 27, 33, 33, 22, 16, 86, 92]
r = lib22.pieces(B, 105)
c5 = lib22.classes(B, 5)
print('second referee, Z_105:', lib22.line(r), 'classes modulo 5', c5, 'heavy' if chk22.full5(B, 105) in chk22.HEAVY22 else 'not heavy', flush=True)
assert c5 == [5, 5, 4, 4, 4] and chk22.full5(B, 105) not in chk22.HEAVY22
assert r['S'] == 2178 and r['NpA'] == 2178 and r['NpA2'] == 2178 and r['out0'] == 89694 and r['eta_max_mult'] == 1 and r['cover_ok']

# (b) the first referee's class of eighteen on Z_1215
C = [71, 137, 176, 218, 260, 260, 320, 320, 368, 464, 557, 662, 704, 785, 785, 854, 866, 1193]
Z, Bad, F0, Np, _ = lib22.Zset(C, 1215)
e, sp, iii, Sp, split = sprime(C, 1215)
print('first referee, Z_1215: 3-split %s, classes modulo 5 %s, |Z(C)| = %d, |E| = %d, |S\'(C)| = %d, of them in Z(C): %d, |III - F_0| = %d, |N\'(C)| = %d'
      % (split, lib22.classes(C, 5), int(Z.sum()), e, sp, int((Sp & Z).sum()), iii, int(Np.sum())), flush=True)
assert split == (6, 6, 6) and int(Z.sum()) == 8468 and e == 7184 and sp == 36 and int((Sp & Z).sum()) == 36 and iii == 1248 and int(Np.sum()) == 0
assert lib22.classes(C, 5) == [6, 3, 3, 3, 3]

# (c) the third referee's multiset with twenty different values on Z_93555: the record's count, by two programs
B = [46170, 6075, 35559, 62289, 1134, 54594, 32322, 59052, 75360, 61995, 36264, 89724, 21147, 47877, 67326, 27231, 28941, 42306, 31348, 31348, 18713, 18713]
r = lib22.pieces(B, 93555)
print('third referee, Z_93555, %d different values:' % len(set(B)), lib22.line(r), flush=True)
assert len(set(B)) == 20 and r['total'] == 836930 and (r['T'], r['S'], r['W'], r['Np']) == (87516, 2048, 33728, 8206) and r['disjoint'] and r['cover_ok'] and r['XW'] == 8432
f = float22.pieces(B, 93555)
print('   the same by float22.py:', f, flush=True)
assert f == dict(total=836930, out0=131498, T=87516, S=2048, W=33728, Np=8206, XW=8432)

# the third referee's eleven pairs in case (beta) with 130636
pairs = [90452, 7118, 22979, 47219, 71702, 70931, 73805, 35846, 18203, 56905, 25965]
B = sorted(pairs + pairs)
r, tags = chk22.check(B, 93555)
print('third referee, case beta on Z_93555:', tags, lib22.line(r), flush=True)
assert tags == ['beta'] and r['out0'] == 130636 and (r['T'], r['S'], r['W'], r['Np']) == (87516, 1154, 33760, 8206) and r['XW'] == 8440 and r['splitC'] == (6, 6, 6)
assert 87516 + 4 * 8440 + 1154 + 8206 == 130636

# the third referee's class with |Z(C)| = 8330 in the case alpha
C = [5103, 5103, 981, 981, 5364, 5364, 5106, 5106, 5352, 5352, 4618, 4618, 244, 244, 7292, 7292, 8021, 8021]
Z, Bad, F0, Np, _ = lib22.Zset(C, 8505)
j1, parts = lib22.split3(C)
print('third referee, Z_8505: 3-split %s, classes modulo 5 %s, modulo 7 %s, |Z(C)| = %d' % (tuple(len(p) for p in parts), lib22.classes(C, 5), lib22.classes(C, 7), int(Z.sum())), flush=True)
assert tuple(len(p) for p in parts) == (10, 4, 4) and lib22.classes(C, 5) == [6, 4, 4, 4] and int(Z.sum()) == 8330

# the record reduced modulo 8505
rec = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
B = sorted([x % 8505 for x in rec] * 2)
r = lib22.pieces(B, 8505, deep=False)
print('the record reduced modulo 8505:', r['total'], r['out0'], flush=True)
assert r['total'] == 836928

# (d) the second referee's multiset on Z_15015: Lemma I22 (a) with equality and two signings of S for one eta
B = [6579, 5889, 5148, 3639, 4164, 1980, 14244, 4899, 8154, 8259, 4374, 4914, 12669, 5577, 2589, 489, 4134, 3429, 10639, 6721, 2444, 9911]
r = lib22.pieces(B, 15015)
print('second referee, Z_15015:', lib22.line(r), flush=True)
assert r['B'][18:20] == [10639, 6721] and r['S'] == 60 and r['NpA'] == 58 and r['ExcA'] == 2 and r['eta_max_mult'] == 2 and r['dbl_in_Exc'] and r['eta_distinct'] == 58
print('all asserted; %.0f s' % (time.time() - t0))
