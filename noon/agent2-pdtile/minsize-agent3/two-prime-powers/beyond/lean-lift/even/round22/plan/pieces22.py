"""Plan for twenty-two elements: the pieces of a multiset with first split (m-4, 2, 2) in the sense of T20 / R16a
(T, S', S, W, N'), its tree of classes modulo powers of 3, its classes modulo 5, 7, 11, and for the large class C the
set Bad(C) minus (F_0(C) u N'(C)).  Exact: every signing, every divisor, by the counter exactn.py of the reader of
section 37's numbers (not mine; integer arithmetic only).
usage: pieces22.py n:b1,...,bk [n:...]      (pairs: each b twice)   or   n:=b1,...,bm (elements as given)"""
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn


def sigma(m, idxs):
    """array over all signings: the sum of the signs on the elements idxs (bit i set = sign -1 on element i)"""
    s = np.zeros(1, dtype=np.int8)
    for i in range(m):
        s = np.concatenate([s + 1, s - 1]) if i in idxs else np.concatenate([s, s])
    return s  # NOTE: element i is bit i, so build from low bit: fix below


def sigma_bits(m, idxs):
    s = np.zeros(1 << m, dtype=np.int8)
    ar = np.arange(1 << m, dtype=np.int64)
    for i in idxs:
        s += (1 - 2 * ((ar >> i) & 1)).astype(np.int8)
    return s


def tree3(B, n):
    out = []
    def rec(items, lev, depth):
        k = lev
        while 3 ** k <= n * 3:
            cls = {}
            for b in items: cls.setdefault(b % 3 ** k, []).append(b)
            if len(cls) > 1:
                out.append('  ' * depth + 'modulo 3^%d: sizes %s' % (k, sorted((len(v) for v in cls.values()), reverse=True)))
                for r in sorted(cls, key=lambda r: -len(cls[r])):
                    if len(set(cls[r])) > 1: rec(cls[r], k + 1, depth + 1)
                return
            if n % 3 ** k: return
            k += 1
    rec(B, 1, 0)
    return out


def classes(B, q):
    c = {}
    for b in B: c[b % q] = c.get(b % q, 0) + 1
    return sorted(c.values(), reverse=True)


def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k


def analyse(n, B):
    m = len(B); t0 = time.time()
    print('Z_%d, %d elements %s' % (n, m, B))
    for line in tree3(B, n): print('   3-tree: ' + line)
    for q in (5, 25, 7, 49, 11, 13):
        if n % q == 0: print('   classes modulo %d: %s' % (q, classes(B, q)))
    tot, first, bad, sets = exactn.count(B, n, want_sets=True)
    print('   bad signings: %d of %d; first bad at: %s' % (tot, 1 << m, ', '.join('%d: %d' % kv for kv in sorted(first.items()))))
    # split level
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1: j0 += 1
    cls = {}
    for i, b in enumerate(B): cls.setdefault(b % 3 ** j0, []).append(i)
    parts = sorted(cls.values(), key=lambda v: -len(v))
    print('   split level %d, 3-split %s' % (j0, [len(p) for p in parts]))
    N = 1 << m
    F0 = np.zeros(N, dtype=bool); F0[sets[1]] = True
    Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)
    for d, idx in sets.items():
        if d % 3: Np[idx] = True
        elif v3(d) == j0: II[idx] = True
        elif v3(d) > j0: III[idx] = True
        else: assert False, d
    Np &= ~F0
    sg = [sigma_bits(m, p) for p in parts]
    eq = np.ones(N, dtype=bool)
    for s in sg[1:]: eq &= (s == sg[0])
    T = II & ~F0 & eq
    Sp = II & ~F0 & ~eq
    S = Sp & ~Np
    W = III & ~F0 & ~Np
    union = (T | S | W | Np)
    print('   |T| = %d, |S\'| = %d, |S| = |S\' minus N\'| = %d, |III minus F_0| = %d, |W| = |III minus (F_0 u N\')| = %d, |N\'| = %d' % (T.sum(), Sp.sum(), S.sum(), (III & ~F0).sum(), W.sum(), Np.sum()))
    print('   |T| + |S| + |W| + |N\'| = %d; the union has %d; Bad minus F_0 has %d; overlaps: T&W %d, S&W %d, T&N\' %d' % (T.sum() + S.sum() + W.sum() + Np.sum(), union.sum(), (bad & ~F0).sum(), (T & W).sum(), (S & W).sum(), (T & Np).sum()))
    # S by divisor
    byd = {}
    seen = np.zeros(N, dtype=bool)
    for d in sorted(sets):
        if d % 3 == 0 and v3(d) == j0:
            new = np.zeros(N, dtype=bool); new[sets[d]] = True; new &= S & ~seen
            if new.sum(): byd[d] = int(new.sum())
            seen |= new
    print('   S by least divisor of the split level: %s' % byd)
    # the large class
    if len(parts) == 3 and len(parts[1]) == 2 and len(parts[2]) == 2:
        C = [B[i] for i in parts[0]]; P = [B[i] for i in parts[1]]; P2 = [B[i] for i in parts[2]]
        r = C[0] % 3 ** j0
        Cs = [(c - r) // 3 ** j0 for c in C]; nC = n // 3 ** j0
        print('   the class C of %d, divided by 3^%d, on Z_%d: %s' % (len(C), j0, nC, sorted(Cs)))
        for line in tree3(Cs, nC): print('      3-tree of C: ' + line)
        for q in (5, 25, 7, 49, 11, 13):
            if n % q == 0: print('      classes of C modulo %d: %s; of C u P: %s; P, P\' modulo %d: %s, %s' % (q, classes(C, q), classes(C + P, q), q, [p % q for p in P], [p % q for p in P2]))
        totC, firstC, badC, setsC = exactn.count(Cs, nC, want_sets=True)
        NC = 1 << len(Cs)
        F0C = np.zeros(NC, dtype=bool); F0C[setsC[1]] = True
        NpC = np.zeros(NC, dtype=bool); B3 = np.zeros(NC, dtype=bool)
        for d, idx in setsC.items():
            if d % 3: NpC[idx] = True
            else: B3[idx] = True
        NpC &= ~F0C
        print('      C: %d bad, %d outside F_0(C); first bad at: %s' % (totC, totC - int(F0C.sum()), ', '.join('%d: %d' % kv for kv in sorted(firstC.items()))))
        print('      C: |N\'(C)| = %d; |Bad(C) minus (F_0(C) u N\'(C))| = %d; bad at a divisor divisible by 3 and outside F_0(C): %d' % (NpC.sum(), (badC & ~F0C & ~NpC).sum(), (B3 & ~F0C).sum()))
        # A = C u P
        A = C + P
        totA, firstA, badA, setsA = exactn.count(A, n, want_sets=True, ds=[d for d in exactn.divisors(n) if d % 3])
        NA = 1 << len(A)
        F0A = np.zeros(NA, dtype=bool); F0A[setsA[1]] = True
        NpA = badA & ~F0A
        sP = sigma_bits(len(A), [len(C), len(C) + 1])
        print('      A = C u P: |N\'(A)| = %d, of them with equal signs on P: %d; first bad at: %s' % (NpA.sum(), (NpA & (sP != 0)).sum(), ', '.join('%d: %d' % kv for kv in sorted(firstA.items()))))
    print('   %d s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    for a in sys.argv[1:]:
        n, bs = a.split(':'); n = int(n)
        if bs.startswith('='):
            B = [int(x) for x in bs[1:].split(',')]
        else:
            P = [int(x) for x in bs.split(',')]; B = sorted(P + P)
        analyse(n, B)
