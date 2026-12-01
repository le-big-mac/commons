"""W18: exact counts for a multiset C on Z_n (n odd): Z(C) and its pieces, from the definition.
Z(C) = the signings of C that are bad at some 3^j*e (j >= 1, 3 does not divide e) and at no divisor of this e (1 included).
Uses lib18.py (a copy of T18's library, from round20/r16a): bad_at(C, d, A) is exact.
All counts returned are numbers of signings (both signs), i.e. twice the counts over signings with first sign +."""
import sys, os
import numpy as np
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib18

def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def p3(d):
    while d % 3 == 0: d //= 3
    return d
def split3(C, n):
    """(j1, list of index lists of the classes modulo 3^j1), j1 the least j with at least two classes modulo 3^j; (None, [all]) if none"""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for i, b in enumerate(C): cl.setdefault(b % (3 ** j), []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda t: (-len(t), t))
        j += 1
    return None, [list(range(len(C)))]
def classes(C, q): return tuple(sorted(Counter(b % q for b in C).values(), reverse=True))
def analyse(C, n, want_masks=False):
    m = len(C); A = lib18.signs(m)
    divs = lib18.divisors(n)
    bad = {d: lib18.bad_at(C, d, A) for d in divs}
    E0 = [e for e in divs if e % 3 != 0]
    badE = {}
    for e in E0:
        x = np.zeros(len(A), dtype=bool)
        for g in E0:
            if e % g == 0: x |= bad[g]
        badE[e] = x
    Z = np.zeros(len(A), dtype=bool)
    j1, cls = split3(C, n)
    ZII = np.zeros(len(A), dtype=bool); ZIII = np.zeros(len(A), dtype=bool)   # with a witness at level j1 / above j1
    for d in divs:
        if d % 3 == 0:
            w = bad[d] & ~badE[p3(d)]
            Z |= w
            if j1 is not None and v3(d) == j1: ZII |= w
            if j1 is not None and v3(d) > j1: ZIII |= w
            if j1 is None or v3(d) < j1: assert not w.any()      # Lemma 1: no witness below the split level
    F0 = bad[1]
    N = badE[p3(n)]
    Np = N & ~F0
    Bad = np.zeros(len(A), dtype=bool)
    for d in divs: Bad |= bad[d]
    out = {'n': n, 'split': tuple(len(c) for c in cls), 'j1': j1, 'Z': 2 * int(Z.sum()), 'Np': 2 * int(Np.sum()),
           'Z&Np': 2 * int((Z & Np).sum()), 'Bad-F0-Np': 2 * int((Bad & ~F0 & ~Np).sum()), 'Bad-F0': 2 * int((Bad & ~F0).sum())}
    assert not (Z & F0).any()
    assert not ((Bad & ~F0 & ~Np) & ~Z).any()      # Bad \ (F0 u N') lies in Z
    if j1 is not None:
        II = np.zeros(len(A), dtype=bool); III = np.zeros(len(A), dtype=bool)
        for d in divs:
            if v3(d) == j1: II |= bad[d]
            if v3(d) > j1: III |= bad[d]
        sums = [A[:, c].sum(axis=1, dtype=np.int64) for c in cls]
        eq = np.ones(len(A), dtype=bool)
        for s in sums[1:]: eq &= (s == sums[0])
        if len(cls) == 2: eq[:] = False      # two classes: "three equal sums" has no meaning; third class empty
        Eq = II & ~F0 & eq if len(cls) == 3 else np.zeros(len(A), dtype=bool)
        Sp = II & ~F0 & ~Eq
        out.update({'E': 2 * int(Eq.sum()), "S'": 2 * int(Sp.sum()), "Z&S'": 2 * int((Z & Sp & ~III).sum()),
                    'III-F0': 2 * int((III & ~F0).sum()), 'Z&III': 2 * int((Z & III).sum()), 'Z&E': 2 * int((Z & Eq).sum()),
                    "Z&S'&Np": 2 * int((Z & Sp & ~III & Np).sum())})
        out.update({'s': 2 * int((Sp & ZII).sum()), 'ZIII': 2 * int(ZIII.sum()), 'ZII': 2 * int(ZII.sum())})
        assert not (ZII & ~(Eq | Sp)).any() and not (ZIII & ~III).any() and not (ZIII & F0).any()
        assert not (Z & ~(Eq | (Sp & ZII) | ZIII)).any()      # Z lies in E u (S' with a witness at level j1) u Z_III
        assert not (Z & ~(II | III)).any()        # Z lies in II u III
        if len(cls) == 2: assert not (Z & ~III).any() and not ZII.any()     # two classes: Z lies in III, no witness at level j1
        if want_masks: out['masks'] = dict(Z=Z, Sp=Sp, III=III, Eq=Eq, Np=Np, F0=F0, bad=bad, A=A, cls=cls, II=II, ZII=ZII, ZIII=ZIII)
    return out
if __name__ == '__main__':
    import time
    named = [
        ("T18's record (6,6,6)", [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835),
        ("R14a's record (14,2,2)", [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691], 2835),
        ("T18's named (14,2,2) with C (6,4,4)", [54, 54, 168, 168, 219, 219, 381, 381, 465, 465, 482, 482, 585, 585, 603, 603, 622, 622], 945),
        ("second referee's (6,6,6), seven pairs", [558, 558, 646, 646, 1032, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1924, 1924, 2037, 2381, 2381, 2604], 2835),
    ]
    rec = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
    B22 = [x for x in rec for _ in range(2)]
    cl = Counter(b % 3 for b in B22); big = max(cl, key=cl.get)
    C18 = [b for b in B22 if b % 3 == big]
    named.append(("the class of eighteen of the record of twenty-two (Z_93555)", C18, 93555))
    for name, C, n in named:
        t = time.time(); r = analyse(C, n)
        print(name, '|', C, '\n   ', r, '| 5:', classes(C, 5), '7:', classes(C, 7), 'seconds %.1f' % (time.time() - t), flush=True)

def nprime(U, n):
    """(|N'(U)|, U is 5-free, every signing of N'(U) has all signs but one equal) for a sub-multiset U: N'(U) = bad at some e prime to 3, sum not 0;
    5-free: every signing of N'(U) is bad at some e > 1 prime to 15."""
    m = len(U); A = lib18.signs(m)
    E0 = [e for e in lib18.divisors(n) if e % 3 != 0]
    N = np.zeros(len(A), dtype=bool); N15 = np.zeros(len(A), dtype=bool)
    F0 = lib18.bad_at(U, 1, A)
    for e in E0:
        if e == 1: continue
        b = lib18.bad_at(U, e, A); N |= b
        if e % 5 != 0: N15 |= b
    Np = N & ~F0
    sm = np.abs(A.sum(axis=1, dtype=np.int64))
    all10 = not (Np & (sm != m - 2)).any()        # every signing of N'(U) has all signs but one equal (for twelve elements: sum +-10)
    return 2 * int(Np.sum()), not (Np & ~N15).any(), all10
