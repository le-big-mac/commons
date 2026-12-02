"""Z20b: tools for the tests.  Exact; built on zcnt.py (Z20's counter, copied unchanged from round24b/z20/zcnt.py:
integer linear forms modulo the cyclotomic polynomials, no prime, no hash, no floating point).
Signing number s of a multiset of m elements: element k has the sign +1 if bit k of s is 0, and -1 if it is 1."""
import numpy as np
from zcnt import Signings, divisors, v3, forms, crt

_FORMS = {}

def signs_of(s, m):
    return np.array([1 - 2 * ((s >> k) & 1) for k in range(m)], dtype=np.int64)

def bad_vec(U, eta, d):
    """is the signing eta (a vector of +-1) of the multiset U bad at d?"""
    key = (tuple(U), d)
    F = _FORMS.get(key)
    if F is None:
        if len(_FORMS) > 4000: _FORMS.clear()
        F = _FORMS[key] = forms(list(U), d)
    return not np.any(F @ np.asarray(eta, dtype=np.int64))

def split3(C):
    """split level j1 of C at 3 and its classes modulo 3^j1 (lists of indices), largest class first"""
    j = 0
    while True:
        j += 1
        cl = {}
        for k, b in enumerate(C): cl.setdefault(b % 3 ** j, []).append(k)
        if len(cl) > 1: break
        if j > 12: return None, None
    K = sorted(cl.values(), key=lambda v: (-len(v), v))
    return j, K

def study(C, n, S=None):
    """exact sets for C on Z_n: bad[d]; Z; ZII; ZIII; class sums; Y = S'(C) n Z_II(C) (signing numbers)."""
    m = len(C); S = S or Signings(m)
    bad = {d: S.bad_at(C, d) for d in divisors(n)}
    j1, K = split3(C)
    Z = np.zeros(S.N, dtype=bool); ZII = np.zeros(S.N, dtype=bool); ZIII = np.zeros(S.N, dtype=bool)
    wit = {}
    for d in sorted(bad):
        j = v3(d)
        if j == 0: continue
        e = d // 3 ** j
        ok = bad[d].copy()
        for g in divisors(e): ok &= ~bad[g]
        if not ok.any(): continue
        wit[d] = ok
        Z |= ok
        if j == j1: ZII |= ok
        elif j > j1: ZIII |= ok
        else: raise AssertionError('witness below the split level')
    idx = np.arange(S.N)
    csum = []
    for cls in K:
        a = np.zeros(S.N, dtype=np.int64)
        for k in cls: a += 1 - 2 * ((idx >> k) & 1)
        csum.append(a)
    res = dict(bad=bad, Z=Z, ZII=ZII, ZIII=ZIII, wit=wit, j1=j1, K=K, csum=csum, S=S)
    if len(K) == 3:
        uneq = ~((csum[0] == csum[1]) & (csum[1] == csum[2]))
        res['Y'] = np.flatnonzero(ZII & uneq)
        res['E'] = int((Z & ~uneq).sum())
        res['Eall'] = int(((csum[0] == csum[1]) & (csum[1] == csum[2]) & (csum[0] != 0)).sum())
    return res

def kindE(U, eta, n):
    """bad at some e > 1 prime to 15 (e | n)"""
    return any(bad_vec(U, eta, e) for e in divisors(n) if e > 1 and e % 3 and e % 5)

def badset(U, eta, n, prime_to_3=True):
    return [e for e in divisors(n) if (e % 3 or not prime_to_3) and bad_vec(U, eta, e)]
