"""R20a: the arithmetic of the text, asserted (no signings).  usage: sums.py"""
from math import comb
from itertools import product


def Cs(k, w):
    return comb(k, (k + w) // 2) if (k + w) % 2 == 0 and abs(w) <= k else 0


T = 2 * comb(20, 11)
assert T == 335920
assert comb(24, 12) == 2704156 and 2704156 + 501954 == 3206110
# five equal sums: p(s) of the lists used
def pure(s):
    return sum(__import__('math').prod(Cs(k, w) for k in s) for w in range(-24, 25) if w != 0)
assert pure((6, 6, 4, 4, 4)) == 28872 and pure((6, 6, 4, 4, 2)) == 7200 and pure((6, 4, 4, 4, 4)) == 7692
# Lemma SP (beta): the classes of A = B minus P' are (c_1 in C) u P of four, c_2 of six, three of four; c_1 in C has two elements
q = sum(Cs(6, w) * Cs(4, w) ** 3 * Cs(2, w + t) for w in range(-6, 7) if w != 0 for t in (2, -2))
assert q == 3852 and q + 514 == 4366
# the same with the names of R18b's Q(s, a): the class of the pairs has |c_a| - 4 elements in C
def Q(s, a):
    return sum(__import__('math').prod(Cs(k, w) for j, k in enumerate(s) if j != a) * Cs(s[a] - 4, w + t) for w in range(-24, 25) if w != 0 for t in (2, -2))
assert Q((6, 6, 4, 4, 4), 0) == 3852
assert Q((6, 6, 4, 4, 4), 2) == 7200            # case (alpha): the pattern Q5; it is p(6,6,4,4,2) with the class of two at one sign
assert Q((6, 4, 4, 4, 4), 0) == 1026 and Q((6, 4, 4, 4, 4), 1) == 1920      # R18b's numbers for twenty-two
# seven equal sums 2 or -2 on (4,4,4,4,2,2,2)
assert 2 * comb(4, 3) ** 4 * comb(2, 2) ** 3 == 512
# the sums of Theorem R24 and Lemma X7
assert T + 4 * 31848 + 7714 + 30928 == 501954
assert T + 4 * 31850 + 7714 + 28872 + 2016 == 501922
assert T + 4 * 31850 + 7714 + 28872 + 1920 + 8 == 501834
assert T + 4 * 31850 + (7714 - 512) + 30928 == 501450
assert T + 4 * 32428 + 4366 + 30928 == 500926
assert T + 4 * 32346 + 4366 + 30928 == 500598
assert T + 4 * 32872 + 4366 + 30928 == 502702
assert T + 4 * 32872 + 514 + 30928 == 498850
assert T + 4 * 32428 + 5174 + 30928 == 501734
assert T + 4 * 32346 + 5174 + 30928 == 501406
assert T + 4 * 32872 + 5174 + 30928 == 503510
assert 27232 + 4544 + 72 + 2 == 31850 and 27232 + 4544 + 72 == 31848 and 31848 - 27232 - 72 == 4544
E866 = sum(Cs(8, u) * Cs(6, u) ** 2 for u in range(-8, 9) if u != 0)
assert E866 == 27232
assert 3 ** 5 * 5 ** 2 * 7 * 11 == 467775
# Lemma III+: the function G of R866's proof on the weak orders of three levels, and with one class without O
Z = {'C': 70, 1: 20, 2: 20}; o = {'C': 8, 1: 2, 2: 2}; zb = {'C': 24, 1: 8, 2: 8}
def G(a, ts=('C', 1, 2)):
    tot = 0
    for v in sorted(set(a[t] for t in ts)):
        z = {t: (Z[t] if v < a[t] else zb[t]) for t in ts}
        p1 = 1; p0 = 1
        for t in ts:
            p1 *= (o[t] if v == a[t] else 0) + z[t]; p0 *= z[t]
        tot += p1 - p0
    return tot
vals = {}
for aC, a1, a2 in product(range(3), repeat=3):
    vals[(aC, a1, a2)] = G({'C': aC, 1: a1, 2: a2})
assert max(vals.values()) == 4544
assert all((aC < a1 and aC < a2 and a1 != a2) for (aC, a1, a2), g in vals.items() if g > 4464)
assert sorted(set(vals.values()), reverse=True)[:3] == [4544, 4464, 4432]
assert vals[(0, 1, 2)] == 4544 and vals[(1, 0, 2)] == 4464 and vals[(2, 0, 1)] == 4432 and vals[(0, 1, 1)] == 4064
# one class of six without O (its factor is 20 throughout), or the class of eight without O (factor 70)
two = max(G({'C': aC, 1: a1}, ts=('C', 1)) for aC, a1 in product(range(2), repeat=2))
assert two == 208 and 20 * two == 4160
six = max(G({1: a1, 2: a2}, ts=(1, 2)) for a1, a2 in product(range(2), repeat=2))
assert six == 56 and 70 * six == 3920
# Lemma V22: the two kinds, by enumeration of the class sums (u on the classes of odd size, v on those of even size)
def v22(sizes):
    odd = [k for k in sizes if k % 2]; even = [k for k in sizes if k % 2 == 0]
    ki = 0
    for u in range(-5, 6, 2):
        for vv in range(-6, 7, 2):
            if abs(u - vv) in (7, 11):
                w = 1
                for k in odd: w *= Cs(k, u)
                for k in even: w *= Cs(k, vv)
                ki += w
    kk = 2 * Cs(4, 0) ** 3 if sizes == (5, 5, 4, 4, 4) else 0
    return ki, kk
assert v22((5, 5, 4, 4, 4)) == (178, 432) and v22((6, 5, 4, 4, 3)) == (60, 0) and v22((6, 6, 4, 3, 3)) == (72, 0)
assert 514 + 610 == 1124 and 2 * 1124 == 2248 and 514 + 60 == 574 and 514 + 72 == 586
assert T + 4 * 32872 + 2248 + 30928 == 500584
# Lemma Y20
E1622 = sum(Cs(16, u) * Cs(2, u) ** 2 for u in range(-16, 17) if u != 0)
assert E1622 == 22880 == 2 * comb(16, 9) and 544 + 34 == 578 and 22880 + 578 + 8904 == 32362 and 4 * 2226 == 8904 and 32362 <= 32428
assert T + 4 * 32362 + 4366 + 30928 == 500662
assert 22880 + 544 + 8904 == 32328 and 22880 + 1088 + 8904 == 32872
# after the referees' reports
assert 22880 + 544 + 8904 == 32328 and T + 4 * 32328 + 4366 + 30928 == 500526 and 484 + 34 == 518 and 518 <= 544
assert 1124 + 610 == 1734 and 574 + 60 == 634 and 586 + 72 == 658 and T + 4 * 32872 + 1734 + 30928 == 500070
assert T + 4 * 31848 + (7200 + 512) + 30920 == 501944          # 11 does not divide the modulus
assert 27232 + 4464 + 72 + 2 == 31770 and T + 4 * 31816 + 7714 + 30928 == 501826      # 3^5 does not
assert 31776 + 2 == 31778 and T + 4 * 31778 + 7714 + 30928 == 501674                   # 25 does not
assert T + 4 * 31848 + 7714 + 28880 == 499906                  # 7 does not
assert T + 4 * 32428 + 4366 + 28880 <= 499906 and T + 4 * 32872 + 2248 + 28880 <= 499906 and T + 4 * 32872 + 514 + 28880 <= 499906
assert max(500926, 500584, 498850) < 501674
assert 27232 + 850 + 4544 == 32626 and T + 4 * 32626 + 4366 + 30928 == 501718
assert 7714 - 256 == 7458 and 2 * comb(4, 3) ** 3 * 2 == 256 and T + 4 * 31850 + 7458 + 30800 == 501578
assert 2704156 + 501450 == 3205606 and 2704156 + 501952 == 3206108
print('RESULT: the sums added after the reports asserted (32328, 500526; 1734, 634, 658, 500070; 501944, 501826, 501674, 499906; 32626, 501718; 7458, 501578)')
print('RESULT: the sums of the text as returned asserted, of which 500662, 500584, 2248, 578 and 32362 are no longer numbers of the text (335920; 3852; 512; 501954, 501922, 501834, 501450, 500926, 500662, 500598, 502702, 498850, 500584; Lemma V22: 178 + 432, 60, 72, 1124, 2248; Lemma Y20: 22880, 578, 32362; G: 4544 only for a_C < a_1 < a_2 or a_C < a_2 < a_1, otherwise at most 4464; 4160; 3920)')
