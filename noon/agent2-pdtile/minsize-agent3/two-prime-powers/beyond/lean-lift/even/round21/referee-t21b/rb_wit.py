# The witnesses of the referee's offers, recounted by both methods (exact rows; floating point), each divisor compared.
import time
import rb_cnt as C
import rb_build as Bd

W = [
    ("fourth case (S_5 and S_7 with one common element; pairs (3,5), (3,7) at 11, (3,5) at 13)", 247556,
     [536792, 2773817, 1598657, 4162745, 4541072, 4612766, 1753637, 2081402, 4255772, 2018762, 1115272, 3609764, 2759717, 4260197, 2543567, 4488642, 2850572, 1686752, 1129832, 1126283, 3328472], 4849845),
    ("fourth case (S_5 inside S_7; pairs (3,5), (3,7) at 11 and at 13)", 247554,
     [4608442, 1035487, 1218727, 165892, 2623522, 1100497, 513394, 367963, 3192202, 665377, 2862502, 1591757, 2138875, 4753447, 4659157, 3663337, 3951562, 1791957, 2123431, 3649582, 2080102], 4849845),
    ("248460 with the level of 17 of structure ((3,3,1^15); 0)", 248460,
     [3612071, 1174636, 3448908, 3731190, 4235694, 4283742, 3864081, 2039676, 1886886, 2859396, 2628396, 1837506, 2977941, 3625686, 1508256, 1057701, 4530081, 2092566, 1716786, 2278071, 3001776], 4849845),
    ("248460 with the level of 19 of structure ((1^19); 2)", 248460,
     [3661957, 38897157, 37489751, 47417669, 48444695, 21856133, 78556997, 16587452, 23835572, 22321367, 51975332, 40306292, 66874862, 31031537, 26839472, 62548547, 64907492, 27909362, 62191442, 51360587, 47832572], 92147055),
    ("the author's multiset for (j, h) = (0, 0) of kind21.out", 248462,
     [1385686, 91591, 1899466, 1086256, 4086646, 2146567, 4837486, 3207151, 2755696, 4101520, 421876, 3008428, 2299876, 2793031, 1243126, 2480446, 1882996, 3151571, 1952401, 4260679, 1625046], 4849845),
    ("the author's multiset for (j, h) = (0, 1) of kind21.out", 248460,
     [2993492, 1883438, 2781335, 3583037, 2081636, 1944317, 2692712, 3509062, 2083022, 3197597, 2670224, 1795262, 1266822, 3031802, 2750927, 1607267, 4026677, 1444727, 2291057, 2049077, 3466292], 4849845),
]
for what, want, B, n in W:
    t0 = time.time()
    cnt, least, _ = C.count(B, n, check_float=True)
    a = Bd.analyse(B, n)
    S = a['S']
    print("%s: %d bad signings on Z_%d (exact rows and floating point agree at every divisor); by the least divisor %s" % (what, cnt, n, least))
    print("   setting M: %s; S_3, S_5, S_7 pairwise disjoint: %s; |W| = %d; |Z_q| = %s; structures (level, single elements, T-pieces, U-pieces) %s; common elements |S_3nS_5|, |S_3nS_7|, |S_5nS_7| = %d, %d, %d; seconds %.1f"
          % (a['setting'], a['disjoint'], a['W'], a['Z'], a['struct'], len(S[3] & S[5]), len(S[3] & S[7]), len(S[5] & S[7]), time.time() - t0))
    if a['setting'] and a['disjoint']:
        print("   Theorem 2's (j, h) read from the multiset (None: some condition of (v) to (viii) fails): %s" % (Bd.theorem2_data(B, n, S),))
    assert cnt == want
