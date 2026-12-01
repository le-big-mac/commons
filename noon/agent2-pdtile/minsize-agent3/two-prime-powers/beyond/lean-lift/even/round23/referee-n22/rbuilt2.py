# Referee's second set of built multisets: the single numbers and the forms the text names; every clause asserted by rcheck.check.
import random, sys
import rcount as rc, rcheck as ck

rnd = random.Random(3)
ID = list(range(22))
def big_and_singles(p, T, k=1, base=None):
    """residues mod p^k: the elements of T in one class, every other element alone (needs 22 - len(T) <= p - 1)"""
    labs = rnd.sample(range(1, p), 22 - len(T))
    res = []; j = 0
    for t in ID:
        if t in T:
            res.append(0)
        else:
            res.append(labs[j]); j += 1
    return res
def line(name, n, B, r):
    print('%s n = %d Nprime = %d A = %d pure5 = %d Nq = %s Aq = %s Lprime = %d heavy = %s s7 = %s' % (
        name, n, r['Nprime'], r['A'], r['pure5'], dict(sorted(r['Nq'].items())), dict(sorted(r['Aq'].items())), r['Lprime'], r['heavy'], r['s7']), flush=True)
    return r

# the nested single structures (the form of Remark D): 5-singles 0..3, 7-singles 4..9, the class of twelve of 11 = 0..11,
# the class of ten of 13 = 0..9, the class of six of 17 = 4..9, the class of four of 19 = 0..3
res = {5: big_and_singles(5, set(range(4, 22))), 7: big_and_singles(7, set(range(0, 4)) | set(range(10, 22))),
       11: big_and_singles(11, set(range(0, 12))), 13: big_and_singles(13, set(range(0, 10))),
       17: big_and_singles(17, set(range(4, 10))), 19: big_and_singles(19, set(range(0, 4)))}
n = 5 * 7 * 11 * 13 * 17 * 19
B = ck.crt(res, n); r = line('nested singles (Remark D form)', n, B, ck.check(B, n))
assert r['Nprime'] == 3848 and r.get('remarkD'), r['Nprime']
print('   [asserted: 3848, and the form of Remark D]')
B = ck.crt({q: res[q] for q in (5, 7)}, 35); r = line('  the same on Z_35', 35, B, ck.check(B, 35)); assert r['Nq'][7] == 3432
B = ck.crt({q: res[q] for q in (5, 7, 11)}, 385); r = line('  the same on Z_385', 385, B, ck.check(B, 385)); assert r['Nq'][11] == 322 and r['Aq'][11] == 70
# 13 alone at its best: T13 u {b0} = (7,1^4) at 5, (5,1^6) at 7, (1^11) at 11
T13 = set(range(0, 10))
res = {13: big_and_singles(13, T13), 5: big_and_singles(5, set(range(4, 22))), 7: big_and_singles(7, set(range(0, 4)) | set(range(10, 22))),
       11: [t if t < 10 else 10 for t in ID]}
B = ck.crt(res, 5005); r = line('13 with ((10,1^12);0)', 5005, B, ck.check(B, 5005)); assert r['Nq'][13] == 92 and r['Aq'][13] == 22
# 17 and 19
res = {17: big_and_singles(17, set(range(0, 6))), 5: big_and_singles(5, set(range(4, 22))), 7: [t + 1 if t < 6 else 0 for t in ID]}
B = ck.crt(res, 595); r = line('17 with ((6,1^16);0)', 595, B, ck.check(B, 595)); assert r['Nq'][17] == 8 and r['Aq'][17] == 2
res = {19: big_and_singles(19, set(range(0, 4))), 5: [t + 1 if t < 4 else 0 for t in ID]}
B = ck.crt(res, 95); r = line('19 with ((4,1^18);0)', 95, B, ck.check(B, 95)); assert r['Nq'][19] == 2
# Lemma F22: (10,2^6) with K = (4,1^6) at the second level of 7 and the four as a class of 5 with the single ones ... (1^5) at 5
# K = elements 0..9: 0..3 the subclass of four, 4..9 single at level 2; pairs (10,11), ..., (20,21)
r49 = []
for t in ID:
    if t < 10:
        r49.append(0 + 7 * (0 if t < 4 else t - 3))
    else:
        r49.append((t - 10) // 2 + 1 + 7 * rnd.randrange(7))
# pairs must stay pairs modulo 49: same second digit within a pair
for t in range(10, 22, 2):
    r49[t + 1] = r49[t]
r5 = [(t + 1) if t < 4 else 0 for t in ID]            # T u {b0} = (1^5) at 5 for the four and one single element of K
B = ck.crt({49: r49, 5: r5}, 245); r = line('F22 (10,2^6)', 245, B, ck.check(B, 245)); assert r['Lprime'] == 128
# (7,5,2^5): K = 0..6 as (1^7) at level 2; the class of five 7..11 as (1^5) at 5; pairs
r49 = []
for t in ID:
    if t < 7:
        r49.append(0 + 7 * t)
    elif t < 12:
        r49.append(1)
    else:
        r49.append((t - 12) // 2 + 2)
r5 = [(t - 7) if 7 <= t < 12 else 0 for t in ID]
B = ck.crt({49: r49, 5: r5}, 245); r = line('F22 (7,5,2^5)', 245, B, ck.check(B, 245)); assert r['Lprime'] == 128
# ((4^5); 2) at the second level of 5 : 4100
r25 = [0 + 5 * (t // 4) if t < 20 else 1 for t in ID]
B = ck.crt({25: r25}, 25); r = line('((4^5);2)', 25, B, ck.check(B, 25)); assert r['Nprime'] == 4100
res = {25: r25, 7: ck.by_sizes((4,4,4,4,2,2,2), random.Random(5).sample(ID, 22), 7, rnd), 11: ck.by_sizes((2,) * 11, random.Random(6).sample(ID, 22), 11, rnd)}
B = ck.crt(res, 1925); r = line('((4^5);2) with 514', 1925, B, ck.check(B, 1925)); assert r['Nprime'] == 4614
# the five structures of 7 with (2^11): A = A_7 + 2
for s7, v in ck.FIVE7.items():
    res = {7: ck.by_sizes(s7, random.Random(8).sample(ID, 22), 7, rnd), 11: ck.by_sizes((2,) * 11, random.Random(9).sample(ID, 22), 11, rnd)}
    B = ck.crt(res, 77); r = line('7: %s with (2^11)' % (s7,), 77, B, ck.check(B, 77)); assert r['A'] == v + 2
print('all built multisets passed every clause')
