# Exact counts for Statement C5, from the definitions.  All signings, integer arithmetic only.
#   Q_eps(zeta_d) is computed as the remainder of sum eps_b X^(b mod d) modulo the cyclotomic polynomial Phi_d
#   (integer coefficients); it is an integer -v_d iff the remainder is a constant.
# Modes:
#   selfcheck                         named cases, comparison with floating-point roots of unity, a planted failure
#   exh L kmax [seconds]              every multiset of 0..kmax elements of Z_L
#   rand L rmax seconds seed          random decorations of several kinds on Z_L
import sys, time, itertools, random, cmath
from fractions import Fraction as F
from math import comb
import numpy as np

def prime_factors(n):
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

_cyc = {}
def polydiv(a, b):
    # exact division of integer polynomial a by monic b (lists, low degree first)
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        cf = a[i + len(b) - 1]
        q[i] = cf
        if cf:
            for j, bj in enumerate(b):
                a[i + j] -= cf * bj
    assert not any(a), "inexact division"
    return q

def cyclo(n):
    if n not in _cyc:
        num = [-1] + [0] * (n - 1) + [1]
        for d in divisors(n):
            if d < n:
                num = polydiv(num, cyclo(d))
        _cyc[n] = num
    return _cyc[n]

def table(d):
    # row y: the coefficients of X^y mod Phi_d
    ph = cyclo(d)
    k = len(ph) - 1
    T = np.zeros((d, k), dtype=np.int32)
    cur = [0] * k
    cur[0] = 1
    for y in range(d):
        T[y] = cur
        top = cur[-1]
        cur = [0] + cur[:-1]
        if top:
            for j in range(k):
                cur[j] -= top * ph[j]
    return T

class Mod:
    def __init__(self, L):
        self.L = L
        self.pr = prime_factors(L)
        assert all(L % (p * p) for p in self.pr) and L % 2 == 1
        self.divs = divisors(L)
        self.tab = {d: table(d) for d in self.divs}
        self.pf = {d: prime_factors(d) for d in self.divs}
        self.f = {p: F(1, 2 ** (p - 2)) for p in self.pr}
        self.lemC = {}
        for d in self.divs[1:]:
            b = F(1)
            for p in self.pf[d]:
                b *= self.f[p]
            self.lemC[d] = b
        X = F(1)
        for p in self.pr:
            if p >= 5:
                X *= 1 + self.f[p]
        self.X = X
        self.three = (L % 3 == 0)
        big = [p for p in self.pr if p >= 5]
        e2 = sum((self.f[p] * self.f[q] for i, p in enumerate(big) for q in big[i + 1:]), F(0))
        self.U = F(1, 2) + X - 1 - e2 / 2          # U(L') (used only when 3 | L)
        self.tail = F(3, 2) * (X - 1) if self.three else X - 1

SHAPES = ['S11', 'S1n', 'OO', 'M0', 'M2', 'E0', 'EE', 'all0', 'N(3 not| L)']
BOUND_B = {'S1n': F(619553, 10**6), 'OO': F(557053, 10**6), 'M0': F(244553, 10**6), 'M2': F(244553, 10**6),
           'E0': F(244553, 10**6), 'EE': F(244553, 10**6), 'all0': F(244553, 10**6), 'N(3 not| L)': F(163035, 10**6)}

def shape_codes(M, n1, n2):
    # vectorised: index into SHAPES
    if not M.three:
        return np.full(n1.shape, 8, dtype=np.int64)
    o1, o2 = (n1 % 2 == 1), (n2 % 2 == 1)
    lo, hi = np.minimum(n1, n2), np.maximum(n1, n2)
    code = np.full(n1.shape, -1, dtype=np.int64)
    code[(n1 == 0) & (n2 == 0)] = 7
    code[(n1 == 1) & (n2 == 1)] = 0
    code[o1 & o2 & (lo == 1) & (hi >= 3)] = 1
    code[o1 & o2 & (lo >= 3)] = 2
    ev = np.where(o1, n2, n1)          # in the mixed case: the size of the even class
    code[(o1 ^ o2) & (ev == 0)] = 3
    code[(o1 ^ o2) & (ev >= 2)] = 4
    code[~o1 & ~o2 & (lo == 0) & (hi >= 2)] = 5
    code[~o1 & ~o2 & (lo >= 2)] = 6
    assert (code >= 0).all()
    return code

