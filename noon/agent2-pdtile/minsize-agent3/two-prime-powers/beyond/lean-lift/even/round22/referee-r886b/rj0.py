# Referee: the three named multisets moved to split level 2 (b -> 3b + 1 on Z_(3n)); every clause asserted again.
from rrow import analyse
cases = [
    ("the plan's best of the row, Z_8505", 8505, [316, 743, 2889, 3156, 4042, 5385, 5464, 7588, 7655, 7763, 8382]),
    ("the text's, Z_14175", 14175, [3, 1325, 1701, 5645, 6729, 10630, 11502, 12880, 13285, 13375, 14015]),
    ("Remark X, Z_155925", 155925, [13285, 15500, 20904, 54027, 55900, 58401, 99065, 119045, 124030, 127578, 140455]),
]
for name, n, pairs in cases:
    B = [(3 * x + 1) % (3 * n) for x in pairs for _ in range(2)]
    R = analyse(B, 3 * n)
    print(name, "moved to Z_%d:" % (3 * n), "j0", R["j0"], "bad", R["bad"], "outside F_0", R["out0"], "= E", R["E"], "+ S'", R["S"], "+ III", R["III"], "+ N'", R["Np"],
          "| T_X, T_X', T_Y", R["TX"], R["TXp"], R["TY"], "| n_1, n_2, n_3", R["n1"], R["n2"], R["n3"], "| case", R["case"])
