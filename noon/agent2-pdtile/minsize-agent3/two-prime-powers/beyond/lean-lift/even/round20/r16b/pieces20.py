"""R16b: the pieces of the row (16,2,2) for a multiset B of twenty elements on Z_n (exact, lib18.bad_at).
B is given in any order; it is reordered as C (sixteen), P, P' by the classes at the split level of 3.
For every signing (the half with first sign +, doubled):
  F0 = sum 0; N = bad at some e | n prime to 3; II = bad at some d with v_3(d) = j0; III = bad at some d with v_3(d) > j0.
  T = II outside F0 with three equal class sums; S1 = II outside F0, unequal sums; S = S1 outside N;
  W1 = III outside F0; W = W1 outside N; NP = N outside F0; BAD = all bad outside F0.
For the class C alone (signings of sixteen, half with first sign +, doubled): its split level j1, its 3-split, and
  TC = II(C) outside F0(C) with equal sums, SC = II(C) outside F0(C) with unequal sums, WC = III(C) outside F0(C), NC = N'(C).
XW = the number of signings c of C that are eps|C for some eps in W; YW = those of them in SC (and not in TC);
injS = True if eps -> eta(eps) and eps -> eta'(eps) are both injective on S."""
import numpy as np
from collections import Counter
import lib18
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def split_level(B, n, above=0):
    j = above + 1
    while n % 3 ** j == 0:
        c = Counter(b % 3 ** j for b in B)
        if len(c) > 1: return j, c
        j += 1
    return None, None
def reorder(B, n):
    j0, cl = split_level(B, n)
    assert j0 is not None and sorted(cl.values()) == [2, 2, 16], (j0, cl)
    big = [r for r, c in cl.items() if c == 16][0]; small = sorted(r for r, c in cl.items() if c == 2)
    C = [b for b in B if b % 3 ** j0 == big]; P = [b for b in B if b % 3 ** j0 == small[0]]; P2 = [b for b in B if b % 3 ** j0 == small[1]]
    return j0, C, P, P2
def masksC(C, n, j0):
    A = lib18.signs(16); j1, cl = split_level(C, n, j0)
    Nv = np.zeros(len(A), dtype=bool); II = Nv.copy(); III = Nv.copy()
    for d in lib18.divisors(n):
        v = v3(d)
        b = lib18.bad_at(C, d, A)
        if v == 0: Nv |= b
        elif j1 is not None and v == j1: II |= b
        elif j1 is not None and v > j1: III |= b
        else: assert not (b & ~Nv).any()      # bad below the split level of C: bad at the part prime to 3 (Lemma T)
    s = A.sum(axis=1, dtype=np.int64); F0 = s == 0
    if j1 is None: return dict(j1=None, split=(16,), TC=0, SC=0, WC=0, NC=2 * int((Nv & ~F0).sum())), Nv, II & False, II & False, III, F0
    keys = sorted(cl, key=lambda r: -cl[r]); sums = [A[:, [k for k in range(16) if C[k] % 3 ** j1 == r]].sum(axis=1, dtype=np.int64) for r in keys]
    eq = np.ones(len(A), dtype=bool)
    for t in range(1, len(sums)): eq &= sums[t] == sums[0]
    if len(sums) == 2: eq &= sums[0] == 0   # the empty class has sum 0
    TCm = II & ~F0 & eq; SCm = II & ~F0 & ~eq
    out = dict(j1=j1, split=tuple(sorted(cl.values(), reverse=True)), TC=2 * int(TCm.sum()), SC=2 * int(SCm.sum()), SCnotN=2 * int((SCm & ~Nv).sum()), WC=2 * int((III & ~F0).sum()), WCnotII=2 * int((III & ~F0 & ~II).sum()),
               NC=2 * int((Nv & ~F0).sum()), IIorIII=2 * int(((II | III) & ~F0).sum()), IIorIIInotN=2 * int(((II | III) & ~F0 & ~Nv).sum()), BADC=2 * int(((II | III | Nv) & ~F0).sum()))
    return out, Nv, TCm, SCm, III, F0
