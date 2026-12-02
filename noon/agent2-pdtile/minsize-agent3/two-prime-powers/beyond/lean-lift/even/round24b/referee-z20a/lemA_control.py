# Referee z20a: controls for lemA.py's assertion: (H) broken (four classes of five; a class of ten), and a built case of (ii).
import numpy as np
import zdef
rng = np.random.default_rng(5)
cases = [("four classes of five modulo 5, each (1,1,1,1,1) modulo 25 (H broken: four classes of more than four)", [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 7, 12, 17, 22, 3, 8, 13, 18, 23], 25),
         ("five classes of two modulo 5 (H broken: U meets five classes)", [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], 25),
         ("one class of ten modulo 5, (2,2,2,2,2) modulo 25 (H broken)", [0, 0, 5, 5, 10, 10, 15, 15, 20, 20], 25),
         ("five and five in five classes modulo 25, a pair and a pair (H holds)", [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3], 25),
         ("five and five at different levels (25 and 125), H holds: expect N' empty", [0, 5, 10, 15, 20, 1, 26, 51, 76, 101, 2, 2, 3, 3], 125)]
for name, U, n in cases:
    m = len(U)
    bs = zdef.bad_sets(U, n, rng)
    F0 = set(bs[1].tolist()); Np = set()
    for d in bs:
        if d > 1:
            Np |= set(bs[d].tolist())
    Np -= F0
    lab = [u % 5 for u in U]
    kinds = {'E': 0, 'ii': 0, 'neither': 0}
    for c in Np:
        sg = zdef.signs_of([c], m)[0]
        kE = any(c in set(bs[d].tolist()) for d in bs if d > 1 and d % 5)
        D = [t for t in range(m) if lab[t] == 0]; D2 = [t for t in range(m) if lab[t] == 1]
        ok = False
        if len(D) == 5 and len(D2) == 5 and len(set(int(sg[t]) for t in D + D2)) == 1 and int(sg.sum()) == 10 * int(sg[D[0]]):
            for k in (2, 3):
                if n % 5 ** k == 0 and all(len(set(U[t] % 5 ** (k - 1) for t in X)) == 1 and len(set(U[t] % 5 ** k for t in X)) == 5 for X in (D, D2)):
                    Vs = {}
                    for t in range(m):
                        if lab[t] >= 2:
                            Vs.setdefault(U[t] % 5 ** k, []).append(t)
                    if all(len(V) in (2, 4) and sum(int(sg[t]) for t in V) == 0 for V in Vs.values()):
                        ok = True
        kinds['E' if kE else 'ii' if ok else 'neither'] += 1
    print("%s: %s on Z_%d: |N'(U)| = %d; %s" % (name, U, n, len(Np), kinds))
