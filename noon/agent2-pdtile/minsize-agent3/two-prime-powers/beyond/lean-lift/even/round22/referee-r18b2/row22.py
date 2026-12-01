# row22.py -- the pieces T, S', S, W, X_W, N'(B), E(B) of a multiset of twenty-two elements with 3-split (18,2,2),
# from the definitions of the text (part 1, "The row"), by rlib.Count.
import sys
import numpy as np
from rlib import Count, split3, v3


def order_row(B, n):
    j0, cl = split3(B, n)
    assert j0 is not None and sorted(len(c) for c in cl) == [2, 2, 18], (j0, [len(c) for c in cl])
    C = [B[i] for i in cl[0]]
    P = [B[i] for i in cl[1]]
    Pp = [B[i] for i in cl[2]]
    return C, P, Pp


def pieces(B, n, want_sets=False):
    C, P, Pp = order_row(B, n)
    BB = C + P + Pp                     # positions 0..17 C, 18,19 P, 20,21 P'
    ct = Count(BB, n, a=11)             # second half: C[11:18] bits 0..6, P bits 7,8, P' bits 9,10
    F0 = ct.F0
    Np = ct.Nprime()
    II = ct.II() & ~F0
    III = ct.III() & ~F0
    sC = ct.sum_on(range(18))
    sP = ct.sum_on([18, 19])
    sPp = ct.sum_on([20, 21])
    eq = (sC == sP) & (sP == sPp)
    T = II & eq
    Sp = II & ~eq
    S = Sp & ~Np
    W = III & ~Np
    bad = ct.badall() & ~F0
    cover = T | S | W | Np
    assert not (bad & ~cover).any()
    XW = int(W.reshape(1 << 11, 16, 128).any(axis=1).sum())
    Eb = ct.E()
    res = dict(n=n, j0=ct.j0, F0=int(F0.sum()), BAD=int(bad.sum()), T=int(T.sum()), Sp=int(Sp.sum()), S=int(S.sum()),
               W=int(W.sum()), XW=XW, NP=int(Np.sum()), E=int(Eb.sum()), total=int(ct.badall().sum()),
               allT=int((eq & ~F0).sum()),
               union_check=int((T | S | W | Np).sum()))
    # tau on S' : sigma(P) = sigma(P')
    res['tau_ok'] = bool((sP[Sp] == sPp[Sp]).all())
    if want_sets:
        res['sets'] = dict(ct=ct, T=T, S=S, W=W, Np=Np, Sp=Sp, sC=sC, sP=sP, sPp=sPp)
    res['C'] = C
    res['P'] = P
    res['Pp'] = Pp
    return res


def list5(B, n):
    """(level i, sorted sizes) if B is one full group at a level of 5 (one class mod 5^(i-1), five classes mod 5^i)."""
    k = 0
    nn = n
    while nn % 5 == 0:
        nn //= 5
        k += 1
    for i in range(1, k + 1):
        cl = {}
        for b in B:
            cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
        if len(cl) > 1:
            if len(cl) == 5:
                return i, tuple(sorted(cl.values(), reverse=True))
            return i, None
    return None, None


if __name__ == '__main__':
    n = 93555
    pairs = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
    if len(sys.argv) > 1 and sys.argv[1] == 'variant8':
        pairs = [19483, 785, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
    if len(sys.argv) > 1 and sys.argv[1] == 'variant664':
        pairs = [19483, 19496, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
    if len(sys.argv) > 1 and sys.argv[1] == 'z8505':
        n = 8505
        pairs = [p % 8505 for p in pairs]
    B = [p for p in pairs for _ in range(2)]
    r = pieces(B, n)
    print({k: v for k, v in r.items() if k not in ('sets',)})
    print('list of 5:', list5(B, n), 'mod 7:', sorted([sum(1 for b in B if b % 7 == t) for t in range(7)], reverse=True),
          'mod 11:', sorted([sum(1 for b in B if b % 11 == t) for t in range(11)], reverse=True))
    print('T+S+W+NP =', r['T'] + r['S'] + r['W'] + r['NP'], 'BAD outside F0 =', r['BAD'], 'total bad =', r['total'])
