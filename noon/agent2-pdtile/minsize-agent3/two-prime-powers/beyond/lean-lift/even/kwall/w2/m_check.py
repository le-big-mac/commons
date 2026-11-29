"""The first text's missing statement (M): for even n_1, n_2 >= 2 and every d = 3*5^j | L, P(v_d new at d, v_d = r mod 2) <= 1/256.
Checked here case by case from the bounds of this text's own statements (q = 5), in exact fractions:
  one cell (k = 1; then no cell is odd):  Proposition 4:  1281/524288   (Theorem 2 (C) alone has 257/131072 + 1025/524288)
  k >= 2 cells, case (N):  2^-(k-1) 4^-(q-2) / 2
  k >= 2 cells, case (C):  min(2^-(k-1) 4^-(q-1), 257/131072) + Hhat_5 2^-(k-1)"""
from fractions import Fraction as Fr
M = Fr(1, 256); H5 = Fr(1025, 524288); half = Fr(1, 2)
p4 = Fr(1281, 524288); c1 = Fr(257, 131072) + H5
print("k = 1: Proposition 4:", p4, "=", float(p4), "<= 1/256:", p4 <= M, ";  Theorem 2 (C) alone:", c1, "=", float(c1), "<= 1/256:", c1 <= M, "(so Proposition 4 is needed for one cell)")
assert p4 <= M and not c1 <= M
worstN = worstC = Fr(0)
for k in range(2, 201):
    n = half**(k - 1) * Fr(1, 4**3) / 2; c = min(half**(k - 1) * Fr(1, 4**4), Fr(257, 131072)) + H5 * half**(k - 1)
    assert n <= M and c <= M, k
    worstN = max(worstN, n); worstC = max(worstC, c)
print("k = 2..200: case (N) largest", worstN, "(at k = 2; equal to 1/256:", worstN == M, "); case (C) largest", worstC, "=", float(worstC), "<= 1/256: True")
print("so with Theorem 2 (N), (C) and Proposition 4: P(E) <= 1/256 for every d = 3*5^j, every number k of cells, n_1 and n_2 even; with equality of the BOUND only in case (N) with two cells")