def pieces(B, n, want_masks=False):
    j0, C, P, P2 = reorder(B, n); B = C + P + P2
    A = lib18.signs(20); S20 = A.sum(axis=1, dtype=np.int64)
    Nv = np.zeros(len(A), dtype=bool); II = Nv.copy(); III = Nv.copy(); firstN = np.zeros(len(A), dtype=np.int64)
    byd = {}
    seen = Nv.copy(); Em = Nv.copy(); P5m = Nv.copy()
    for d in lib18.divisors(n):
        b = lib18.bad_at(B, d, A); v = v3(d)
        byd[d] = 2 * int((b & ~seen & (S20 != 0)).sum()); seen |= b
        if d > 1 and d % 3 != 0 and d % 5 != 0: Em |= b        # bad at some e > 1 prime to 15
        if d > 1 and 5 ** round(np.log(d) / np.log(5)) == d: P5m |= b   # bad at a power of 5
        if v == 0: Nv |= b
        elif v < j0: assert not (b & ~Nv).any()
        elif v == j0: II |= b
        else: III |= b
    F0 = S20 == 0
    sC = A[:, :16].sum(axis=1, dtype=np.int64); sP = A[:, 16:18].sum(axis=1, dtype=np.int64); sP2 = A[:, 18:20].sum(axis=1, dtype=np.int64)
    eq = (sC == sP) & (sP == sP2)
    Tm = II & ~F0 & eq; S1m = II & ~F0 & ~eq; Sm = S1m & ~Nv; W1m = III & ~F0; Wm = W1m & ~Nv
    out = dict(j0=j0, T=2 * int(Tm.sum()), S1=2 * int(S1m.sum()), S=2 * int(Sm.sum()), W1=2 * int(W1m.sum()), W=2 * int(Wm.sum()), WnoS=2 * int((Wm & ~II).sum()),
               NP=2 * int((Nv & ~F0).sum()), BAD=2 * int(((Nv | II | III) & ~F0).sum()))
    out['byleast'] = {d: c for d, c in byd.items() if c}
    out['E'] = 2 * int((Em & ~F0).sum()); out['P5'] = 2 * int((P5m & ~F0).sum()); out['NnotPE'] = 2 * int((Nv & ~F0 & ~Em & ~P5m).sum())
    # injectivity on S: eta = (eps|C, -eps|P) (so eps|C, eps|P determine it); eta' = (eps|C, eps|P')
    idx = np.nonzero(Sm)[0]
    k1 = idx & ((1 << 17) - 1)                     # signs of C (first +) and of P: bits 0..16 (elements 1..17)
    k2 = (idx & ((1 << 15) - 1)) | ((idx >> 17) << 15)   # signs of C and of P'
    out['injS'] = (len(set(k1.tolist())) == len(idx)) and (len(set(k2.tolist())) == len(idx))
    out['etaS'] = 2 * len(set(k1.tolist())); out['eta2S'] = 2 * len(set(k2.tolist()))
    # the class C alone
    oc, NvC, TCm, SCm, IIIC, F0C = masksC(C, n, j0)
    cw = np.zeros(1 << 15, dtype=bool); cw[np.nonzero(Wm)[0] & ((1 << 15) - 1)] = True
    out['XW'] = 2 * int(cw.sum()); out['YW'] = 2 * int((cw & SCm & ~TCm).sum()) if oc['j1'] is not None else 0
    out['XWinNC'] = 2 * int((cw & NvC & ~F0C).sum())
    out['C'] = oc
    out['sum'] = out['T'] + out['S'] + out['W'] + out['NP']
    if want_masks: return out, dict(B=B, A=A, Nv=Nv, II=II, III=III, F0=F0, Sm=Sm, Wm=Wm, Tm=Tm, NvC=NvC, SCm=SCm, TCm=TCm, cw=cw)
    return out
def struct(B, n):
    return {q: lib18.classes(B, q) for q in (3, 9, 27, 81, 243, 5, 25, 7, 49, 11, 13, 17, 19) if n % q == 0}
if __name__ == '__main__':
    import sys, time
    recs = [("the brief's record on Z_2835", [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598], 2835, 219190)]
    for name, B, n, want in recs:
        t = time.time(); p = pieces(B, n); tot = p['BAD'] + 184756
        print(name, B, n, p, 'total', tot, 'EQUAL' if tot == want else 'DIFFERENT', struct(B, n), 'seconds %.1f' % (time.time() - t), flush=True)
