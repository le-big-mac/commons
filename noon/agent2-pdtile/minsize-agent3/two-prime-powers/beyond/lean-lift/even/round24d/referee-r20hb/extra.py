"""Referee's two further counts.
(1) The multiset that the text names against the map's 2.4 (iii) (the list (12,4,4,2,2), both pairs inside the class of
    twelve, on Z_525): |S|, |S_5| (the signings of S bad at some 3^(j_0) e with 3 not dividing e and 5^i | e),
    |S_1| (the signings of S whose eta is bad at 5^i), with my counter, and Q(s, a) by my formula.
(2) Theorem 2 where N'(B) is large: B not heavy with H24's structure ((6,4,4,4,4); 2) at 5 (twenty-two elements one
    full group (6,4,4,4,4) modulo 25 inside one class modulo 5, two more elements in another class modulo 5), on
    Z_467775 with the record's residues modulo 243, 7 and 11.
usage: extra.py"""
import numpy as np
from math import comb, prod
import cntref
from cntref import badset, divisors, v3, split

def C(r, w):
    if r < 0 or (r + w) % 2 or abs(w) > r: return 0
    return comb(r, (r + w) // 2)
def Q(s, a): return sum(prod(C(s[t], w) for t in range(5) if t != a) * C(s[a] - 4, w + tau) for w in range(-24, 25) if w != 0 for tau in (2, -2))

def s5parts(n, Cl, P, P2, i=1):
    B = Cl + P + P2; j0, cl = split(B, n); k = 12
    assert [len(c) for c in cl] == [20, 2, 2] and cl[0] == list(range(20)) and sorted(cl[1:]) == [[20, 21], [22, 23]]
    F0 = badset(B, 1, k); Nall = np.zeros_like(F0); II = np.zeros_like(F0); II5 = np.zeros_like(F0)
    for d in divisors(n):
        if d == 1: continue
        j, e = v3(d)
        if j == 0: Nall |= badset(B, d, k)
        elif j == j0:
            bd = badset(B, d, k); II |= bd
            if e % 5 ** i == 0: II5 |= bd
    idx = np.arange(1 << 12)
    def part(bits):
        s = np.zeros(1 << 12, dtype=np.int16)
        for j in bits: s += 1 - 2 * ((idx >> j) & 1).astype(np.int16)
        return s
    sC = part(range(12))[:, None] + part(range(8))[None, :]; sP = part([8, 9])[None, :]; sP2 = part([10, 11])[None, :]
    eq = (sC == sP) & (sP == sP2)
    S = II & ~F0 & ~eq & ~(Nall & ~F0)
    S5 = S & II5
    A = Cl + P; PA = badset(A, 5 ** i, 12)            # [4096, 1024]: right bits 0..7 = C[12..19], bits 8, 9 = P
    ja = (idx & 1023) ^ 0x300                          # eta: the signs on P turned
    S1 = S & PA[:, ja]
    return int(S.sum()), int(S5.sum()), int(S1.sum()), int((S5 & ~S1).sum()), int((S1 & ~S5).sum())

print('== (1) the text\'s multiset against the map\'s 2.4 (iii)')
Cl = [453, 228, 183, 183, 138, 138, 18, 168, 474, 174, 504, 354, 426, 501, 231, 381, 57, 57, 465, 315]; P = [373, 373]; P2 = [23, 23]
i5, l5 = cntref.classes5(Cl + P + P2, 525)
s = (12, 4, 4, 2, 2); q = Q(s, 0)
r = s5parts(525, Cl, P, P2)
print('Z_525: list of B %s at level %s; residues of P, P2 modulo 5: %s %s; the class of them has %d elements; |S| = %d, |S_5| = %d, |S_1| = %d, in S_5 not in S_1: %d, in S_1 not in S_5: %d; Q(s, a) = %d; text: 3776, 3264, 3136, 128, 0, 3136' % (
    l5, i5, [x % 5 for x in P], [x % 5 for x in P2], sum(1 for x in Cl + P + P2 if x % 5 == P[0] % 5), r[0], r[1], r[2], r[3], r[4], q))
print('   |S_5| > Q(s, a): %s' % (r[1] > q))
res, fails = cntref.count('the same multiset, the row\'s pieces', 525, Cl, P, P2, {'list': list(s), 'S<=': q + 802, 'N<=': 28552, 'out<=': 498122})

print('== (2) Theorem 2 with a large N\'(B): the structure ((6,4,4,4,4); 2) at 5, not heavy')
CP = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]; PP, PP2 = 45826, 65846; n = 467775
def crt(res, mods):
    x, m = 0, 1
    for rr, qq in zip(res, mods):
        t = ((rr - x) * pow(m, -1, qq)) % qq; x += m * t; m *= qq
    return x % m
def mk(r25):
    """r25: twenty-four residues modulo 25, for the ten pairs of C (two each), P, P2"""
    base = [CP[k // 2] for k in range(20)] + [PP, PP] + [PP2, PP2]
    B = [crt([b % 243, x, b % 7, b % 11], [243, 25, 7, 11]) for b, x in zip(base, r25)]
    return B[:20], B[20:22], B[22:]
def lifts(counts): return [5 * t for t in range(5) for _ in range(counts[t])]      # residues 0 modulo 5, the lifts by counts
OUT = 1
cases = [
 ('the two others are P; P2 inside the six', lifts([4, 4, 4, 4, 4]), [OUT, OUT], [0, 0]),
 ('the two others are P; P2 inside a four', lifts([6, 2, 4, 4, 4]), [OUT, OUT], [5, 5]),
 ('the two others a pair of C; P u P2 a four of the group', lifts([6, 0, 4, 4, 4]) + [OUT, OUT], [5, 5], [5, 5]),
 ('the two others a pair of C; P, P2 inside the six', lifts([2, 4, 4, 4, 4]) + [OUT, OUT], [0, 0], [0, 0]),
 ('the two others a pair of C; P in the six, P2 in a four', lifts([4, 2, 4, 4, 4]) + [OUT, OUT], [0, 0], [5, 5]),
 ('the two others a pair of C; P, P2 split over the six and a four', lifts([4, 2, 4, 4, 4]) + [OUT, OUT], [0, 5], [0, 5]),
]
nf = 0
for name, cres, pres, p2res in cases:
    assert len(cres) == 20
    Cl, P, P2 = mk(cres + pres + p2res)
    res, fails = cntref.count('not heavy ((6,4,4,4,4); 2): ' + name, n, Cl, P, P2, {'S<=': 8206, 'N<=': 17440, 'out<=': 493054}); nf += len(fails) > 0
print('(2): %d multisets, with a failed clause: %d' % (len(cases), nf))
