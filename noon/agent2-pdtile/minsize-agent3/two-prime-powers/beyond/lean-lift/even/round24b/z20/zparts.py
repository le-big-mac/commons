"""Z20 (after the referees' reports): the parts of Z(C) for a multiset C whose split level is 1 (its classes are its
classes modulo 3), from the definitions, with zcnt (exact): E (three equal class sums, not 0), Z_II (a witness (1, e)),
Z_III (a witness (j, e), j > 1), Y = Z_II minus E, and Y cut into Y_E (some difference of two class sums lies in SigmaE
of the pair) and Y_5 (the rest); N'(C); the signings of N'(C) of the kind E (bad at some e > 1 prime to 15)."""
import numpy as np
import zcnt, iitab
_S = {}
_BITS = {}
def bits(m):
    if m not in _BITS: _BITS[m] = (1 - 2 * ((np.arange(1 << m)[:, None] >> np.arange(m)) & 1)).astype(np.int8)
    return _BITS[m]
def parts(C, n, want=False):
    m = len(C)
    if m not in _S: _S[m] = zcnt.Signings(m)
    S = _S[m]
    res = zcnt.analyse(C, n, S, want_sets=True); bad = res['sets']['bad']
    ZII = np.zeros(S.N, dtype=bool); ZIII = np.zeros(S.N, dtype=bool); EK = np.zeros(S.N, dtype=bool)
    for d in bad:
        j = zcnt.v3(d)
        if j == 0:
            if d > 1 and d % 5: EK |= bad[d]
            continue
        ok = bad[d].copy()
        for g in zcnt.divisors(d // 3 ** j): ok &= ~bad[g]
        if j == 1: ZII |= ok
        else: ZIII |= ok
    cls = [[x for x in range(m) if C[x] % 3 == r] for r in range(3)]
    cls = [c for c in cls if c]; k = [len(c) for c in cls]
    out = dict(k=tuple(sorted(k, reverse=True)), Z=res['Z'], ZII=int(ZII.sum()), ZIII=int(ZIII.sum()), Np=res['Np'],
               NpE=int((res['sets']['Np'] & EK).sum()), firstwit=res['firstwit'], Z0=res['Z0'])
    if len(cls) == 3:
        idx = np.flatnonzero(ZII); sg = bits(m)[idx].astype(np.int16)
        a = np.stack([sg[:, c].sum(axis=1) for c in cls], axis=1)
        eq = (a[:, 0] == a[:, 1]) & (a[:, 1] == a[:, 2])
        kindE = np.zeros(len(idx), dtype=bool)
        for s in range(3):
            for t in range(s + 1, 3):
                se = iitab.SE(k[s] + k[t])
                kindE |= np.array([int(v) in se for v in (a[:, s] - a[:, t])], dtype=bool)
        kindE &= ~eq
        out.update(E=int(eq.sum()), Y=int((~eq).sum()), YE=int(kindE.sum()), Y5=int((~eq & ~kindE).sum()))
        if want:
            out['YE_signs'] = sg[kindE]; out['YE_idx'] = idx[kindE]; out['cls'] = cls; out['Y_signs'] = sg[~eq]
    return out
