s = open('result.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
rep("(the part that contains every record decoration; the first text's", "(the part that contains the record decorations of the third text's table; the first text's")
rep("and if ‖a‖ ≤ 9 only one slice is nonzero and it is ± a coset in Z_(g′) by induction, which is a coset in Z_g.",
    "and if ‖a‖ ≤ 9 only one slice is nonzero (two would give ‖a‖ ≥ 10) and it is ± a coset in Z_(g′) by induction, which is a coset in Z_g.")
rep("ξ has order 3, η order m, ζ^b = ξ^b η^b.", "ξ has order 3, η order m, and ζ^b = ξ^b η^b because u + w ≡ 1 (mod d).")
rep("its factor is at most 1/2, and if y** is one of the y_c it is P_n(0) = 0 for odd n. In every case the product is at most (1/4)·2^(−e).",
    "if y** lies in one of the e cells of (1), s̄ is 0 there and its factor is P_n(0) = 0 for odd n; otherwise it is a class other than y* and the y_c, with a factor at most 1/2. In every case the product is at most (1/4)·2^(−e).")
rep("if all the inner decorations down the chain are of this kind, K_same(D) < 1 + (4/3)(1/8 + U_1*) < 1.191097.",
    "if D′, the inner decoration of the divided D′, and so on are all of shape (1b) with at most four elements in each class, until one of shape (0) is reached, then K_same(D) < 1 + (4/3)(1/8 + U_1*) < 1.191097.")
rep("The fixed point: x ≤ 1/8 + U_1* + x/4 for pairs, and the lines with a four are smaller for x ≥ 0.1. ∎",
    "The last line: x* = (4/3)(1/8 + U_1*) = 0.19109… satisfies t_1 + U_1* + c_(n_1)c_(n_2)·x* ≤ x* in the three cases (equality for pairs; 17/128 + U_1* + (9/64)x* < 0.178), a decoration of shape (0) has K_same − 1 < 0.014671 < x*, and the bound x* goes up the chain by Theorem A. ∎")
rep("The largest K_same met among decorations with small layers is 75/64 = 1.171875 (`test_strip-12.out`); no search was made.",
    "The largest K_same met among the generated decorations with small layers is 75/64 = 1.171875 (`test_strip-12.out`; the third text's 38529/32768 on Z_405 in `demo.py` is larger); no search was made.")
rep("Tested directly ((i) as an inequality: 3,000 random and the planted run 51; e > 0 with a positive share only in the planted run)",
    "Tested directly ((i) as an inequality at 8,682 pairs of a decoration and a divisor; e ≥ 1 with a positive share only in the planted run 51)")
open('result.md', 'w').write(s)
