# Referee: the arithmetic of my E-items (finer forms of Lemma S886 (d), (e) and of Remark V).
BASE = 103616 + 16192 + 8206
ROOM = 131498

def row(s):
    return BASE + s, ROOM - (BASE + s)

def finer(n1_notlarge, n1_nolive, opts, n_empty_cap):
    """opts: the pairs (rho, n) that the proof of U14 allows for a union of fourteen that is not special;
    n_empty_cap: the bound for n_3 in the top vector of (e) when A_2 is not special"""
    none = max((r2 + r3) * n1_notlarge + n2 * n3 // 2 for r2, n2 in opts for r3, n3 in opts)
    one = max(16 * n1_notlarge + r3 * n1_notlarge + n3 for r3, n3 in opts)
    both = 32 * n1_nolive + 34
    e_top = max(2082 + 34, 2082 + 34 * n_empty_cap // 2)
    e_rest = 1480 + 578
    return none, one, both, e_top, e_rest

with_both = [(11, 22), (10, 34), (11, 32)]
without_n14 = [(15, 30), (11, 22), (10, 34), (11, 32)]
for name, n1a, n1b, opts, cap in (
        ("both remarks, U16 (iii) as in the text (80)", 96, 80, with_both, 22),
        ("both remarks, Fact E16 (8)", 96, 8, with_both, 22),
        ("without N16', U16 (iii) as in the text (102)", 118, 102, with_both, 22),
        ("without N16', Fact E16 (8)", 118, 8, with_both, 22),
        ("without N14', U16 (iii) as in the text (80)", 96, 80, without_n14, 30),
        ("without N14', Fact E16 (8)", 96, 8, without_n14, 30),
        ("without both, Fact E16 (8)", 118, 8, without_n14, 30)):
    v = finer(n1a, n1b, opts, cap)
    s = max(v)
    print(name, ": neither, one, both special, (e) top vector, (e) other vectors =", v, "-> |S'| <=", s, "; the row, to spare:", row(s))
print("the text's numbers: 2690 ->", row(2690), "; V1 3298 ->", row(3298), "; V2 3458 ->", row(3458), "; V3 4118 ->", row(4118))
print("the text's V1 with Fact E16 only (no finer count):", max(22 * 118 + 578, 27 * 118 + 34, 32 * 8 + 34, 2660), row(max(22 * 118 + 578, 27 * 118 + 34, 32 * 8 + 34, 2660)))
