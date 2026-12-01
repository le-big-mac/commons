# Referee: built multisets of fourteen elements on Z_15 with a class of one element modulo 3 and Z_0 not empty
# (the single element lies in a full group of 5 with one of the two other classes; the text's tests met none).
from zz14lib import *
ex = {
 (12, 1, 1): [0] * 9 + [6, 12, 3] + [4] + [14],
 (10, 3, 1): [0] * 7 + [6, 12, 3] + [4] * 3 + [14],
 (9, 4, 1): [9] * 9 + [10, 1, 7, 13] + [14],
 (8, 5, 1): [0] * 5 + [6, 12, 3] + [4] * 5 + [14],
 (7, 6, 1): [9] * 7 + [10] * 3 + [1, 7, 13] + [14],
}
for s, X in ex.items():
    p = pieces14(X, 15)
    assert p["sizes"] == s, (s, p)
    assert p["Z"] <= zcap(s) and p["II"] <= T14[s][0] and p["III"] <= T14[s][1]
    print(s, "Z_15", X, "| |Z_0| =", p["Z"], "of the cap", zcap(s), "| II \\ F_0 =", p["II"], "| N' =", p["Np"], "| bad =", p["bad"])
