# third look: the known multiset reduced modulo 4849845/7, 4849845/5, 4849845/3: exact counts (two methods),
# classes, and the bounds of Remark G (b) recomputed from the clauses of Lemmas B21, D21, the rows of S21, N20, C20.
import rb_cnt as C
N = 4849845
B = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725,
     3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
for p, want, bound in ((7, 234668, 234708), (5, 198828, 201152), (3, 62692, 62838)):
    n = N // p
    Br = [b % n for b in B]
    c, least, _ = C.count(Br, n, check_float=True)
    cls = {q: sorted((len(v) for sub in C.level(Br, q, 1).values() for v in sub.values()), reverse=True)[:3] for q in (3, 5, 7) if q != p}
    print("modulus 4849845/%d = %d: %d bad signings (exact rows and floating point agree at every divisor); the text: %d; the bound of Remark G (b): %d (%d to spare); largest classes at the small primes left: %s; by the least divisor %s"
          % (p, n, c, want, bound, bound - c, cls, least))
    assert c == want and c <= bound
# the sums, from the clauses
B5, B5not, B7, B7not, rest = 48620, 38610, 13006, 10398, 932 + 254 + 20 + 6
assert rest == 1212 and B5 + B7 + rest == 62838
row = 164432 + 18616 + 62838
assert row == 245886
print("prime to 7: first case %d = 245886 - 13006: %s; second case 184756 + (38610 + 1212) + 2178 = %d; third case 184756 + 48620 + 1212 + (92 + 26 + 2) = %d; the largest %d"
      % (row - B7, row - B7 == 232880, 184756 + B5not + rest + 2178, 184756 + B5 + rest + 92 + 26 + 2, max(row - B7, 184756 + B5not + rest + 2178, 184756 + B5 + rest + 120)))
print("prime to 5: first case %d = 245886 - 48620: %s; second case 184756 + (13006 + 1212) + 2178 = %d; the largest %d"
      % (row - B5, row - B5 == 197266, 184756 + B7 + rest + 2178, max(row - B5, 184756 + B7 + rest + 2178)))
print("to spare: %d %d %d %d %d %d; and 246246 - 246038 = %d" % (248462 - 246038, 248462 - 245886, 248458 - 246038, 248458 - 247164, 247170 - 246038, 247170 - 247164, 246246 - 246038))
print("third case as in Theorem 1: 184756 + (48620 + 10398 + 1212) + 1052 = %d; with 2178 for 1052: %d" % (184756 + 48620 + 10398 + 1212 + 1052, 184756 + 48620 + 10398 + 1212 + 2178))
