# Built classes of eighteen with 3-split (6,6,6): the record's 3-tree (three classes of six that part into pairs at
# three different levels, so that |III - F_0| = 1248) with the residues modulo 5 of T18's Remark E666' (every union of
# two classes one full group (4,2,2,2,2)): sizes (6,3,3,3,3), (5,4,3,3,3), (4,4,4,3,3) modulo 5.  |Z(C)| from the definition.
import itertools
import numpy as np
import reflib as L
import refgen as G

REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
B = sorted(REC + REC)
j0, cl = L.split3(B)
recC = sorted(set(B[i] % 243 for i in cl[0]))          # nine residues modulo 243, each twice in the class
assert len(recC) == 9
# the three classes of six of the class of eighteen, each three pairs
C0 = [x for x in recC for _ in range(2)]
j1, cls = L.split3(C0)
assert [len(c) for c in cls] == [6, 6, 6]
classes = [sorted(set(C0[i] for i in c)) for c in cls]   # three lists of three residues modulo 243

def build(vecs, mode):
    """vecs[t] = the residues modulo 5 of the six elements of class t (a list of six), dealt to its three pairs"""
    out = []
    for t in range(3):
        r = list(vecs[t])
        for k, a in enumerate(classes[t]):
            for x in r[2 * k:2 * k + 2]:
                out.append(G.crt(a, 243, x, 5))
    return out

def report(name, C):
    n = 1215
    pc = L.pieces(C, n)
    split = tuple(len(c) for c in pc['cls'])
    s = [L.sigma(18, c) for c in pc['cls']]
    eq = (s[0] == s[1]) & (s[1] == s[2])
    Sp = pc['II'] & ~pc['F0'] & ~eq
    d = {}
    for x in C:
        d[x % 5] = d.get(x % 5, 0) + 1
    nZ = int(pc['Z'].sum())
    print("%s: Z_%d %s: 3-split %s, classes modulo 5 %s, |E| %d, |S'| %d, |S' & Z| %d, |III - F_0| %d, |Z & N'| %d, |Z(C)| = %d" % (
        name, n, sorted(C), split, sorted(d.values(), reverse=True), int((eq & ~pc['F0']).sum()), int(Sp.sum()),
        int((Sp & pc['Z']).sum()), int((pc['III'] & ~pc['F0']).sum()), int((pc['Z'] & pc['N']).sum()), nZ), flush=True)
    assert nZ <= 8528, "LEMMA Z18 FAILS"
    return nZ

best = 0
# (6,3,3,3,3): every class of six has two elements in the class 0 and one in each other class
for name, v in [("(6,3,3,3,3), the two elements of the class 0 one 3-adic pair", [0, 0, 1, 2, 3, 4]),
                ("(6,3,3,3,3), the two elements of the class 0 in two 3-adic pairs", [0, 1, 0, 2, 3, 4])]:
    best = max(best, report(name, build([v, v, v], 0)))
# (5,4,3,3,3): k_1 = (3,0,1,1,1), k_2 = k_3 = (1,2,1,1,1)
best = max(best, report("(5,4,3,3,3)", build([[0, 0, 0, 2, 3, 4], [1, 1, 0, 2, 3, 4], [1, 1, 0, 2, 3, 4]], 0)))
best = max(best, report("(5,4,3,3,3), other pairing", build([[0, 2, 0, 3, 0, 4], [1, 0, 1, 2, 3, 4], [1, 0, 1, 2, 3, 4]], 0)))
# (4,4,4,3,3): k_1 = (2,2,0,1,1), k_2 = (2,0,2,1,1), k_3 = (0,2,2,1,1)
best = max(best, report("(4,4,4,3,3)", build([[0, 0, 1, 1, 3, 4], [0, 0, 2, 2, 3, 4], [1, 1, 2, 2, 3, 4]], 0)))
best = max(best, report("(4,4,4,3,3), other pairing", build([[0, 1, 0, 1, 3, 4], [0, 2, 0, 2, 3, 4], [1, 2, 1, 2, 3, 4]], 0)))
print("largest |Z(C)| among these built classes:", best)
