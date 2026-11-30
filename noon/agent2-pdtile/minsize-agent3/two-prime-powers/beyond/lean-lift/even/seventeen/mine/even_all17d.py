"""agent3, 29 November 2026.  Seventeen elements on moduli divisible by 4, a first look (not a proof of anything).
On Z_(4L), L odd, with chi the pattern of the last binary digit of the elements and tau that of the digit before it,
a signing is bad iff (a) it is bad modulo L, or (b) its twist by chi is, or (c) twisted by tau it vanishes at one
divisor e of L on the even elements and on the odd elements separately.  With the eight sets E_e of T17's Theorem 2
(each bad at its own divisor e; I take it that a signing of E_e is bad at no other divisor) the signings of (c),
twisted by tau, are W(chi) = the union over e of (E_e meet chi.E_e), the overlaps "on the diagonal".  So the number of
bad signings on Z_(4L) is |Bad u chi.Bad u tau.W(chi)| = 2*17394 - (overlap off the diagonal) - |tau.W(chi) meet (Bad u chi.Bad)|.
For the kinds given: over the patterns chi with the least off-diagonal overlap (at most CAP of them), the least of the
last term over all tau, by a Walsh transform.  usage: even_all17d.py FIRSTKIND LASTKIND CAP"""
import sys, time
import numpy as np
from even_all17 import M, wht, kinds
from even_all17c import sets_of
N = 1 << M; full = N - 1
k0, k1, CAP = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
ks = [k for k in kinds() if k[2][3] != 2][k0:k1]
t0 = time.time()
for z, T13, comp in ks:
    E = sets_of(z, T13); ind = {}; Fs = {}
    for d, S in E.items():
        f = np.zeros(N); f[np.array(sorted(S), dtype=np.int64)] = 1; ind[d] = f.astype(bool); Fs[d] = wht(f)
    bad = np.zeros(N, dtype=bool)
    for d in ind: bad |= ind[d]
    Fall = sum(Fs.values()); total = np.rint(wht(Fall * Fall) / N).astype(np.int64)
    diag = np.rint(wht(sum(F * F for F in Fs.values())) / N).astype(np.int64); off = total - diag
    off[0] = off[full] = 10 ** 9
    order = np.argsort(off, kind='stable')[:CAP]; idx = np.arange(N)
    best = (0, None)
    for chi in order.tolist():
        if off[chi] > 6: break
        W = np.zeros(N, dtype=bool)
        for d in ind: W |= ind[d] & ind[d][idx ^ chi]
        G = bad | bad[idx ^ chi]
        g = np.rint(wht(wht(W.astype(np.float64)) * wht(G.astype(np.float64))) / N).astype(np.int64)     # g[tau] = |tau.W meet G|
        tau = int(np.argmin(g)); tot = 2 * 17394 - int(off[chi]) - int(g[tau])
        if tot > best[0]: best = (tot, (chi, tau, int(off[chi]), int(diag[chi]), int(W.sum()), int(g[tau])))
    chi, tau, o, dg, w, gm = best[1]
    pat = lambda c: ''.join('-' if (c >> i) & 1 else '+' for i in range(M))
    print('z = %d, the five of 13 %s %s: best %d of 131072 (twice 17394 is %d): chi %s (off the diagonal %d, on it %d, |W| %d), tau %s (|tau.W meet (Bad u chi.Bad)| %d); %.0f s'
          % (z, T13, comp, best[0], 2 * 17394, pat(chi), o, dg, w, pat(tau), gm, time.time() - t0), flush=True)
