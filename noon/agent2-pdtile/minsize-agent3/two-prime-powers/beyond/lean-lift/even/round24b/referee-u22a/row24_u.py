# Referee u22a: Statement 5 (with its hypothesis (H)) on multisets of TWENTY-FOUR elements of the row (20,2,2), by exact count.
# B = C (twenty, congruent 0 modulo 3), P (two, congruent 1), P' (two, congruent 2) on Z_1785 = Z_(3*595); A = C + P is the
# author's named multiset on Z_595 with the list (6,6,4,4,2) and the structures of 17 and 7 (Exc(A) = two signings).
# Words as in R18a's "The row": II(B) = bad at some d with v_3(d) = 1; T = the signings of II \ F_0 with
# sigma(C) = sigma(P) = sigma(P'); S' = the other signings of II \ F_0; S = S' \ N'(B); eta(eps) = (eps|C, -eps|P).
# Checked for every B: (H): eta maps S into N'(A); no eta is taken three times; an eta taken twice lies in Exc(A) and has
# opposite signs on P.  Statement 5: |S| <= |N'(A)| + |Exc^P(A)|; |S| <= p(s) + |A(A)|; eta not one-to-one only if P has
# one element among the six and one among the sixteen.
import sys, random
import numpy as np
import ucount as U, uanal as X

seed, ncases = int(sys.argv[1]), int(sys.argv[2])
R = random.Random(seed)
rng = np.random.default_rng(seed)
A595 = [35, 49, 56, 63, 70, 77, 84, 85, 91, 98, 105, 112, 126, 133, 136, 140, 147, 153, 161, 170, 187, 221]
SIX = [a for a in A595 if a % 17 == 0]
SIXTEEN = [a for a in A595 if a % 7 == 0]
assert len(SIX) == 6 and len(SIXTEEN) == 16


def crt595(r5, r119):
    return (r5 * 119 * pow(119, -1, 5) + r119 * 5 * pow(5, -1, 119)) % 595


def lift3(r, c):
    return (r * 3 * pow(3, -1, 595) + c * 595 * pow(595, -1, 3)) % 1785


def count22(A, n):
    U.NB = 22
    U._PC = None
    divs, mask, sig, rej = U.count_all(A, n, rng)
    nd = len(divs)
    inN = (mask != 0) & (sig != 0)
    idxN = np.nonzero(inN)[0]
    exc = np.zeros(len(mask), dtype=bool)
    a15 = np.zeros(len(mask), dtype=bool)
    cache = {}
    for ix in idxN:
        m = int(mask[ix])
        if m not in cache:
            D = [divs[t] for t in range(nd) if (m >> t) & 1]
            cache[m] = (len(X.minimal(D)) >= 2, any(d % 5 for d in D))
        exc[ix], a15[ix] = cache[m]
    return inN, exc, a15


