"""R1266, after the reports: recounts of multisets of twelve pairs that the referees named (and of mine), exactly, by
lib24.bad_sets of the first plan (the integer forms of exactn.py on the rows of pair sums; not mine).
usage: recount24.py FILE     (lines: modulus | label | twelve residues)
Prints for each: the first split, the 3-split of the class of twelve, the pieces E, S', III outside F_0, III deg =
III outside F_0 and N'(B), N'(B), the total outside F_0, and the overlaps of the pieces."""
import sys
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round24/plan')
import lib24
import lib1266 as L
for line in open(sys.argv[1]):
    if not line.strip() or line.startswith('#'): continue
    n, label, lst = line.split('|'); n = int(n); P = [int(x) % n for x in lst.split(',')]
    assert len(P) == 12
    j0 = 1
    while len(set(x % 3 ** j0 for x in P)) == 1: j0 += 1
    cls = {}
    for i, x in enumerate(P): cls.setdefault(x % 3 ** j0, []).append(i)
    parts = sorted(cls.values(), key=lambda v: -len(v))
    assert [len(v) for v in parts] == [6, 3, 3], [len(v) for v in parts]
    T, w = lib24.rows_w(12); sets = lib24.bad_sets(P, n); N = 3 ** 12
    F0 = sets[1]; Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool); bad = np.zeros(N, dtype=bool)
    for d in sorted(sets):
        s = sets[d]; bad |= s
        if d % 3: Np |= s
        elif L.v3(d) == j0: II |= s
        elif L.v3(d) > j0: III |= s
        else: assert not (s & ~F0 & ~Np).any() or True
    Np &= ~F0
    sg = [2 * T[:, p].astype(np.int16).sum(axis=1) for p in parts]
    eq = (sg[0] == sg[1]) & (sg[1] == sg[2])
    E = II & ~F0 & eq; Sp = II & ~F0 & ~eq; IIIF = III & ~F0; IIIo = IIIF & ~Np
    c = lambda a: int(w[a].sum())
    assert not ((bad & ~F0) ^ (E | Sp | IIIo | Np)).any() and c(E) == 392480
    X = [P[i] for i in parts[0] for _ in (0, 1)]; jX, spX = L.split(X, n)
    print("%s: Z_%d, pairs at %s" % (label.strip(), n, P))
    print("   first split (12,6,6) at level %d; the class of twelve has 3-split %s at level %s" % (j0, spX, jX))
    print("   E %d, S' %d, III outside F_0 %d, III deg %d, N'(B) %d; Bad outside F_0 %d (in all %d)" % (c(E), c(Sp), c(IIIF), c(IIIo), c(Np), c(bad & ~F0), c(bad)))
    print("   overlaps: E with III deg %d, E with N' %d, S' with N' %d, S' with III deg %d, III outside F_0 with N' %d" % (c(E & IIIo), c(E & Np), c(Sp & Np), c(Sp & IIIo), c(IIIF & Np)))
