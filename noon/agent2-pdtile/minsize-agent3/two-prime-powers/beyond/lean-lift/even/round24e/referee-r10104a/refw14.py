# Referee (second look): the clause added to Lemma S10104+: the weight of N_5 of fourteen elements that are one full group
# (4,4,2,2,2) or (6,2,2,2,2) at 5, over every marking of four of them as Z; N_5 from the definition (refpi.bad_at).
import itertools
import numpy as np
from math import comb
from refpi import bad_at, signs
E14 = signs(14); s14 = E14.sum(1).astype(np.int64)
def run(name, res5, formula, key, res7=None):
    if res7 is None:
        A = list(res5); n = 5; divs = [5]
    else:
        A = [(21 * a + 15 * b) % 35 for a, b in zip(res5, res7)]; n = 35; divs = [5, 7, 35]   # 21 = 1 mod 5, 0 mod 7; 15 = 0 mod 5, 1 mod 7
        assert all(x % 5 == a and x % 7 == b for x, a, b in zip(A, res5, res7))
    Np = np.zeros(1 << 14, dtype=bool)
    for d in divs: Np |= bad_at(A, d)
    Np &= (s14 != 0)
    N5 = bad_at(A, 5) & (s14 != 0)
    th = E14[Np].astype(np.int64); best = (-1, None); cnt = 0; most252 = 0; vals = {}
    for Z in itertools.combinations(range(14), 4):
        tau = -th[:, list(Z)].sum(1)
        w = sum(comb(10, (10 + int(t)) // 2) for t in tau); cnt += 1
        k = key(Z); f = formula(*k) + (0 if res7 is None else 240)
        assert w == f, (name, Z, w, f)
        vals.setdefault(k, set()).add(w)
        most252 = max(most252, int((tau == 0).sum()))
        if w > best[0]: best = (w, Z)
    assert all(len(v) == 1 for v in vals.values())
    print(f"{name}: Z_{n}: |N'| = {int(Np.sum())}, of them bad at 5: {int(N5.sum())}; {cnt} markings of four elements, the weight of each equal to the formula (ASSERTED); the largest weight {best[0]} at the positions {best[1]} of residues modulo 5 {res5}; the most signings of weight 252 for one marking: {most252}; the weight by (the numbers of marked elements in the large classes): { {k: sorted(v)[0] for k, v in sorted(vals.items())} }", flush=True)
    return best[0]
g1 = [0,0,0,0,1,1,1,1,2,2,3,3,4,4]; g2 = [0]*6 + [1,1,2,2,3,3,4,4]
f1 = lambda p, q: 2 * (1920 + 360 * (p + q) - 48 * p * q)
f2 = lambda p: 2 * (252 * comb(p, 2) + 210 * p * (6 - p) + 120 * comb(6 - p, 2))
k1 = lambda Z: (sum(1 for i in Z if i < 4), sum(1 for i in Z if 4 <= i < 8))
k2 = lambda Z: (sum(1 for i in Z if i < 6),)
a = run("one full group (4,4,2,2,2)", g1, f1, k1); b = run("one full group (6,2,2,2,2)", g2, f2, k2)
assert (a, b) == (6720, 6624)
# with 7: two elements in each class modulo 7, so that the two signings with fourteen equal signs are bad at 7
c = run("one full group (4,4,2,2,2) at 5 and (2,2,2,2,2,2,2) at 7", g1, f1, k1, res7=[0,1,2,3,0,1,2,3,4,5,4,5,6,6])
d = run("one full group (6,2,2,2,2) at 5 and (2,2,2,2,2,2,2) at 7", g2, f2, k2, res7=[0,1,2,3,4,5,0,1,2,3,4,5,6,6])
assert (c, d) == (6960, 6864)
print("sums: 578 + 2*6960 =", 578 + 2 * 6960, "; 381600 + 14498 + 70680 + 30928 =", 381600 + 14498 + 70680 + 30928, "; max(22*252, 6960) =", max(22 * 252, 6960),
      "; 381600 + 15506 + 70680 + 30928 =", 381600 + 15506 + 70680 + 30928)
# (V5): the two new columns; part 0: the three sentences
for lst, was, without in (("(12,4,4,2,2)", 28552, 28584), ("(14,4,2,2,2)", 27616, 27904), ("(16,2,2,2,2)", 26984, 27368), ("(12,6,2,2,2)", 27096, 27126)):
    print(lst, was, "form (a)", 381600 + 17714 + 70680 + was, "form (b)", 381600 + 15698 + 70680 + was, "| without the two propositions", without,
          "form (a)", 381600 + 17714 + 70680 + without, "form (b)", 381600 + 15698 + 70680 + without, "| difference", without - was)
print("T+ and t'': 24024 + 1536 + 2056 =", 24024 + 1536 + 2056, "; 24024 + 1632 + 192 + 2056 =", 24024 + 1632 + 192 + 2056, "; 22880 + 2048 + 2056 =", 22880 + 2048 + 2056,
      "; 22880 + 2176 + 256 + 2056 =", 22880 + 2176 + 256 + 2056, "; 25344 + 1152 + 2056 =", 25344 + 1152 + 2056, "(+32:", 25344 + 1152 + 2056 + 32, "); 23760 + 1280 + 2056 =", 23760 + 1280 + 2056, "(+30:", 23760 + 1280 + 2056 + 30, ")")
print("part 0: 11952 - 11780 =", 11952 - 11780, "; times 6 =", 6 * (11952 - 11780), "; 381600 + 17714 + 6*11952 + 30928 =", 381600 + 17714 + 6 * 11952 + 30928,
      "; 501954 - 498906 =", 501954 - 498906, "= 6 *", (501954 - 498906) / 6, "; 381600 + 15698 + 71712 + 30928 =", 381600 + 15698 + 71712 + 30928, "; 6*11952 =", 6 * 11952)
print("Remark L: 2704156 + 381600 + 6736 + 65136 + 27616 =", 2704156 + 381600 + 6736 + 65136 + 27616, "; 3206110 - 3185244 =", 3206110 - 3185244, "; 3205078 - 3185244 =", 3205078 - 3185244,
      "; 3203062 - 3185244 =", 3203062 - 3185244, "; 6736 + 27616 =", 6736 + 27616, "; 17714 + 30928 =", 17714 + 30928, "; 15698 + 30928 =", 15698 + 30928,
      "; (70680 - 65136) + (48642 - 34352) =", (70680 - 65136) + (48642 - 34352), "; 2704156 + 496698 =", 2704156 + 496698, "; 3185244 - 3182932 =", 3185244 - 3182932,
      "; 1112 + 30920 =", 1112 + 30920, "; 6736 + 26072 =", 6736 + 26072, "; 3183700 - 3182924 =", 3183700 - 3182924)
