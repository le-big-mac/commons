"""agent3, 30 November 2026.  The shape of the multisets of pairs that the search records: for each multiset given
(lines 'record N on Z_n, ...: [list]' or 'Z_n: N (exact ...): [list]' of annealpairs.py's outputs, or n:b1,...,bK on
the command line), the tree of its classes modulo 3, 9, 27, ..., the sizes of its classes modulo each other prime
power of n, the number of bad signings by the LEAST divisor at which a signing is bad, and for a first split
(m - 4, 2, 2) the count of the class of m - 4 elements alone.  Counts by the pairs counter of place20.py (rows in
{-1,0,1}^K with multiplicity 2^zeros; vanishing TESTED modulo two primes = 1 mod n), so they are tests, not counts
from the definition; the total is compared with the count that the line carries (an exact recount there).
usage: shape20.py FILE [FILE ...]   or   shape20.py n:b1,...,bK"""
import sys, re, itertools
import numpy as np
def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
def setup(n):
    PR = []; k = (1 << 30) // n
    while len(PR) < 2:
        k += 1
        if is_prime(k * n + 1): PR.append(k * n + 1)
    DIV = [d for d in range(1, n + 1) if n % d == 0]
    fac = [p for p in range(2, n + 1) if n % p == 0 and is_prime(p)]
    def order_elt(P, d):
        for a in range(2, 400):
            g = pow(a, (P - 1) // d, P)
            if all(pow(g, d // q, P) != 1 for q in fac if d % q == 0): return g
        raise SystemExit('no element of order %d' % d)
    return PR, DIV, {(P, d): order_elt(P, d) for P in PR for d in DIV}, fac
TC = {}
def rows(K):
    if K not in TC:
        T = np.array(list(itertools.product((-1, 0, 1), repeat=K)), dtype=np.int64)
        TC[K] = (T, (2 ** (T == 0).sum(axis=1)).astype(np.int64))
    return TC[K]
def by_least_divisor(P_, n, S=None):
    """{d: number of signings bad at d and at no smaller divisor}, and the total, for the pairs P_ on Z_n"""
    PR, DIV, G, fac = S or setup(n); K = len(P_); T, WT = rows(K)
    bad = np.zeros(len(T), dtype=bool); by = {}
    for d in DIV:
        bd = np.ones(len(T), dtype=bool)
        for P in PR:
            v = np.array([pow(G[(P, d)], b % d, P) for b in P_], dtype=np.int64)
            bd &= ((T @ v) % P == 0)
        new = bd & ~bad; c = int(WT[new].sum()); bad |= bd
        if c: by[d] = c
    return by, int(WT[bad].sum())
def tree3(P_, n, depth=0):
    """the classes modulo 3, 9, ... as nested sizes (in elements): a class that does not split further is a number"""
    q = 3 ** (depth + 1)
    if n % q or len(set(P_)) <= 1: return 2 * len(P_)
    cl = {}
    for b in P_: cl.setdefault(b % q, []).append(b)
    if len(cl) == 1: return tree3(P_, n, depth + 1) if n % (q * 3) == 0 else 2 * len(P_)
    return tuple(sorted((tree3(v, n, depth + 1) for v in cl.values()), key=lambda t: (-size(t), str(t))))
def size(t): return t if isinstance(t, int) else sum(size(x) for x in t)
def classes(P_, q): return tuple(sorted((2 * sum(1 for b in P_ if b % q == c) for c in set(b % q for b in P_)), reverse=True))
seen = {}
def report(n, B, label, carried=None):
    P_ = sorted(B[0::2]); assert sorted(P_ + P_) == sorted(B), 'not a multiset of pairs'
    S = seen.setdefault(n, setup(n)); fac = S[3]
    by, tot = by_least_divisor(P_, n, S)
    print('%s\n   on Z_%d: %s' % (label, n, sorted(B)))
    print('   bad signings %d of %d%s; by least divisor: %s' % (tot, 1 << len(B), '' if carried is None else (' (the line carries %d: %s)' % (carried, 'equal' if carried == tot else 'DIFFERENT')), ', '.join('%d: %d' % kv for kv in sorted(by.items()))))
    print('   tree of classes modulo powers of 3: %s' % (tree3(P_, n),))
    for p in fac:
        if p == 3: continue
        q = p; line = []
        while n % q == 0: line.append('modulo %d: %s' % (q, classes(P_, q))); q *= p
        print('   ' + '; '.join(line))
    cl3 = {}
    for b in P_: cl3.setdefault(b % 3, []).append(b)
    big = max(cl3.values(), key=len)
    if len(big) == len(P_) - 2 and len(cl3) == 3:
        byC, totC = by_least_divisor(big, n, S)
        print('   the class of %d elements alone: %d bad signings of %d; by least divisor: %s' % (2 * len(big), totC, 1 << (2 * len(big)), ', '.join('%d: %d' % kv for kv in sorted(byC.items()))))
    sys.stdout.flush()
done = set()
for arg in sys.argv[1:]:
    if re.fullmatch(r'\d+:[\d,]+', arg):
        n, bs = arg.split(':'); P_ = [int(x) for x in bs.split(',')]; report(int(n), sorted(P_ + P_), 'given on the command line'); continue
    for line in open(arg):
        m = re.search(r'record (\d+) on Z_(\d+).*?: \[([0-9, ]+)\]', line) or re.search(r'Z_(\d+): (\d+) \(exact.*?: \[([0-9, ]+)\]', line)
        if not m: continue
        if line.lstrip().startswith('Z_'): n, c = int(m.group(1)), int(m.group(2))
        else: c, n = int(m.group(1)), int(m.group(2))
        B = [int(x) for x in m.group(3).split(',')]
        if (n, tuple(B)) in done: continue
        done.add((n, tuple(B))); report(n, B, '%s: %s' % (arg, line[:line.index('[')].strip()), c)