def analyse(M, D):
    """D: (N, r) integer array of residues mod L.  Returns integer counts over all 2^r signings:
       K (number of values of the other parity, summed), Nd[d] (new at d, other parity), Pn[d] (new at d), Pe[d] (exists)."""
    N, r = D.shape
    ex, val = {}, {}
    for d in M.divs:
        T = M.tab[d]
        S = np.zeros((N, 1, T.shape[1]), dtype=np.int32)
        for i in range(r):
            m = T[D[:, i] % d][:, None, :]
            S = np.concatenate([S + m, S - m], axis=1)
        val[d] = -S[:, :, 0]
        ex[d] = ~(S[:, :, 1:].any(axis=2))
        del S
    assert ex[1].all()
    Nd, Pn, Pe = {}, {}, {}
    cnt = np.zeros((N, 2 ** r), dtype=np.int32)
    acc = np.zeros(N, dtype=np.int64)
    prev = []
    for d in M.divs[1:]:
        other = ex[d] & (((val[d] - r) & 1) == 1)
        new = ex[d].copy()
        for p in M.pf[d]:
            dd = d // p
            new &= ~(ex[dd] & (val[dd] == val[d]))
        first = other.copy()
        for d2 in prev:
            first &= ~(ex[d2] & (val[d2] == val[d]))
        cnt += first
        prev.append(d)
        Nd[d] = (new & other).sum(axis=1).astype(np.int64)
        Pn[d] = new.sum(axis=1).astype(np.int64)
        Pe[d] = ex[d].sum(axis=1).astype(np.int64)
        acc += Nd[d]
    K = cnt.sum(axis=1).astype(np.int64)
    # K_same, for the named cases only
    cs = np.ones((N, 2 ** r), dtype=np.int32)
    prev = []
    for d in M.divs[1:]:
        same = ex[d] & (((val[d] - r) & 1) == 0) & (val[d] != val[1])
        for d2 in prev:
            same &= ~(ex[d2] & (val[d2] == val[d]))
        cs += same
        prev.append(d)
    Ks = cs.sum(axis=1).astype(np.int64)
    return K, Ks, Nd, Pn, Pe, acc

