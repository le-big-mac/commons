# Referee u22a: Statement 5, second bullet ((6,4,4,4,4)), with its hypothesis (H), on multisets of twenty-four elements of the
# row (20,2,2) on Z_23205 = Z_(3*7735).  A = C + P is the author's named multiset on Z_7735 with the list (6,4,4,4,4) and
# |Exc(A)| = 10 (eight signings with one unlike sign, minimal divisors 5 and 91; two of kind 17, minimal divisors 5 and 119).
# Words and checks as in row24_u.py; also |Exc^P(A)| <= 6 and |S| <= 8206.
import sys, random
import numpy as np
import ucount as U, uanal as X
seed, ncases = int(sys.argv[1]), int(sys.argv[2])
R = random.Random(seed)
rng = np.random.default_rng(seed)
A0 = [651, 658, 663, 1316, 1326, 1820, 2422, 2429, 3087, 3640, 4193, 4199, 4851, 4858, 4862, 5460, 5525, 5964, 6622, 6629, 6630, 7280]
N0 = 7735


def crt(pairs):
    n = 1
    for q, _ in pairs:
        n *= q
    x = 0
    for q, r in pairs:
        m = n // q
        x += (r % q) * m * pow(m, -1, q)
    return x % n


def count22(A, n):
    U.NB = 22
    U._PC = None
    divs, mask, sig, rej = U.count_all(A, n, rng)
    nd = len(divs)
    inN = (mask != 0) & (sig != 0)
    exc = np.zeros(len(mask), dtype=bool)
    a15 = np.zeros(len(mask), dtype=bool)
    cache = {}
    for ix in np.nonzero(inN)[0]:
        m = int(mask[ix])
        if m not in cache:
            D = [divs[t] for t in range(nd) if (m >> t) & 1]
            cache[m] = (len(X.minimal(D)) >= 2, any(d % 5 for d in D))
        exc[ix], a15[ix] = cache[m]
    return inN, exc, a15, sig


# the places z of the unlike sign and the six of 17, from a count of A0 itself
inN, exc, a15, sig = count22(A0, N0)
Z = set()
for ix in np.nonzero(exc)[0]:
    e = U.signs_of(ix)
    if abs(sum(e)) == 20:
        Z.add([i for i in range(22) if e[i] * sum(e) < 0][0])
Zel = sorted(A0[i] for i in Z)
SIX = [a for a in A0 if sum(1 for b in A0 if b % 17 == a % 17) == 6]
print('A0: |N\'| = %d, |Exc| = %d; the places of the unlike sign:' % (2 * int(inN.sum()), 2 * int(exc.sum())), Zel, '; the six of 17:', SIX, flush=True)


def case(P, Pp, label):
    C = [a for a in A0 if a not in P]
    assert len(C) == 20
    A = C + P
    inN, exc, a15, _ = count22(A, N0)
    nA, nExc, nA15 = 2 * int(inN.sum()), 2 * int(exc.sum()), 2 * int(a15.sum())
    n = 3 * N0
    lift3 = lambda r, c: crt([(N0, r), (3, c)])
    B = [lift3(r, 0) for r in C] + [lift3(r, 1) for r in P] + [lift3(r, 2) for r in Pp]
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
        if d % 3 == 0:
            II |= b
        else:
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
    ai = np.arange(len(inN), dtype=np.int64)
    excP = exc & (((ai >> 19) & 1) != ((ai >> 20) & 1))
    nS, nExcP = 2 * len(sidx), 2 * int(excP.sum())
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
    if nExcP > 6:
        fails.append('|Exc^P(A)| > 6')
    if nS > 8206 or nS > 7692 + nA15:
        fails.append('S5: |S| > 8206 or > p(s) + |A(A)|')
    print(label, ': P =', P, "P' =", Pp, "; |N'(A)| = %d, |Exc(A)| = %d, |Exc^P(A)| = %d, |A(A)| = %d" % (nA, nExc, nExcP, nA15),
          "; |S'| = %d, |S| = %d, values of eta on S: %d, taken twice: %d" % (2 * int(Sp.sum()), nS, 2 * len(ue), 2 * len(dbl)),
          '; rejected candidates', rej, '; fails:', fails, flush=True)
    return fails, len(dbl)


nf = nd = k = 0
while k < ncases:
    u = k % 4
    if u == 0:
        # z in P, the other element of P in another class modulo 5; P' planned for the divisors 5 and 91
        p1 = R.choice(Zel)
        p2 = R.choice([a for a in A0 if a % 5 != p1 % 5 and a not in Zel])
        Pp = [crt([(5, p1), (91, p2), (17, p1)]), crt([(5, p2), (91, p1), (17, p2)])]
        lab = 'z in P, P\' planned for 5 and 91'
    elif u == 1:
        # one of the six of 17 and one of the sixteen, in different classes modulo 5; P' planned for 5 and 119
        p1 = R.choice(SIX)
        p2 = R.choice([a for a in A0 if a % 5 != p1 % 5 and a not in SIX])
        Pp = [crt([(5, p1), (119, p2), (13, p1)]), crt([(5, p2), (119, p1), (13, p2)])]
        lab = 'P split for 17, P\' planned for 5 and 119'
    elif u == 2:
        # P' planned for 5 and 1547 = 7*13*17 at once
        p1 = R.choice(Zel + SIX)
        p2 = R.choice([a for a in A0 if a % 5 != p1 % 5])
        Pp = [crt([(5, p1), (1547, p2)]), crt([(5, p2), (1547, p1)])]
        lab = 'P\' planned for 5 and 1547'
    else:
        p1, p2 = R.sample(A0, 2)
        Pp = [crt([(5, p1), (1547, R.randrange(1547))]), crt([(5, p2), (1547, R.randrange(1547))])]
        lab = 'P at random, P\' = P modulo 5 only'
    f, d = case([p1, p2], Pp, lab)
    nf += bool(f)
    nd += d > 0
    k += 1
print('row (20,2,2), A of list (6,4,4,4,4): multisets of twenty-four elements counted:', k, '; with an eta taken twice:', nd, '; with a failed check:', nf)
