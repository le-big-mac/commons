"""Referee copy B: Lemma E7 (pattern 7: P(N_d) <= H_6 = 4097/8388608) by enumeration, and the constants h_6, h_7.

(A) constants: P_n(w) exactly; h_Q(n) = sum over w != 0 of P_n(w)^Q for even n; c*_n = max over w != 0.
(B) the formula of the proof for one cell: sum over even w != 0 of the product of P_(n_y)(w), y = 1..6, maximised over
    all multisets of six class sizes in a range.
(C) the definition (engB: divisibility by Phi_d, all signings through the sums at the residues) against the formula
    and against H_6: decorations on Z_7 (every multiset of six class sizes in a range, with 0 or 1 copies of 0),
    and on Z_49 with one cell (7 x the former) and two cells."""
import itertools, math, sys, time
from fractions import Fraction as Fr
from engB import analyse

def P(n, w):
    if (n + w) % 2 or abs(w) > n: return Fr(0)
    return Fr(math.comb(n, (n + w) // 2), 2 ** n)
def h(Q, n): return sum(P(n, w) ** Q for w in range(-n, n + 1) if w)
def cstar(n): return max(P(n, w) for w in range(1, n + 1))

H6 = Fr(4097, 8388608); H7 = Fr(16385, 134217728)
print("== (A) constants ==")
for Q, H in ((4, Fr(257, 32768)), (6, H6), (7, H7)):
    vals = {n: h(Q, n) for n in range(2, 202, 2)}
    best = max(vals, key=vals.get)
    print(f"h_{Q}: largest over even n <= 200 at n = {best}: {vals[best]} (claimed {H}: {vals[best] == H}); h(2) = {vals[2]}, h(4) = {vals[4]}, h(6) = {float(vals[6]):.6e}, h(8) = {float(vals[8]):.6e}, h(10) = {float(vals[10]):.6e}")
    print(f"     decreasing from n = 4 on (to 200): {all(vals[n + 2] < vals[n] for n in range(4, 200, 2))}")
print("c*_10 =", cstar(10), "; (c*_10)^5 = %.6e (text: < 3.63e-4), H_6 = %.6e; (c*_10)^6 = %.6e (text: < 7.5e-5), H_7 = %.6e" % (float(cstar(10) ** 5), float(H6), float(cstar(10) ** 6), float(H7)))
print("c*_n = P_n(2) and decreasing for even 4 <= n <= 400:", all(cstar(n) == P(n, 2) for n in range(2, 402, 2)) and all(cstar(n + 2) < cstar(n) for n in range(4, 400, 2)), "; c*_2 = c*_4 =", cstar(2), cstar(4))
print("h_6(6) < 3.33e-4:", float(h(6, 6)) < 3.33e-4, "; h_6(8) < 2.23e-4:", float(h(6, 8)) < 2.23e-4, "; h_7(6) < 7.8e-5:", float(h(7, 6)) < 7.8e-5, "; h_7(8) < 4.9e-5:", float(h(7, 8)) < 4.9e-5)
print("for even m >= 10: h_Q(m) <= (c*_m)^(Q-1) * sum of P = (c*_m)^(Q-1) <= (c*_10)^(Q-1); below H_6:", cstar(10) ** 5 < H6, "; below H_7:", cstar(10) ** 6 < H7)

print("== (B) the one-cell formula, every multiset of six even sizes in {2, ..., 24} ==")
def formula(ns):
    m = min(ns)
    return sum(math.prod(P(n, w) for n in ns) for w in range(-m, m + 1) if w and w % 2 == 0)
best = (Fr(0), None); second = (Fr(0), None); cnt = 0
for ns in itertools.combinations_with_replacement(range(2, 26, 2), 6):
    f = formula(ns); cnt += 1
    if f > best[0]: second = best; best = (f, ns)
    elif f > second[0]: second = (f, ns)
print(f"{cnt} multisets; largest {best[0]} at {best[1]} (ratio to H_6: {float(best[0] / H6):.6f}); next {second[0]} = {float(second[0] / H6):.6f} H_6 at {second[1]}; any above H_6: {best[0] > H6}")

print("== (C) the definition against the formula and against H_6 ==")
t = time.time()
# Z_7: sizes 0..5 in the six classes (sorted multisets), n_0 in {0, 1}
cnt = 0; pos = 0; worst = Fr(0); bad = 0; mism = 0
for ns in itertools.combinations_with_replacement(range(0, 6), 6):
    if sum(ns) == 0: continue
    for n0 in (0, 1):
        D = [0] * n0 + [y for y, n in zip(range(1, 7), ns) for _ in range(n)]
        a = analyse(D, 7); s = a['N'][7]; cnt += 1
        f = formula(ns) if all(n % 2 == 0 and n >= 2 for n in ns) else Fr(0)
        mism += (s != f); pos += s > 0; bad += s > H6; worst = max(worst, s / H6)
print(f"Z_7, sizes 0..5 (sorted) with 0 or 1 zeros: {cnt} decorations, N_7 > 0 in {pos}, formula differs in {mism}, above H_6: {bad}, largest ratio to H_6: {worst} = {float(worst):.6f}  ({time.time() - t:.0f} s)", flush=True)
# Z_7: sizes in {2, 4, 6} unsorted placements are the same up to the formula; take sorted multisets of {2,4,6}, and a few permuted
cnt = 0; pos = 0; worst = Fr(0); bad = 0; mism = 0; eq = []
for ns in itertools.combinations_with_replacement((2, 4, 6), 6):
    if math.prod(n + 1 for n in ns) > 60000: continue
    for perm in (ns, ns[::-1], (ns[2], ns[5], ns[0], ns[3], ns[1], ns[4])):
        D = [y for y, n in zip(range(1, 7), perm) for _ in range(n)]
        a = analyse(D, 7); s = a['N'][7]; cnt += 1
        mism += (s != formula(ns)); pos += s > 0; bad += s > H6; worst = max(worst, s / H6)
        if s == H6: eq.append(perm)
        assert a['K_same'] == 1 + s, (D, a['K_same'], s)
print(f"Z_7, sizes in {{2,4,6}} (sorted multisets with at most 60000 vectors of sums, three placements each): {cnt} decorations, N_7 > 0 in {pos}, formula differs in {mism}, above H_6: {bad}, largest ratio: {worst}; equal to H_6 at {sorted(set(eq))}; K_same = 1 + N_7 in all  ({time.time() - t:.0f} s)", flush=True)
# Z_49, one cell: 7 x (fours), and with zeros and an odd number of elements
D = [7 * y for y in range(1, 7) for _ in range(4)]
for extra in ([], [0], [0, 0, 0]):
    a = analyse(D + extra, 49); print(f"Z_49, one cell, fours at 7, 14, ..., 42, {len(extra)} zeros: N_49 = {a['N'][49]} (H_6: {a['N'][49] == H6}), N_7 = {a['N'][7]}, K_same = {a['K_same']}", flush=True)
# Z_49, two cells, level 1 of 7 not live (only the classes 0 and c modulo 7 occupied): the bound of Lemma E-circle is 1/2048
cnt = 0; pos = 0; worst = Fr(0); bad = 0; bad2 = 0; arg = None
zero_opts = [(1,) * 6, (2,) * 6, (3,) * 6, (1, 1, 1, 1, 1, 3), (2, 2, 2, 2, 2, 4), (1, 1, 1, 3, 3, 3), (2, 2, 2, 2, 2, 0), (1, 1, 1, 1, 1, 2), (4, 2, 4, 2, 4, 2)]
side_opts = [(1,) * 7, (2,) * 7, (1, 1, 1, 1, 1, 1, 3), (2, 2, 2, 2, 2, 2, 0), (1, 1, 1, 1, 1, 1, 0), (2, 0, 0, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0, 0), (2, 2, 2, 2, 2, 2, 4), (1, 1, 1, 1, 1, 1, 2), (3, 1, 1, 1, 1, 1, 1), (2, 2, 0, 0, 0, 0, 0)]
for zo in zero_opts:
    for so in side_opts:
        for c in (1, 3):
            for n0 in (0, 1):
                D = [0] * n0 + [7 * y for y, n in zip(range(1, 7), zo) for _ in range(n)] + [c + 7 * t for t, n in zip(range(7), so) for _ in range(n)]
                if math.prod(D.count(x) + 1 for x in set(D)) > 3000000: continue
                a = analyse(D, 49); s = a['N'][49]; cnt += 1
                assert a['N'][7] == 0
                pos += s > 0; bad += s > H6; bad2 += s > Fr(1, 2048)
                if s / H6 > worst: worst = s / H6; arg = D
print(f"Z_49, two cells (the zero cell and one class modulo 7), level 1 of 7 not live: {cnt} decorations, N_49 > 0 in {pos}, above H_6: {bad}, above 1/2048: {bad2}, largest ratio to H_6: {worst} = {float(worst):.6f} at {arg}  ({time.time() - t:.0f} s)")