class Stats:
    def __init__(self, M):
        self.M = M
        self.n = {}            # (kind, shape) -> count
        self.maxK = {}         # shape -> (Fraction, decoration)
        self.maxQ = {}         # shape -> (Fraction quotient K/bound(a), decoration)
        self.eqA = 0
        self.eqU = {}
        self.fail = 0
        self.total = 0
        self.pairs = 0
        self.pos = {}          # kind of d -> number of pairs with N_d > 0
        self.eqC = {}          # kind of d -> number of pairs with P(new at d) = Lemma C's bound
        self.acc_eq = 0
        self.rmin, self.rmax = 10**9, -1
        self.minroom = None
        self.posnew = 0

    def dkind(self, d):
        pf = self.M.pf[d]
        if d == 3:
            return '3'
        if 3 in pf:
            return '3e, e prime' if len(pf) == 2 else '3e, e composite'
        return 'p>=5' if len(pf) == 1 else 'e composite, 3 not| e'

    def add(self, D, kind='exh'):
        M = self.M
        N, r = D.shape
        K, Ks, Nd, Pn, Pe, acc = analyse(M, D)
        two = 2 ** r
        n1 = (D % 3 == 1).sum(axis=1) if M.three else np.zeros(N, dtype=np.int64)
        n2 = (D % 3 == 2).sum(axis=1) if M.three else np.zeros(N, dtype=np.int64)
        code = shape_codes(M, n1, n2)
        self.total += N
        self.rmin, self.rmax = min(self.rmin, r), max(self.rmax, r)
        # t_3 as a count over signings
        t3 = np.zeros(N, dtype=np.int64)
        if M.three:
            for i in range(N):
                a, b = int(n1[i]), int(n2[i])
                if a % 2 == 1 and b % 2 == 1:
                    t3[i] = comb(a + b, (a + b) // 2) * 2 ** (r - a - b)
        A, B = M.tail.numerator, M.tail.denominator
        # --- checks, in integers
        bad = np.zeros(N, dtype=bool)
        msgs = [[] for _ in range(N)] if N <= 64 else None
        def flag(mask, text):
            nonlocal bad
            if mask.any():
                bad |= mask
                for i in np.nonzero(mask)[0][:5]:
                    print(f"FAILURE [{text}] L={M.L} D={sorted(int(x) for x in D[i])} K_other={F(int(K[i]), two)} "
                          f"n1,n2={int(n1[i])},{int(n2[i])} shape={SHAPES[code[i]]}", flush=True)
        # line 1: the accounting
        flag(K > acc, "accounting K_other <= sum N_d")
        self.acc_eq += int((K == acc).sum())
        # line 2: Lemma C at every d > 1 (and its stronger form)
        for d in M.divs[1:]:
            c = M.lemC[d]
            flag(Pn[d] * c.denominator > two * c.numerator, f"Lemma C at d={d}")
            flag((Pn[d] > 0) & (Pe[d] * c.denominator > two * c.numerator), f"Lemma C (exists form) at d={d}")
            k = self.dkind(d)
            self.pos[k] = self.pos.get(k, 0) + int((Nd[d] > 0).sum())
            self.eqC[k] = self.eqC.get(k, 0) + int((Pn[d] * c.denominator == two * c.numerator).sum())
            self.posnew += int((Pn[d] > 0).sum())
            self.pairs += N
        # line 3: N_3 = t_3
        if M.three:
            flag(Nd[3] != t3, "N_3 = t_3")
        # (a)
        lhs = K * B
        rhs = t3 * B + A * two
        flag(lhs > rhs, "(a)")
        self.eqA += int((lhs == rhs).sum())
        # (b), (c) and statistics by shape
        for s in range(9):
            m = code == s
            if not m.any():
                continue
            name = SHAPES[s]
            self.n[(kind, name)] = self.n.get((kind, name), 0) + int(m.sum())
            idx = np.nonzero(m)[0]
            if name in BOUND_B:
                bb = BOUND_B[name]
                flag(m & (K * bb.denominator >= bb.numerator * two), f"(b) {name}")
            if M.three:
                U = M.U
                flag(m & (K * U.denominator > U.numerator * two), "(c) K_other <= U(L')")
                self.eqU[name] = self.eqU.get(name, 0) + int((m & (K * U.denominator == U.numerator * two)).sum())
                if name != 'S11':
                    # room: U - K > 0.0413
                    j = idx[np.argmax(K[idx])]
                    room = U - F(int(K[j]), two)
                    if room <= F(413, 10**4):
                        flag(m & (K == K[j]), "(c) room > 0.0413")
                    if self.minroom is None or room < self.minroom[0]:
                        self.minroom = (room, sorted(int(x) for x in D[j]), name)
            j = idx[np.argmax(K[idx])]
            kf = F(int(K[j]), two)
            if name not in self.maxK or kf > self.maxK[name][0]:
                self.maxK[name] = (kf, sorted(int(x) for x in D[j]))
            # quotient K / bound(a): maximise K*B / (t3*B + A*two) (floats to locate, fraction to record)
            den = rhs[idx].astype(np.float64)
            with np.errstate(divide='ignore', invalid='ignore'):
                q = np.where(den > 0, lhs[idx] / den, 0.0)
            j = idx[int(np.argmax(q))]
            if rhs[j] > 0:
                qf = F(int(lhs[j]), int(rhs[j]))
                if name not in self.maxQ or qf > self.maxQ[name][0]:
                    self.maxQ[name] = (qf, sorted(int(x) for x in D[j]), F(int(K[j]), two))
        self.fail += int(bad.sum())
        return K, Ks

    def report(self, title):
        M = self.M
        print(f"=== {title}: L={M.L}; decorations {self.total}; sizes {self.rmin}..{self.rmax}; FAILURES {self.fail}")
        print(f"    bound (a) tail = {M.tail} ; U(L') = {M.U if M.three else '-'}")
        print(f"    pairs (D, d>1): {self.pairs}; P(new at d) > 0 in {self.posnew}; N_d > 0 by kind of d: {self.pos}")
        print(f"    P(new at d) = Lemma C's bound, by kind of d: {self.eqC}")
        print(f"    accounting with equality in {self.acc_eq} of {self.total}; (a) with equality in {self.eqA}; K_other = U(L') by shape: {self.eqU}")
        kinds = sorted(set(k for k, _ in self.n))
        for k in kinds:
            print(f"    kind {k}: " + ", ".join(f"{s} {self.n[(k, s)]}" for s in SHAPES if (k, s) in self.n)
                  + f"  [total {sum(v for (kk, s), v in self.n.items() if kk == k)}]")
        for s in SHAPES:
            if s in self.maxK:
                kf, dd = self.maxK[s]
                line = f"    {s}: n={sum(v for (kk, ss), v in self.n.items() if ss == s)}; largest K_other {kf} = {float(kf):.6f} at {dd}"
                if s in self.maxQ:
                    qf, dq, kq = self.maxQ[s]
                    line += f"; largest K_other/bound(a) {float(qf):.6f} (K_other {kq}) at {dq}"
                print(line)
        if self.minroom:
            print(f"    least U(L') - K_other outside (S11): {self.minroom[0]} = {float(self.minroom[0]):.6f} at {self.minroom[1]} ({self.minroom[2]})")
        sys.stdout.flush()

def crt3(c, t, Lp):
    # the element of Z_(3 Lp) that is c mod 3 and t mod Lp
    for k in range(3):
        x = t + k * Lp
        if x % 3 == c:
            return x
    raise ValueError

def singles(M, p, rng, mode):
    # one element in each nonzero class modulo p; mode 0: 0 modulo L/p; 1: 0 mod 3, random otherwise; 2: random otherwise
    L = M.L
    out = []
    for j in range(1, p):
        cands = [x for x in range(L) if x % p == j and ((mode == 0 and all(x % q == 0 for q in M.pr if q != p))
                                                        or (mode == 1 and x % 3 == 0) or mode == 2)]
        out.append(rng.choice(cands))
    return out

LAYERS = [(1, 1), (1, 3), (3, 1), (1, 5), (5, 1), (3, 3), (3, 5), (1, 0), (0, 1), (3, 0), (0, 5), (1, 2), (2, 1), (2, 3), (3, 2), (1, 4),
          (2, 0), (0, 2), (4, 0), (2, 2), (2, 4), (4, 2), (0, 0)]

def gen(M, rng, rmax):
    L = M.L
    big = [p for p in M.pr if p >= 5]
    kind = rng.choice(['uniform', 'few residues', 'layer + multiples of 3', 'layer + singles', 'singles any class mod 3', 'layer + singles, changed'])
    if kind == 'uniform' or not M.three:
        r = rng.randint(1, rmax)
        return 'uniform', [rng.randrange(L) for _ in range(r)]
    if kind == 'few residues':
        res = [rng.randrange(L) for _ in range(rng.randint(1, 4))]
        r = rng.randint(1, rmax)
        return kind, [rng.choice(res) for _ in range(r)]
    Lp = L // 3
    if kind == 'singles any class mod 3':
        D = []
        for p in rng.sample(big, rng.randint(1, len(big))):
            if len(D) + p - 1 <= rmax:
                D += singles(M, p, rng, 2 if rng.random() < 0.7 else 0)
        while len(D) < rmax and rng.random() < 0.5:
            D.append(rng.randrange(L))
        if not D:
            D = [rng.randrange(L)]
        return kind, D
    n1, n2 = rng.choice(LAYERS)
    u = rng.random()
    few = [rng.randrange(Lp) for _ in range(2)]
    D = []
    for c, n in ((1, n1), (2, n2)):
        for _ in range(n):
            t = 0 if u < 0.45 else (rng.randrange(Lp) if u < 0.7 else rng.choice(few))
            D.append(crt3(c, t, Lp))
    if kind == 'layer + multiples of 3':
        k = rng.randint(0, max(0, rmax - len(D)))
        D += [3 * rng.randrange(Lp) for _ in range(k)]
    else:
        for p in rng.sample(big, rng.randint(1, len(big))):
            if len(D) + p - 1 <= rmax:
                D += singles(M, p, rng, 0 if rng.random() < 0.7 else 1)
        if kind == 'layer + singles, changed' and D:
            for _ in range(rng.randint(1, 2)):
                w = rng.random()
                i = rng.randrange(len(D))
                if w < 0.3 and len(D) > 1:
                    D.pop(i)
                elif w < 0.6 and len(D) < rmax:
                    D.append(D[i])
                elif w < 0.8:
                    D[i] = (D[i] + 3 * rng.randrange(Lp)) % L
                elif len(D) < rmax:
                    D.append(rng.randrange(L))
    if not D:
        D = [3 * rng.randrange(Lp)]
    return kind, D[:rmax]

def family(ps):
    L = 1
    for p in ps:
        L *= p
    D = []
    for p in ps:
        for j in range(1, p):
            D.append(next(x for x in range(L) if x % p == j and all(x % q == 0 for q in ps if q != p)))
    return L, D

def float_values(L, D, eps):
    # the definition with floating-point roots of unity (a different instrument); returns the set of integer values
    vals = set()
    for d in divisors(L):
        z = cmath.exp(2j * cmath.pi / d)
        q = sum(e * z ** (b % d) for e, b in zip(eps, D))
        if abs(q.imag) < 1e-7 and abs(q.real - round(q.real)) < 1e-7:
            vals.add(-round(q.real))
    return vals

def main():
    mode = sys.argv[1]
    t0 = time.time()
    if mode == 'selfcheck':
        named = [(3, [1, 2], F(1), F(1, 2)), (15, [1, 2, 3, 9], None, F(5, 8)), (15, [1, 2, 3, 7, 9, 11], None, F(1, 32)),
                 (3, [], F(1), F(0)), (15, [7], F(1), F(0))]
        for ps, val in (([3, 5], F(5, 8)), ([3, 7], F(17, 32)), ([3, 5, 7], F(337, 512)), ([3, 5, 11], F(5137, 8192)), ([3, 11], None), ([5, 7], None)):
            L, D = family(ps)
            named.append((L, D, None, val))
        for L, D, ks, ko in named:
            M = Mod(L)
            st = Stats(M)
            K, Ks = st.add(np.array([D], dtype=np.int64).reshape(1, len(D)), 'named')
            two = 2 ** len(D)
            print(f"named: L={L} D={D} r={len(D)}: (K_same, K_other) = ({F(int(Ks[0]), two)}, {F(int(K[0]), two)})"
                  f"  expected K_other {ko}: {'OK' if ko is None or ko == F(int(K[0]), two) else 'DIFFERENT'}"
                  f"{'' if ks is None else '; expected K_same ' + str(ks) + (': OK' if ks == F(int(Ks[0]), two) else ': DIFFERENT')}; U(L')={M.U}; failures {st.fail}")
        # against floating-point roots of unity
        rng = random.Random(12345)
        ncmp = 0
        for L in (15, 21, 33, 35, 105, 165, 195, 1155):
            M = Mod(L)
            for _ in range(40 if L < 1000 else 12):
                kind, D = gen(M, rng, 9 if L < 1000 else 7)
                r = len(D)
                K, Ks, Nd, Pn, Pe, acc = analyse(M, np.array([D], dtype=np.int64).reshape(1, r))
                ko = ks = 0
                for bits in range(2 ** r):
                    # the signing with index `bits` in analyse: element i has sign - iff bit i of the index is set
                    eps = [(-1 if (bits >> i) & 1 else 1) for i in range(r)]
                    V = float_values(L, D, eps)
                    ko += sum(1 for v in V if (v - r) % 2)
                    ks += sum(1 for v in V if (v - r) % 2 == 0)
                assert ko == int(K[0]) and ks == int(Ks[0]), (L, D, ko, int(K[0]), ks, int(Ks[0]))
                ncmp += 1
        print(f"exact remainders against floating-point roots: {ncmp} decorations, the same (K_same, K_other) in all")
        # a planted failure: an (S11) decoration tested as if it had t_3 = 3/8 must exceed 3/8 + (3/2)(X-1)
        M = Mod(15)
        print("planted: {1,2,3,9} on Z_15 has K_other 5/8 >", F(3, 8) + M.tail, "=", float(F(3, 8) + M.tail), ":", F(5, 8) > F(3, 8) + M.tail)
        class Wrong(Stats):
            pass
        M2 = Mod(15)
        M2.tail = F(1, 16)   # a wrong, too small tail: the checker must report failures
        st = Stats(M2)
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            st.add(np.array(list(itertools.combinations_with_replacement(range(15), 4)), dtype=np.int64), 'planted')
        print(f"planted wrong tail 1/16 on Z_15, 4 elements: the checker reports {st.fail} failing decorations (must be > 0)")
        return
    if mode == 'exh':
        L, kmax = int(sys.argv[2]), int(sys.argv[3])
        limit = float(sys.argv[4]) if len(sys.argv) > 4 else 540.0
        M = Mod(L)
        st = Stats(M)
        maxphi = max(T.shape[1] for T in M.tab.values())
        for k in range(0, kmax + 1):
            before = st.total
            if k == 0:
                st.add(np.zeros((1, 0), dtype=np.int64))
            else:
                bs = max(1, min(20000, 3_000_000 // (2 ** k * maxphi)))
                it = itertools.combinations_with_replacement(range(L), k)
                while True:
                    chunk = list(itertools.islice(it, bs))
                    if not chunk:
                        break
                    st.add(np.array(chunk, dtype=np.int64))
                    if time.time() - t0 > limit:
                        print(f"TIME LIMIT inside size {k}: size {k} is INCOMPLETE ({st.total - before} of {comb(L + k - 1, k)})")
                        st.report(f"exhaustive (incomplete at size {k})")
                        return
            print(f"L={L} size {k}: {st.total - before} multisets (expected {comb(L + k - 1, k)}), failures so far {st.fail}, {time.time() - t0:.0f} s", flush=True)
        st.report(f"exhaustive, every multiset of 0..{kmax} elements")
        return
    if mode == 'rand':
        L, rmax, limit, seed = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
        M = Mod(L)
        st = Stats(M)
        rng = random.Random(seed)
        seen = set()
        while time.time() - t0 < limit:
            kind, D = gen(M, rng, rmax)
            key = tuple(sorted(D))
            if key in seen:
                continue
            seen.add(key)
            st.add(np.array([D], dtype=np.int64).reshape(1, len(D)), kind)
        st.report(f"random, seed {seed}, {limit:.0f} s, at most {rmax} elements, different multisets only")
        return


# find_acc.py: the decorations of the random run on Z_165 (seed 2) in which the accounting is a strict inequality:
# print them with, for each signing that causes it, the divisors at which the same value is new.
def main3():
    L, rmax, limit, seed, want = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    M = Mod(L)
    rng = random.Random(seed)
    seen = set()
    t0 = time.time()
    found = 0
    n = 0
    while time.time() - t0 < limit and found < want:
        kind, D = gen(M, rng, rmax)
        key = tuple(sorted(D))
        if key in seen:
            continue
        seen.add(key)
        n += 1
        r = len(D)
        K, Ks, Nd, Pn, Pe, acc = analyse(M, np.array([D], dtype=np.int64).reshape(1, r))
        if int(K[0]) != int(acc[0]):
            found += 1
            print(f"decoration number {n}, kind {kind}: D={sorted(D)} r={r} K_other={F(int(K[0]), 2**r)} sum N_d={F(int(acc[0]), 2**r)}; "
                  f"N_d: {dict((d, str(F(int(Nd[d][0]), 2**r))) for d in M.divs[1:] if Nd[d][0])}", flush=True)
            # one signing, by the definition with exact remainders, one at a time
            shown = 0
            for bits in range(2 ** r):
                eps = [(-1 if (bits >> i) & 1 else 1) for i in range(r)]
                vals = {}
                for d in M.divs:
                    T = M.tab[d]
                    rem = sum(e * T[b % d].astype(np.int64) for e, b in zip(eps, D)) if r else np.zeros(T.shape[1], dtype=np.int64)
                    if not rem[1:].any():
                        vals[d] = -int(rem[0])
                newo = [d for d in M.divs[1:] if d in vals and (vals[d] - r) % 2 and all(vals.get(d // p) != vals[d] for p in M.pf[d])]
                if len(set(vals[d] for d in newo)) < len(newo):
                    print(f"   signing {eps}: values by divisor {vals}; new and of the other parity at {newo}", flush=True)
                    shown += 1
                    if shown == 2:
                        break
    print(f"looked at {n} decorations in {time.time() - t0:.0f} s; found {found}")
main3()
