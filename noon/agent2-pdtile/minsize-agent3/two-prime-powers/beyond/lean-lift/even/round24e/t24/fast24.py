"""T24: exact sets of bad signings of a multiset of m <= 24 elements on Z_n by divisor.  The signings with first sign +
are numbered idx < 2^(m-1) (bit i set: sign - on element i+1).  For a divisor d the integer vector of each element
(lib24t.elem_vecs: T18's tensor form of Z[zeta_d], T22's lib22.py copied unchanged) is dotted with a random integer
functional; the values of all signings are formed as the outer sum of the values of two halves (int64, exact); a
signing whose value is 0 is then tested with the WHOLE integer vector (a float64 matrix product of small integers:
exact).  So the sets are exact; the random numbers change the running time only.  The idea of testing by one functional
first is T18's/T22's (fast22.py); the halves are mine (so that twenty-four elements stay below 2 GB)."""
import numpy as np
import lib24t
_rng = np.random.default_rng(2026120224)
def halves(m):
    nb = m - 1; lo = min(12, nb); hi = nb - lo
    return lo, hi
def half_tables(w, m):
    """w: values of the m elements (int64).  returns (L, H) with value(idx) = H[idx >> lo] + L[idx & (2^lo - 1)]"""
    lo, hi = halves(m)
    def tab(ws):
        t = np.zeros(1, dtype=np.int64)
        for x in ws: t = np.concatenate([t + x, t - x])        # new bit is the highest: 0 -> +x, 1 -> -x
        return t
    return tab(w[1:1 + lo]) + w[0], tab(w[1 + lo:])
def sign_rows(c, m):
    A = np.ones((len(c), m), dtype=np.float64); A[:, 1:] = 1 - 2 * ((c[:, None] >> np.arange(m - 1)[None, :]) & 1)
    return A
def bad_set(B, d):
    """boolean vector over the 2^(m-1) signings with first sign +: bad at d (exact)"""
    m = len(B); lo, hi = halves(m)
    if d == 1:
        L, H = half_tables(np.ones(m, dtype=np.int64), m); return (H[:, None] + L[None, :] == 0).ravel()
    V = lib24t.elem_vecs(B, d); v = _rng.integers(1, 1 << 30, size=V.shape[1], dtype=np.int64); w = V @ v
    L, H = half_tables(w, m); cand = np.nonzero((H[:, None] + L[None, :] == 0).ravel())[0]
    ok = np.zeros(1 << (m - 1), dtype=bool); Vf = V.astype(np.float64); step = max(16, (1 << 22) // V.shape[1])
    for c0 in range(0, len(cand), step):
        c = cand[c0:c0 + step]; ok[c] = ~np.any(sign_rows(c, m) @ Vf != 0, axis=1)
    return ok
def class_sums(parts, m):
    """for each index list in parts: int8 vector of the sum of the signs on it, over the signings with first sign +"""
    out = []
    for p in parts:
        w = np.zeros(m, dtype=np.int64); w[list(p)] = 1; L, H = half_tables(w, m); out.append((H[:, None] + L[None, :]).ravel().astype(np.int8))
    return out
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def split3(A, n):
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for i, x in enumerate(A): cl.setdefault(x % 3 ** j, []).append(i)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda v: -len(v)); return j, tuple(len(p) for p in parts), parts
        j += 1
    return None, (len(A),), [list(range(len(A)))]
