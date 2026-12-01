# Second look: the counts of Remark H22' (2), (3) and Remark R22''' (1), (2), (3) of the revised text, from the definition.
import numpy as np
import reflib as L
import refgen as G

M18 = (1 << 18) - 1

def sizes(els, q):
    d = {}
    for x in els:
        d[x % q] = d.get(x % q, 0) + 1
    return sorted(d.values(), reverse=True)

def analyze22(B, n, name):
    m = 22
    j0, cls = L.split3(B)
    assert [len(c) for c in cls] == [18, 2, 2], [len(c) for c in cls]
    B = [B[i] for i in cls[0]] + [B[i] for i in cls[1]] + [B[i] for i in cls[2]]
    C, P, P2 = B[:18], B[18:20], B[20:]
    tab = L.bad_table(B, n)
    F0 = tab[1]
    bad = np.zeros(1 << m, dtype=bool); N = bad.copy(); II = bad.copy(); III = bad.copy()
    for d, a in tab.items():
        bad |= a
        j = L.v3(d)
        if j == 0:
            N |= a
        elif j == j0:
            II |= a
        elif j > j0:
            III |= a
    Np = N & ~F0
    sC = L.sigma(m, range(18)); sP = L.sigma(m, [18, 19]); sQ = L.sigma(m, [20, 21])
    eq = (sC == sP) & (sP == sQ)
    T = II & ~F0 & eq
    Sp = II & ~F0 & ~eq
    S = Sp & ~Np
    W = III & ~F0 & ~Np
    out0 = bad & ~F0
    assert not np.any(out0 & ~(T | S | W | Np))
    cw = np.unique(np.flatnonzero(W) & M18)
    pc = L.pieces(C, n)
    Z = pc['Z']
    assert Z[cw].all()
    r = dict(total=int(bad.sum()), F0=int(F0.sum()), out0=int(out0.sum()), T=int(T.sum()), S=int(S.sum()), W=int(W.sum()),
             Np=int(Np.sum()), XW=len(cw), Z=int(Z.sum()))
    disj = not (np.any(T & S) or np.any(T & W) or np.any(T & Np) or np.any(S & W) or np.any(S & Np) or np.any(W & Np))
    # the class of eighteen
    clsC = pc['cls']
    s = [L.sigma(18, c) for c in clsC]
    eqC = (s[0] == s[1]) & (s[1] == s[2]) if len(clsC) == 3 else np.zeros(1 << 18, dtype=bool)
    E = eqC & ~pc['F0']
    IIIC = pc['III'] & ~pc['F0']
    SpC = pc['II'] & ~pc['F0'] & ~eqC
    r.update(splitC=tuple(len(c) for c in clsC), E=int(E.sum()), IIIC=int(IIIC.sum()), SpC=int(SpC.sum()),
             Z_is_E_plus_III=bool(np.array_equal(Z, E | IIIC) and not np.any(E & IIIC)), disjoint=disj,
             values=len(set(B)), mod5=sizes(B, 5), mod7=sizes(B, 7), mod11=sizes(B, 11),
             C5=sizes(C, 5), P5=sorted(x % 5 for x in P), P25=sorted(x % 5 for x in P2))
    # the classes of six of C: split levels, 3-splits, bad signings outside sum 0
    six = []
    if r['splitC'] == (6, 6, 6):
        for c in clsC:
            K = [C[i] for i in c]
            jk, ck = L.split3(K)
            tk = L.bad_table(K, n)
            b6 = np.zeros(64, dtype=bool)
            for d, a in tk.items():
                b6 |= a
            six.append((jk, tuple(len(x) for x in ck), int((b6 & ~tk[1]).sum())))
        six.sort()
    r['six'] = six
    # the two elements of each pair: congruent modulo which power of 3
    def v3diff(X):
        dlt = (X[0] - X[1]) % n
        if dlt == 0:
            return 'equal'
        k = 0
        while dlt % 3 == 0 and 3 ** k < n:
            dlt //= 3
            k += 1
        return 'congruent modulo 3^%d, not 3^%d' % (k, k + 1)
    r['P'] = v3diff(P); r['P2'] = v3diff(P2)
    print(name, "on Z_%d:" % n, r, flush=True)
    return r

