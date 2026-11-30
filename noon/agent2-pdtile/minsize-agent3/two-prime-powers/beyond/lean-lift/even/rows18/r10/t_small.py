r"""R10: two small statements against exact counts (lib18.bad_at, from the definition).
 o10 SEED SECONDS: Statement O10+ : a multiset C of ten elements with split level j has at most 38 signings outside sum 0 that are
     bad at some d with 3^j | d; by the 3-split at most the number of the row (ASSERTED for every multiset).
 e14 SEED SECONDS: Fact E14: a signing of fourteen elements, not of sum 0, bad at some e prime to 15, has fourteen equal signs
     (ASSERTED; moduli 7, 49, 77, 91, 11, 13, 143, 1001, 539, 343)."""
import sys, time, numpy as np
from collections import Counter, defaultdict
import lib18, an
from t_row import ostar, OROW, crt
def run_o10(seed, secs):
    rng = np.random.default_rng(seed); t0 = time.time(); met = defaultdict(int); cnt = Counter(); mods = [27, 81, 243, 45, 135, 405, 63, 189, 315, 945, 99, 117]
    named = [(45, [2, 9, 15, 18, 20, 21, 22, 31, 33, 39])]
    def one(C, n):
        o, sp = ostar(C, n); assert o <= OROW[sp] <= 38, (C, n, o, sp); met[sp] = max(met[sp], o); cnt[sp] += 1
    for n, C in named: one(C, n)
    while time.time() - t0 < secs:
        n = int(rng.choice(mods)); u = rng.random(); p3 = 1
        while n % (p3 * 3) == 0: p3 *= 3
        m = n // p3
        if u < 0.3: r3 = [int(rng.integers(p3)) for _ in range(10)]
        elif u < 0.6:   # a 3-split drawn first, then deeper digits
            sp = list(rng.choice(np.array([[6, 2, 2], [7, 3, 0], [4, 3, 3], [5, 5, 0], [4, 4, 2], [5, 3, 2], [8, 1, 1], [6, 3, 1], [5, 4, 1], [8, 2, 0], [6, 4, 0]]), 1)[0])
            d1 = [t for t, k in enumerate(sp) for _ in range(k)]
            r3 = []
            for i in range(10):
                x = d1[i]; q = 3
                while q < p3:
                    v = rng.random()
                    x += q * (0 if v < 0.4 else (i // 2) % 3 if v < 0.8 else int(rng.integers(3))); q *= 3
                r3.append(x)
        else:           # pairs
            h = [int(rng.integers(p3)) for _ in range(5)]
            if rng.random() < 0.5: h = [0, 3, 6, 1, 2] if p3 >= 9 else h
            r3 = [h[i // 2] for i in range(10)]
        v = rng.random()
        if m == 1: rm = [0] * 10
        elif v < 0.3: rm = [0] * 10
        elif v < 0.6: rm = [int(rng.integers(m)) for _ in range(10)]
        else:
            h = [int(rng.integers(m)) for _ in range(5)]; rm = [h[i // 2] for i in range(10)]
        C = [crt([a, b], [p3, m]) for a, b in zip(r3, rm)] if m > 1 else r3
        one(C, n)
    print('Statement O10+: seed %d, %.0f seconds, %d multisets of ten elements on the moduli %s; asserted for each: at most the number of its row, and at most 38' % (seed, time.time() - t0, sum(cnt.values()), mods))
    print('   by 3-split (multisets; largest met; the row):', ', '.join('%s: %d; %d; %d' % (sp, cnt[sp], met[sp], OROW[sp]) for sp in sorted(cnt, reverse=True)))
def run_e14(seed, secs):
    rng = np.random.default_rng(seed); t0 = time.time(); cnt = Counter(); withc = Counter()
    mods = [7, 49, 77, 91, 11, 13, 143, 1001, 539, 343, 121, 169]
    def one(A, n):
        S = lib18.signs(14); bad = np.zeros(len(S), dtype=bool)
        for d in lib18.divisors(n):
            if d > 1: bad |= lib18.bad_at(A, d, S)
        sums = S.sum(axis=1, dtype=np.int64); out = bad & (sums != 0)
        assert not (out & (np.abs(sums) != 14)).any(), ('Fact E14', A, n)
        cnt[n] += 1; withc[n] += int(out.any())
    # every multiset of fourteen elements of Z_7, by its class sizes (the count depends on the sizes only)
    def parts(total, k, mx):
        if k == 0:
            if total == 0: yield []
            return
        for a in range(min(total, mx), -1, -1):
            for t in parts(total - a, k - 1, a): yield [a] + t
    for s in parts(14, 7, 14): one([t for t, k in enumerate(s) for _ in range(k)], 7)
    for s in parts(14, 11, 14): one([t for t, k in enumerate(s) for _ in range(k)], 11)
    for s in parts(14, 13, 14): one([t for t, k in enumerate(s) for _ in range(k)], 13)
    n_all = sum(cnt.values())
    while time.time() - t0 < secs:
        n = int(rng.choice(mods)); u = rng.random()
        fac = [q for q in (7, 49, 343, 11, 121, 13, 169) if n % q == 0 and (q in (7, 11, 13) and n % (q * q) or q in (49, 121, 169) and n % (q * (7 if q == 49 else 11 if q == 121 else 13)) or q == 343)]
        fac = [q for q in fac if all(not (q2 != q and q2 % q == 0) for q2 in fac)]
        res = []
        for q in fac:
            p = 7 if q % 7 == 0 else 11 if q % 11 == 0 else 13
            v = rng.random()
            if v < 0.25: r = [i % p for i in range(14)]                       # (2^7), or (2,2,2,1^8), (2,1^12)
            elif v < 0.5: r = [i % p + p * (i // p) for i in range(14)]        # two groups at the next level if p*p | q
            elif v < 0.75: r = [int(rng.integers(p)) for _ in range(14)]
            else: r = [int(rng.integers(q)) for _ in range(14)]
            if rng.random() < 0.5: r = list(rng.permutation(r))
            res.append([x % q for x in r])
        A = [crt([r[i] for r in res], fac) for i in range(14)]
        one(A, n)
    print('Fact E14: seed %d, %.0f seconds; all multisets of fourteen elements of Z_7, Z_11, Z_13 by class sizes (%d) and %d built multisets on %s; asserted for each: every signing outside sum 0 that is bad at some divisor > 1 has fourteen equal signs' % (seed, time.time() - t0, n_all, sum(cnt.values()) - n_all, mods))
    print('   multisets that have such a signing (fourteen equal signs bad), by modulus:', dict(sorted(withc.items())), ' multisets by modulus:', dict(sorted(cnt.items())))
if __name__ == '__main__':
    if sys.argv[1] in ('o10', 'e14'): (run_o10 if sys.argv[1] == 'o10' else run_e14)(int(sys.argv[2]), float(sys.argv[3]))
def run_fo(seed, secs):
    r""" fo SEED SECONDS: Fact O: r elements, r odd: no signing bad at a divisor prime to 15 for r <= 5; seven equal signs for r = 7;
    at most 6 for r = 9; at most 22 for r = 11 (ASSERTED; moduli prime to 15, so every divisor counts)."""
    rng = np.random.default_rng(seed); t0 = time.time(); met = defaultdict(int); cnt = Counter(); mods = [7, 49, 77, 11, 91, 13, 143, 1001, 539, 121]
    def one(U, n):
        r = len(U); S = lib18.signs(r); bad = np.zeros(len(S), dtype=bool)
        for d in lib18.divisors(n): bad |= lib18.bad_at(U, d, S)
        k = 2 * int(bad.sum())
        if r <= 5: assert k == 0, (U, n)
        if r == 7: assert not (bad & (np.abs(S.sum(axis=1, dtype=np.int64)) != 7)).any(), (U, n)
        if r == 9: assert k <= 6, (U, n, k)
        if r == 11: assert k <= 22, (U, n, k)
        met[r] = max(met[r], k); cnt[r] += 1
    one([t_row_crt([a, b], [7, 11]) for a, b in zip([0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6], range(11))], 77)   # (5,1^6) at 7 and (1^11) at 11
    one([0, 0, 0, 1, 2, 3, 4, 5, 6], 7)
    S7 = {3: [[3], [2, 1], [1, 1, 1]], 5: [[5], [1] * 5, [3, 1, 1], [2, 2, 1]], 7: [[1] * 7, [3, 1, 1, 1, 1], [2, 1, 1, 1, 1, 1], [7]],
          9: [[3, 1, 1, 1, 1, 1, 1], [2, 1, 1, 1, 1, 1, 1, 1], [1] * 7 + [2], [2, 2, 1, 1, 1, 1, 1], [9]],
          11: [[5, 1, 1, 1, 1, 1, 1], [3, 3, 1, 1, 1, 1, 1], [3, 1, 1, 1, 1, 1, 1, 2], [1] * 7 + [4], [1] * 7 + [2, 2], [4, 2, 1, 1, 1, 1, 1], [11]]}
    while time.time() - t0 < secs:
        r = int(rng.choice([3, 5, 7, 9, 11])); n = int(rng.choice(mods)); res = []; fac = []
        for p in (7, 11, 13):
            if n % p: continue
            q = p * p if n % (p * p) == 0 else p; fac.append(q); u = rng.random()
            if p == 7 and u < 0.6:
                s = S7[r][int(rng.integers(len(S7[r])))]; x = []
                for t, k in enumerate(s):
                    x += [t % 7 + (7 * (t // 7) if q == 49 else 0)] * k     # parts beyond the seventh: a second group if 49 | n, else doubled classes
                x = [v % q for v in x]
            elif u < 0.8: x = [i % p for i in range(r)]
            else: x = [int(rng.integers(q)) for _ in range(r)]
            if rng.random() < 0.5: x = [int(v) for v in rng.permutation(x)]
            res.append(x)
        one([t_row_crt([x[i] for x in res], fac) for i in range(r)], n)
    print('Fact O: seed %d, %.0f seconds, multisets of r elements on %s by r: %s; asserted: none bad for r = 3, 5; only seven equal signs for r = 7; at most 6 for r = 9; at most 22 for r = 11' % (seed, time.time() - t0, mods, dict(sorted(cnt.items()))))
    print('   largest number of signings bad at some divisor, by r:', dict(sorted(met.items())))
from t_row import crt as t_row_crt
if __name__ == '__main__' and sys.argv[1] == 'fo': run_fo(int(sys.argv[2]), float(sys.argv[3]))
