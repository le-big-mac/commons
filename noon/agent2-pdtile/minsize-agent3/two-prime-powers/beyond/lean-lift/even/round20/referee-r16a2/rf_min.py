# Is |S| <= min(|N'(A)|, |N'(A')|) true for every multiset of the row?  A built family on Z_15015 (the referee's):
# R16a's A_X with the residues modulo 5 changed, so that T u {b_0} is (3,3,1,1,1) and not (5,1,1,1,1) modulo 5.
import sys, time, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

rng = np.random.default_rng(11)

def crt(res):
    # res: dict modulus -> residue ; pairwise coprime
    n = 1
    for m in res: n *= m
    x = 0
    for m, r in res.items():
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n

# V_1..V_12 (sign + under eta_X), M_1..M_6 (sign -)
def build(mod5):
    A = []
    for s in range(12):   # V_(s+1)
        r13 = s + 1; r7 = 0
        r11 = 0 if s < 2 else s - 1          # V_1, V_2 in T (class 0); V_3..V_12 in classes 1..10
        A.append({13: r13, 7: r7, 11: r11, 5: mod5['V'][s]})
    for t in range(6):    # M_(t+1)
        A.append({13: 0, 7: t + 1, 11: 0, 5: mod5['M'][t]})
    return A

def make(A, ip1, ip2, R1=(5, 11), R2=(7, 13)):
    # P = {A[ip1], A[ip2]}; q = p1 modulo the primes of R1 and p2 modulo those of R2; q' the other way
    p1, p2 = A[ip1], A[ip2]
    q = {r: (p1[r] if r in R1 else p2[r]) for r in (5, 7, 11, 13)}
    q2 = {r: (p2[r] if r in R1 else p1[r]) for r in (5, 7, 11, 13)}
    C = [a for i, a in enumerate(A) if i not in (ip1, ip2)]
    B = [crt({**a, 3: 0}) for a in C] + [crt({**p1, 3: 1}), crt({**p2, 3: 1})] + [crt({**q, 3: 2}), crt({**q2, 3: 2})]
    return B

variants = {
    'A_X as in R16a ((14,1,1,1,1) modulo 5)': {'V': [0] * 12, 'M': [0, 0, 1, 2, 3, 4]},
    'mine: (10,3,3,1,1) modulo 5': {'V': [1, 2] + [0] * 10, 'M': [1, 1, 2, 2, 3, 4]},
}
t0 = time.time()
for name, m5 in variants.items():
    A = build(m5)
    Ax = [crt(a) for a in A]
    rA = rf.analyseA(Ax, 5005, rng)
    from collections import Counter
    print(name, ': A =', Ax, "|N'(A)| =", rA['n'], '|Exc| =', len(rA['exc']), 'D:', dict(Counter(tuple(v) for v in rA['D'].values())))
    pairs = [(0, 12), (0, 14), (0, 16), (0, 17), (1, 12), (1, 14), (1, 16), (2, 12), (2, 14), (2, 16), (0, 1), (0, 2), (12, 14), (14, 16)]
    for (i1, i2) in pairs:
        for (R1, R2) in (((5, 11), (7, 13)), ((5, 13), (7, 11)), ((5, 7), (11, 13)), ((5,), (7, 11, 13)), ((5, 7, 11, 13), ())):
            B = make(A, i1, i2, R1, R2)
            j0, cl = rf.split3(B, 15015)
            if [len(c) for c in cl] != [16, 2, 2]: continue
            try:
                r = rf.analyse20(B, 15015, rng)
            except AssertionError as ex:
                print('   ASSERTION FAILED', ex, B); continue
            flag = 'S ABOVE THE MINIMUM' if r['minfail'] else ''
            print('   P = (%d,%d) R1 = %s: S %d, N\'(A) %d, N\'(A\') %d, images %d / %d, Exc %d / %d, N\'(B) %d %s' % (
                i1, i2, R1, r['S'], r['nA'], r['nA2'], r['imgA'], r['imgA2'], r['excA'], r['excA2'], r['NP'], flag))
            if r['minfail']: print('      B =', B)
            if time.time() - t0 > 560: break
        if time.time() - t0 > 560: break
print('seconds', round(time.time() - t0))