def pieces(B, n, want_sets=False):
    """exact pieces of B on Z_n from the definition (every signing, every divisor): dict of counts (all 2^m signings):
    F0, bad (all), Np = N' (bad at some e prime to 3, outside F0), II (bad at some d with v3(d) = j0), III (v3(d) > j0),
    E (three equal class sums, not 0; only for three classes), IIrest = II outside F0 and E, IIIF = III outside F0,
    IIIo = III outside F0 and N', and 'first' = the count by the least divisor"""
    m = len(B); j0, sp, parts = split3(B, n); N = 1 << (m - 1)
    F0 = bad_set(B, 1); Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool); seen = F0.copy(); first = {1: 2 * int(F0.sum())} if F0.any() else {}
    low = np.zeros(N, dtype=bool)          # bad at some d > 1 with 0 < v3(d) < j0 (Lemma T says: inside N)
    for d in lib24t.divisors(n):
        if d == 1: continue
        s = bad_set(B, d); k = v3(d)
        new = int((s & ~seen).sum())
        if new: first[d] = 2 * new
        seen |= s
        if k == 0: Np |= s
        elif j0 is not None and k == j0: II |= s
        elif j0 is not None and k > j0: III |= s
        else: low |= s
    Nall = Np | F0; Np &= ~F0
    out = dict(split=sp, j0=j0, parts=parts, F0=2 * int(F0.sum()), bad=2 * int(seen.sum()), Np=2 * int(Np.sum()), II=2 * int(II.sum()), III=2 * int(III.sum()), IIIF=2 * int((III & ~F0).sum()),
               IIoutN=2 * int((II & ~F0 & ~Np).sum()),
               IIIo=2 * int((III & ~F0 & ~Np).sum()), first=first, lemmaT=not (low & ~Nall).any(), R0=not (seen & ~F0 & ~Np & ~II & ~III).any())
    if len(parts) == 3:
        cs = class_sums(parts, m); E = (cs[0] == cs[1]) & (cs[1] == cs[2]) & (cs[0] != 0)
        out.update(E=2 * int(E.sum()), EinII=not (E & ~II).any(), IIrest=2 * int((II & ~F0 & ~E).sum()), IIrestNotNp=2 * int((II & ~F0 & ~E & ~Np).sum()))
        if want_sets: out['sets'] = dict(F0=F0, Np=Np, II=II, III=III, E=E, cs=cs)
    elif want_sets: out['sets'] = dict(F0=F0, Np=Np, II=II, III=III, cs=class_sums(parts, m))
    if want_sets: out['sets']['bad'] = seen
    return out
if __name__ == '__main__':
    import time
    tests = [([36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598], 2835, 219190),
             ([558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835, 57604),
             ([1, 1, 25, 25, 48, 48, 49, 49, 62, 62, 80, 80, 98, 98, 102, 102], 135, 15210)]
    for B, n, want in tests:
        t = time.time(); p = pieces(B, n); c2 = lib24t.count(B, n)
        print(n, len(B), p['bad'], c2, want, 'EQUAL' if p['bad'] == want == c2 else 'DIFFERENT', '%.1f s' % (time.time() - t), flush=True); assert p['bad'] == want == c2 and p['lemmaT'] and p['R0']
    rr = np.random.default_rng(7); k = 0
    for n in (35, 175, 245, 385, 105, 315, 135, 77, 85, 945):
        for m in (10, 12, 13, 15):
            for _ in range(3):
                B = [int(x) for x in rr.integers(0, n, size=m)]
                if rr.random() < 0.5: B = [B[i // 2 * 2] for i in range(m)]
                p = pieces(B, n); c2, det = lib24t.count(B, n, detail=True); assert p['bad'] == c2 and p['first'] == det and p['lemmaT'] and p['R0'], (B, n, p, c2, det); k += 1
    print('fast24.pieces agrees with lib24t.count (the total and the count by the least divisor) on %d random multisets (asserted)' % k, flush=True)
    REC22 = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
    B = sorted(x for x in REC22 for _ in (0, 1)); t = time.time(); p = pieces(B, 93555)
    print('the record of twenty-two on Z_93555: %d bad signings (%.0f s); split %s; E %d, the rest of II outside F_0 %d, III outside F_0 %d, N\' %d' % (p['bad'], time.time() - t, p['split'], p['E'], p['IIrest'], p['IIIF'], p['Np']), flush=True)
    assert p['bad'] == 836930 and (p['E'], p['Np']) == (87516, 8206)
    REC24 = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
    t = time.time(); p = pieces(REC24, 467775)
    print('the best multiset of twenty-four on Z_467775: %d bad signings (%.0f s); split %s; E %d, the rest of II outside F_0 %d, III outside F_0 %d (outside N\' too: %d), N\' %d' % (p['bad'], time.time() - t, p['split'], p['E'], p['IIrest'], p['IIIF'], p['IIIo'], p['Np']), flush=True)
    assert p['bad'] == 3206110 and p['Np'] == 30928 and p['E'] == 335920