n = 93555
# Remark R22''' (1): the record with twenty different values
V20 = [46170, 6075, 35559, 62289, 1134, 54594, 32322, 59052, 75360, 61995, 36264, 89724, 21147, 47877, 67326, 27231, 28941, 42306, 31348, 31348, 18713, 18713]
r = analyze22(V20, n, "R22''' (1), twenty different values")
assert r['total'] == 836930 and (r['F0'], r['T'], r['S'], r['W'], r['Np']) == (705432, 87516, 2048, 33728, 8206) and r['values'] == 20
assert r['disjoint'] and r['W'] == 4 * r['XW'] and r['Z_is_E_plus_III'] and r['Z'] == 8432
assert [x[2] for x in r['six']] == [2, 2, 2] and r['six'][0][1] == (2, 2, 2) and r['six'][1][1] == (2, 2, 2) and len(set(x[0] for x in r['six'])) == 3
# the record itself, the same clauses
REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
r = analyze22(sorted(REC + REC), n, "the record")
assert r['total'] == 836930 and r['disjoint'] and r['W'] == 4 * r['XW'] and r['Z_is_E_plus_III']
assert [x[2] for x in r['six']] == [2, 2, 2] and r['six'][0][1] == (2, 2, 2) and r['six'][1][1] == (2, 2, 2)
# Remark H22' (3): case (beta), class of eighteen of 3-split (6,6,6): 130636
BETA = [90452, 7118, 22979, 47219, 71702, 70931, 73805, 35846, 18203, 56905, 25965]
r = analyze22(sorted(BETA + BETA), n, "H22' (3), case (beta)")
assert r['out0'] == 130636 and (r['T'], r['S'], r['W'], r['Np']) == (87516, 1154, 33760, 8206) and r['splitC'] == (6, 6, 6)
assert r['mod5'] == [6, 4, 4, 4, 4] and r['C5'] == [4, 4, 4, 4, 2] and r['XW'] == 8440 and r['Z'] == 8440 and r['SpC'] <= 8
# Remark R22''' (3): the record reduced modulo 8505
r = analyze22(sorted([x % 8505 for x in REC + REC]), 8505, "R22''' (3), the record modulo 8505")
assert r['total'] == 836928
# Remark R22''' (2) (iii) from the other side: the record with one element of P moved modulo a power of 3 only
B0 = sorted(REC + REC)
j0, cls = L.split3(B0)
p = B0[cls[1][0]]
for k in (1, 2, 3, 4):
    # same class modulo 3^k, another modulo 3^(k+1); the same modulo 5, 7, 11
    p2 = G.crt((p % 243 + 3 ** k) % 243, 243, p % 385, 385)
    Bv = [B0[i] for i in cls[0]] + [p, p2] + [B0[i] for i in cls[2]]
    r = analyze22(Bv, n, "the record, P congruent modulo 3^%d only" % k)
    assert r['out0'] < 131498
# Remark H22' (2): the class with 8330
C = [5103, 5103, 981, 981, 5364, 5364, 5106, 5106, 5352, 5352, 4618, 4618, 244, 244, 7292, 7292, 8021, 8021]
pc = L.pieces(C, 8505)
cl = pc['cls']
ten = [C[i] for i in cl[0]]
print("H22' (2): Z_8505: 3-split", [len(c) for c in cl], "|Z(C)| =", int(pc['Z'].sum()), "classes modulo 5:", sizes(C, 5),
      "class of ten: 3-split", [len(c) for c in L.split3(ten)[1]],
      "classes of four: values", [sorted(set(C[i] for i in c)) for c in cl[1:]], "modulo 243:", [sorted(set(C[i] % 243 for i in c)) for c in cl[1:]],
      "unions of fourteen modulo 7:", [sizes(ten + [C[i] for i in c], 7) for c in cl[1:]])
assert int(pc['Z'].sum()) == 8330 and sizes(C, 5) == [6, 4, 4, 4]
print("all asserted")