def case(P, Pp, label):
    C = [a for a in A595 if a not in P]
    assert len(C) == 20
    A = C + P
    inN, exc, a15 = count22(A, 595)
    nA, nExc, nA15 = 2 * int(inN.sum()), 2 * int(exc.sum()), 2 * int(a15.sum())
    B = [lift3(r, 0) for r in C] + [lift3(r, 1) for r in P] + [lift3(r, 2) for r in Pp]
    n = 1785
    U.NB = 24
    U._PC = None
    divs, mask, sig, rej = U.count_all(B, n, rng)
    idx = np.arange(len(mask), dtype=np.int64)
    bit = lambda k: ((idx >> (k - 1)) & 1)
    sP = 2 - 2 * (bit(20) + bit(21))
    sPp = 2 - 2 * (bit(22) + bit(23))
    sC = sig - sP - sPp
    II = np.zeros(len(mask), dtype=bool)
    Np = np.zeros(len(mask), dtype=bool)
    for t, d in enumerate(divs):
        b = ((mask >> np.uint64(t)) & np.uint64(1)).astype(bool)
        if d % 3 == 0 and d % 9 != 0:
            II |= b
        if d % 3 != 0:
            Np |= b
    Np &= (sig != 0)
    T = II & (sig != 0) & (sC == sP) & (sP == sPp)
    Sp = II & (sig != 0) & ~T
    S = Sp & ~Np
    sidx = idx[S]
    eta = (sidx & ((1 << 21) - 1)) ^ (3 << 19)
    ue, cnt = np.unique(eta, return_counts=True)
    ok_map = bool(inN[ue].all()) if len(ue) else True
    mx = int(cnt.max()) if len(cnt) else 0
    dbl = ue[cnt == 2]
    dbl_in_exc = bool(exc[dbl].all()) if len(dbl) else True
    opp = bool((((dbl >> 19) & 1) != ((dbl >> 20) & 1)).all()) if len(dbl) else True
    # Exc^P(A): the signings of Exc(A) with opposite signs on P (elements 20, 21 of A)
    ai = np.arange(len(inN), dtype=np.int64)
    excP = exc & (((ai >> 19) & 1) != ((ai >> 20) & 1))
    nS = 2 * len(sidx)
    nExcP = 2 * int(excP.sum())
    split = (P[0] in SIX) != (P[1] in SIX)
    fails = []
    if not ok_map:
        fails.append('(H): eta not into N\'(A)')
    if mx > 2:
        fails.append('(H): an eta taken more than twice')
    if not dbl_in_exc:
        fails.append('(H): a double outside Exc(A)')
    if not opp:
        fails.append('(H): a double with equal signs on P')
    if nS > nA + nExcP:
        fails.append('S5: |S| > |N\'(A)| + |Exc^P(A)|')
    if nS > 7200 + nA15:
        fails.append('S5: |S| > p(s) + |A(A)|')
    if len(dbl) and not split:
        fails.append('S5: not one-to-one though P is not split between the six and the sixteen')
    print(label, ': P =', P, "P' =", Pp, "; |N'(A)| = %d, |Exc(A)| = %d, |Exc^P(A)| = %d, |A(A)| = %d" % (nA, nExc, nExcP, nA15),
          "; |S'| = %d, |S| = %d, values of eta on S: %d, taken twice: %d" % (2 * int(Sp.sum()), nS, 2 * len(ue), 2 * len(dbl)),
          '; P split between the six and the sixteen:', split, '; rejected candidates', rej, '; fails:', fails, flush=True)
    return fails, len(dbl)


nf = 0
nd = 0
# (i) the planned double: p1 among the six, p2 among the sixteen, in different classes modulo 5;
#     q = p1 modulo 5 and = p2 modulo 119, q' = p2 modulo 5 and = p1 modulo 119
f, d = case([85, 49], [crt595(85 % 5, 49 % 119), crt595(49 % 5, 85 % 119)], 'planned double')
nf += bool(f); nd += d > 0
# (ii) the main row's place: P the class of two of A modulo 5, P' two more elements of that class
f, d = case([49, 84], [crt595(4, R.randrange(119)), crt595(4, R.randrange(119))], "P the class of two, P' in its class modulo 5")
nf += bool(f); nd += d > 0
k = 2
while k < ncases:
    u = R.random()
    if u < 0.5:
        p1 = R.choice(SIX)
        p2 = R.choice([a for a in SIXTEEN if a % 5 != p1 % 5])
        if R.random() < 0.7:
            Pp = [crt595(p1 % 5, p2 % 119), crt595(p2 % 5, p1 % 119)]
            lab = 'planned double, other P'
        else:
            Pp = [crt595(p1 % 5, R.randrange(119)), crt595(p2 % 5, p1 % 119)]
            lab = 'half planned'
    elif u < 0.75:
        p1, p2 = R.sample(SIXTEEN, 2)
        Pp = [crt595(p1 % 5, p2 % 119), crt595(p2 % 5, p1 % 119)]
        lab = 'both of P among the sixteen, P\' as planned'
    else:
        p1, p2 = R.sample(A595, 2)
        Pp = [R.randrange(595), R.randrange(595)]
        lab = 'P and P\' at random'
    f, d = case([p1, p2], Pp, lab)
    nf += bool(f); nd += d > 0
    k += 1
print('row (20,2,2): multisets of twenty-four elements counted:', k, '; with an eta taken twice:', nd, '; with a failed check:', nf)
