"""Referee r20bb: the pieces of the frame for B = C (20 elements) + P (2) + P' (2) on Z_n, from the definitions, all 2^24 signings,
every divisor of n, with the counter rfcnt (mine).  Bit i of the index: sign +1 on B[i]; C is bits 0..19, P bits 20, 21, P' bits 22, 23."""
import numpy as np, time
from collections import Counter
import rfcnt

def crt(res, mods):
    x = 0; M = 1
    for r, q in zip(res, mods):
        # solve x + M t = r mod q
        t = ((r - x) * pow(M, -1, q)) % q
        x += M * t; M *= q
    return x

def v(p, d):
    k = 0
    while d % p == 0: d //= p; k += 1
    return k

_pc = None
def popc(a):
    global _pc
    if _pc is None: _pc = np.array([bin(i).count('1') for i in range(4096)], dtype=np.int8)
    return _pc[a & 4095] + _pc[(a >> 12) & 4095]

def sizes(B, q):
    return sorted(Counter(b % q for b in B).values(), reverse=True)

def analyse(C, P, Pp, n, verbose=False):
    assert len(C) == 20 and len(P) == 2 and len(Pp) == 2
    B = list(C) + list(P) + list(Pp); N = 1 << 24
    # split level of 3
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1: j0 += 1
    q = 3 ** j0
    assert len(set(c % q for c in C)) == 1 and len(set(p % q for p in P)) == 1 and len(set(p % q for p in Pp)) == 1
    assert len({C[0] % q, P[0] % q, Pp[0] % q}) == 3, 'the 3-split is not (20,2,2)'
    F0 = np.zeros(N, dtype=bool); Np = np.zeros(N, dtype=bool); Ab = np.zeros(N, dtype=bool); LOW = np.zeros(N, dtype=bool)
    II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)
    per = {}
    for d in rfcnt.divisors(n):
        idx = rfcnt.bad_at(B, d); per[d] = len(idx)
        if len(idx) == 0: continue
        k = v(3, d)
        if d == 1: F0[idx] = True
        elif k == 0:
            Np[idx] = True
            if d % 5: Ab[idx] = True
        elif k < j0: LOW[idx] = True
        elif k == j0: II[idx] = True
        else: III[idx] = True
    Np &= ~F0; Ab &= ~F0
    Bad = F0 | Np | LOW | II | III
    s = np.arange(N, dtype=np.int32)
    sC = 2 * popc(s & 0xFFFFF) - 20; sP = 2 * popc((s >> 20) & 3) - 2; sPp = 2 * popc((s >> 22) & 3) - 2
    assert np.all(F0 == (sC + sP + sPp == 0)), 'bad at 1 is sum 0'
    T = II & ~F0 & (sC == sP) & (sP == sPp)
    Sp = II & ~F0 & ~T
    S = Sp & ~Np
    W = III & ~F0 & ~Np
    cover = T | S | W | Np
    out = Bad & ~F0
    r = dict(n=n, j0=j0, total=int(Bad.sum()), F0=int(F0.sum()), out=int(out.sum()), T=int(T.sum()), S=int(S.sum()), W=int(W.sum()),
             Np=int(Np.sum()), AB=int(Ab.sum()), cover_equal=bool(np.array_equal(cover, out)), union=int(cover.sum()),
             low_outside_N=int((LOW & ~F0 & ~Np).sum()))
    r['overlap'] = r['T'] + r['S'] + r['W'] + r['Np'] - r['union']
    wi = np.nonzero(W)[0]
    r['XW'] = int(len(np.unique(wi & 0xFFFFF)))
    # tau on S, and the signs of the pairs on W
    si = np.nonzero(S)[0]
    r['S_tau0'] = int((sP[si] == 0).sum()); r['S_tau_ne'] = int((sP[si] != sPp[si]).sum())
    r['W_pairs_opposite'] = bool(np.all(sP[wi] == 0) and np.all(sPp[wi] == 0))
    # eta one-to-one on S: eta = (eps|C, -eps|P): the index with the P bits flipped, P' dropped
    eta = (si & 0xFFFFF) | ((((si >> 20) & 3) ^ 3) << 20)
    r['eta_values'] = int(len(np.unique(eta)))
    r['eta'] = eta
    r['divS'] = None
    r['per'] = per
    r['B5'] = sizes(B, 5); r['B7'] = sizes(B, 7); r['B49'] = sizes(B, 49) if n % 49 == 0 else None
    r['B11'] = sizes(B, 11) if n % 11 == 0 else None; r['C7'] = sizes(C, 7); r['C49'] = sizes(C, 49) if n % 49 == 0 else None
    r['C3'] = sizes(C, 3 ** (j0 + 1))
    return r

def line(r):
    return ('Z_%d j0 %d | bad %d, outside sum 0: %d = T %d + S %d + W %d + N\' %d - overlap %d | cover equal %s | X_W %d | A(B) %d | S: tau=0 %d, eta values %d | '
            'B5 %s B7 %s B49 %s B11 %s C7 %s C49 %s' % (r['n'], r['j0'], r['total'], r['out'], r['T'], r['S'], r['W'], r['Np'], r['overlap'], r['cover_equal'],
            r['XW'], r['AB'], r['S_tau0'], r['eta_values'], r['B5'], r['B7'], r['B49'], r['B11'], r['C7'], r['C49']))
