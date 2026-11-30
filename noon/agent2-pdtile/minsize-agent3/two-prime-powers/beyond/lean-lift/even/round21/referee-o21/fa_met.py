# Copy A of the referee: three multisets on Z_35 built by hand for the crude numbers of (B7): exact counts.
from fa_lib import Signings, union, full_groups

def crt35(r7, r5):
    for b in range(35):
        if b % 7 == r7 and b % 5 == r5:
            return b

def build(shape7, res5):
    """shape7: sizes of the classes modulo 7 (class t has residue t); res5: for each class the list of residues modulo 5"""
    B = []
    for t, (s, rs) in enumerate(zip(shape7, res5)):
        assert len(rs) == s
        B += [crt35(t, r) for r in rs]
    assert len(B) == 21
    return B

cases = [
    ("((11,5,1^5); 0) at 7; the eleven with a single element: (4,2,2,2,2) modulo 5; the five and the single elements in one class modulo 5",
     (11, 5, 1, 1, 1, 1, 1), [[0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0] * 5] + [[0]] * 5, 9320),
    ("((13,3,1^5); 0) at 7; the thirteen with a single element: (4,4,2,2,2) modulo 5",
     (13, 3, 1, 1, 1, 1, 1), [[0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 3, 4, 4], [0] * 3] + [[0]] * 5, 10398),
    ("((13,3,1^5); 0) at 7; the thirteen with a single element: (6,2,2,2,2) modulo 5",
     (13, 3, 1, 1, 1, 1, 1), [[0, 0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0] * 3] + [[0]] * 5, 10398),
    ("((15,1^6); 0) at 7 (heavy at 7); the fifteen with a single element: (4,4,4,2,2) modulo 5",
     (15, 1, 1, 1, 1, 1, 1), [[0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4]] + [[0]] * 6, 13006),
    ("((15,1^6); 0) at 7 (heavy at 7); the fifteen with a single element: (8,2,2,2,2) modulo 5",
     (15, 1, 1, 1, 1, 1, 1), [[0] * 7 + [1, 1, 2, 2, 3, 3, 4, 4]] + [[0]] * 6, 13006),
]
for name, shape, res5, bound in cases:
    B = build(shape, res5)
    S = Signings(B, 35)
    b5, b7, b35 = S.bad_at(5), S.bad_at(7), S.bad_at(35)
    n7 = 2 * union([b7, b35]).size
    cl5 = sorted([sum(1 for b in B if b % 5 == r) for r in range(5)], reverse=True)
    print(name)
    print("  B =", B, "on Z_35; classes modulo 5:", cl5, "; bad at 5: %d, at 7: %d, at 35: %d; |N_7(B)| = %d (the text's bound %d); |N(B)| = %d"
          % (2 * b5.size, 2 * b7.size, 2 * b35.size, n7, bound, 2 * union([b5, b7, b35]).size))
    assert n7 <= bound
