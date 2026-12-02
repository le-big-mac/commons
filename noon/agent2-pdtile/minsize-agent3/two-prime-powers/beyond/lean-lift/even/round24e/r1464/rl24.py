r"""R1464 (the row (14,6,4) of twenty-four elements): a small library of my own.
Exact sets of bad signings of a multiset C on Z_n, from the integer forms of exactn.forms_at (the counter of section
37's reader of the numbers, which the briefs name as a counter that may be used; not changed): a signing is bad at d
exactly if every form vanishes on it.  Signings are numbers 0 .. 2^m - 1; bit i set means sign -1 on element i.
When run as a program it compares these sets with the sets that lib20.py gives (T18's library, copied unchanged from
round22/r1264/: the vectors of the elements in Z[zeta_d]) on random multisets: two arithmetics.
usage: rl24.py [SECONDS]"""
import sys
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn

def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def part3(d):
    while d % 3 == 0: d //= 3
    return d
_SG = {}
def SG(m):
    if m not in _SG:
        idx = np.arange(1 << m, dtype=np.int64)
        _SG[m] = (1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int64)
    return _SG[m]
def bad_all(C, n):
    """dict d -> boolean array over the 2^m signings: bad at d (exact)"""
    m = len(C); S = SG(m); out = {}
    for d in exactn.divisors(n):
        if d == 1: out[d] = (S.sum(axis=1) == 0)
        else:
            F = np.array(exactn.forms_at(C, d), dtype=np.int64)
            assert F.size > 0
            out[d] = ~np.any(S @ F.T != 0, axis=1)
    return out
def split(B, n):
    """(split level, classes as lists of indices, largest first); (None, [all]) if B never meets two classes modulo a power of 3 that divides n"""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for idx, b in enumerate(B): cl.setdefault(b % 3 ** j, []).append(idx)
        if len(cl) > 1: return j, sorted(cl.values(), key=lambda c: -len(c))
        j += 1
    return None, [list(range(len(B)))]
def facts(C, n, bs=None):
    """the sets and numbers of a multiset C that the lemmas speak of (j = 99 stands for 'no split level')"""
    bs = bad_all(C, n) if bs is None else bs
    j, cls = split(C, n); sp = tuple(len(c) for c in cls)
    F0 = bs[1]; z = np.zeros(len(F0), dtype=bool)
    N = z.copy(); II = z.copy(); III = z.copy(); allbad = z.copy(); vO = set(); lev = {}
    Z = z.copy(); ZII = z.copy(); ZIII = z.copy(); Zlow = z.copy(); wit = {}
    divs = sorted(bs)
    for d in divs:
        s = bs[d]; v = v3(d); allbad |= s
        if j is None or v < j: N |= s
        elif v == j: II |= s
        else: III |= s
        if (s & ~F0).any(): vO.add(v)
        lev.setdefault(v, z.copy()); lev[v] |= s
        if v >= 1:
            e = part3(d); below = z.copy()
            for e2 in divs:
                if e2 % 3 and e % e2 == 0: below |= bs[e2]
            w = s & ~below                       # the signings with the witness (v, e): bad at 3^v e and at no divisor of e
            Z |= w
            wit.setdefault(v, z.copy()); wit[v] |= w   # second form of the library: the signings with a witness of level v
            if j is None or v < j: Zlow |= w
            elif v == j: ZII |= w
            else: ZIII |= w
    GE = II | III
    return dict(j=j if j is not None else 99, sp=sp, cls=cls, O=int((allbad & ~F0).sum()), vO=vO, Zge=int((GE & F0).sum()),
                Ostar=int((GE & ~F0).sum()), II=int(II.sum()), IIout=int((II & ~F0).sum()), IIIout=int((III & ~F0).sum()),
                N=int(N.sum()), Np=int((N & ~F0).sum()), bad=int(allbad.sum()), lev=lev, F0=F0, allbad=allbad,
                wit=wit, Z=int(Z.sum()), ZII=int(ZII.sum()), ZIII=int(ZIII.sum()), Zlow=int(Zlow.sum()), Zset=Z, ZIIset=ZII, IIIset=III, Nset=N, IIset=II)
if __name__ == '__main__':
    import time, random
    import lib20
    secs = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
    rng = random.Random(7); t0 = time.time(); cnt = 0; nd = 0
    while time.time() - t0 < secs:
        n = rng.choice([45, 63, 105, 135, 225, 315, 99, 405, 945, 675, 1575, 147, 1215])
        m = rng.choice([4, 5, 6, 7, 8, 9, 10, 12, 14])
        B = [rng.randrange(n) for _ in range(m)]
        if rng.random() < 0.6: B = [B[i // 2 * 2] for i in range(m)]
        if rng.random() < 0.4: B = [(b // rng.choice([1, 3, 5, 7, 9, 15])) * rng.choice([1, 3, 5, 7, 9, 15]) % n for b in B]
        bs = bad_all(B, n); S = SG(m)
        for d in bs:
            if d == 1: continue
            ref = ~np.any(S @ lib20.elem_vecs(B, d) != 0, axis=1)
            assert (ref == bs[d]).all(), (B, n, d)
            nd += 1
        cnt += 1
    print('rl24.bad_all (the forms of exactn) equals the sets from the vectors of lib20 (asserted): %d multisets, %d pairs (multiset, divisor > 1), %.0f s' % (cnt, nd, time.time() - t0))
