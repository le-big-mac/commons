# Copy of referee u22b (item 7): the list (14,2,2,2,2).  Built multisets and their neighbours, counted exactly with the
# referee's counter uc.py; ASSERTS, for every multiset whose list at 5 is (14,2,2,2,2), the classification written in the
# report of this copy (see the function check).
import sys, random, time
sys.path.insert(0, "/home/agent3/lean/lift-check/even/round24b/referee-u22b")
import uc
from b14 import build

def primes(d): return tuple(sorted(uc.factor(d)))
def v5(d):
    k = 0
    while d % 5 == 0: d //= 5; k += 1
    return k

STAT = dict(multisets=0, list14=0, exc_pos=0, maxexc=0, tpp_max=0, kinds={}, tpp_multisets=0, hi_sig={}, tpp_sig={})

def check(A, n, s):
    """assertions for a multiset with the list (14,2,2,2,2) at level i"""
    i = s["level5"]; m = len(A)
    k17 = k1311 = kbeta = 0; tpp = 0
    for x, (ds, mins) in s["info"].items():
        sig = abs(uc.sum_of(x, m))
        p5 = [d for d in ds if primes(d) == (5,)]
        is_tpp = (5 ** i not in ds) and any(v5(d) == i for d in ds)
        if is_tpp:
            tpp += 2
            # no signing of Fact T'' has two minimal divisors; its sum and its one minimal divisor
            assert len(mins) == 1, ("T'' signing in Exc", A, n, x, ds, mins)
            assert sig in (4, 6, 14), ("T'' sum", A, n, x, sig)
            assert primes(mins[0]) in ((5, 7), (5, 7, 11)) and v5(mins[0]) == i, ("T'' minimal divisor", A, n, x, mins)
            STAT["tpp_sig"][(primes(mins[0]), sig)] = STAT["tpp_sig"].get((primes(mins[0]), sig), 0) + 2
        if not p5 and any(v5(d) > i for d in ds):
            assert sig in (2, 6, 12), ("higher level, sum", A, n, x, sig, ds)
            STAT["hi_sig"][sig] = STAT["hi_sig"].get(sig, 0) + 2
        assert len(mins) <= 2, ("three minimal divisors", A, n, x, mins)
        if len(mins) == 2:
            if p5:
                assert sig == 10 and mins[0] == min(p5) and primes(mins[1]) == (7, 17), ("Exc at a power of 5", A, n, x, mins, sig)
                k17 += 2
            else:
                e = [d for d in mins if d % 5 == 0]; g = [d for d in mins if d % 5]
                assert len(e) == 1 and len(g) == 1, ("Exc outside P5: not one divisor with 5 and one without", A, n, x, mins)
                e = e[0]; g = g[0]
                assert v5(e) > i, ("Exc outside P5 with 5^i", A, n, x, mins)
                if primes(e) == (5, 7):
                    assert primes(g) == (11, 13) and sig == 2, ("Exc, e = 5^k 7^j", A, n, x, mins, sig)
                    k1311 += 2
                else:
                    assert primes(e) == (5, 11) and primes(g) == (7, 13) and sig == 6, ("Exc, new kind", A, n, x, mins, sig)
                    kbeta += 2
    assert tpp <= 64
    assert k17 <= 2 and k1311 <= 2 and kbeta <= 8, (A, n, k17, k1311, kbeta)
    assert kbeta == 0 or (k17 == 0 and k1311 == 0), ("beta beside another kind", A, n, k17, k1311, kbeta)
    assert s["exc"] == k17 + k1311 + kbeta and s["exc"] <= 8
    STAT["tpp_max"] = max(STAT["tpp_max"], tpp); STAT["tpp_multisets"] += (tpp > 0)
    key = (k17, k1311, kbeta)
    STAT["kinds"][key] = STAT["kinds"].get(key, 0) + 1

def run(table, mods, name=None):
    A, n = build(table, mods)
    s = uc.summary(A, n)
    STAT["multisets"] += 1
    if s["list5"] == (14, 2, 2, 2, 2):
        STAT["list14"] += 1
        check(A, n, s)
        STAT["exc_pos"] += (s["exc"] > 0); STAT["maxexc"] = max(STAT["maxexc"], s["exc"])
    if name:
        print(name, "| A =", sorted(A), "on Z_%d" % n, "| list at 5:", s["list5"], "| |N'| =", s["nprime"], "|Exc| =", s["exc"],
              "|A(A)| =", s["aA"], "P5 =", s["p5"], "| pairs (minimal divisors, |sum|): signings =", sorted(s["pairs"].items()), "| largest |M| =", s["maxmin"], flush=True)
    return s

def T(*cols): return [list(r) for r in zip(*cols)]

def bases():
    out = {}
    S = [0, 1, 2, 3]; Tt = list(range(4, 14)); a = [14, 16, 18, 20]; b = [15, 17, 19, 21]
    def five25():
        m = [0] * 22
        for k, s in enumerate(S): m[s] = 5 * (k + 1)
        for r in range(4): m[a[r]] = m[b[r]] = r + 1
        return m
    def eleven():
        m = [0] * 22
        for j, t in enumerate(Tt): m[t] = j + 1
        return m
    # design 1: 13 = (6,3,3,1^10)
    m13 = [0] * 22; m7 = [0] * 22
    for s in S: m13[s] = 1
    m13[a[2]] = m13[a[3]] = 1
    m13[a[0]] = m13[b[0]] = m13[Tt[0]] = 2; m13[a[1]] = m13[b[1]] = m13[Tt[1]] = 3
    for j in range(2, 10): m13[Tt[j]] = j + 2
    m13[b[2]] = 12; m13[b[3]] = 0
    for k, s in enumerate(S): m7[s] = k + 1
    m7[a[2]] = 5; m7[a[3]] = 6
    out["beta 1: 13 as (6,3,3,1^10)"] = (T(five25(), m7, eleven(), m13), [25, 7, 11, 13])
    # design 2: 13 = (10,1^12), the class of ten = S, Q3, Q4, a1, a2
    m13 = [0] * 22; m7 = [0] * 22
    for x in S + [a[0], a[1], a[2], b[2], a[3], b[3]]: m13[x] = 1
    for j in range(10): m13[Tt[j]] = j + 2
    m13[b[0]] = 12; m13[b[1]] = 0
    m7[a[2]] = m7[b[2]] = m7[S[0]] = 1; m7[a[3]] = m7[b[3]] = m7[S[1]] = 2; m7[S[2]] = 3; m7[S[3]] = 4; m7[a[0]] = 5; m7[a[1]] = 6
    out["beta 2: 13 as (10,1^12)"] = (T(five25(), m7, eleven(), m13), [25, 7, 11, 13])
    # design 3: 13 = (8,3,1^11): the class of eight = S and a half of each Q, the class of three = the other halves of Q1..Q3
    m13 = [0] * 22; m7 = [0] * 22
    for x in S + a: m13[x] = 1
    for x in b[:3]: m13[x] = 2
    for j in range(10): m13[Tt[j]] = j + 3
    m13[b[3]] = 0
    m7[a[0]] = m7[a[1]] = m7[a[2]] = 1
    for k, s in enumerate(S): m7[s] = k + 2
    m7[a[3]] = 6
    out["beta 3: 13 as (8,3,1^11)"] = (T(five25(), m7, eleven(), m13), [25, 7, 11, 13])
    # kinds 17 and 13.11 together: D = (6,5,1,1,1) at level 2 of 5
    S3 = [0, 1, 2]; T6 = [3, 4, 5, 6, 7, 8]; P = [9, 10, 11]; Mi = [12, 13]
    m25 = [0] * 22; m7 = [0] * 22; m13 = [0] * 22; m11 = [0] * 22; m17 = [0] * 22
    for x in P + Mi: m25[x] = 5
    for k, s in enumerate(S3): m25[s] = 10 + 5 * k
    for r in range(4): m25[a[r]] = m25[b[r]] = r + 1
    for k, t in enumerate(T6): m7[t] = k + 1
    twelve = T6 + Mi + b; ten = S3 + P + a
    for k, x in enumerate(twelve): m13[x] = k + 1
    for k, x in enumerate(ten): m11[x] = k + 1
    K = [x for x in range(22) if x not in T6]
    for k, x in enumerate(K): m17[x] = k + 1
    out["kinds 17 and 13.11 together: D as (6,5,1,1,1)"] = (T(m25, m7, m11, m13, m17), [25, 7, 11, 13, 17])
    # Fact T'' kinds
    D = list(range(14)); Q = [[14, 15], [16, 17], [18, 19], [20, 21]]
    m5 = [0] * 14 + [1, 1, 2, 2, 3, 3, 4, 4]
    m7 = [1, 1, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6] + [0] * 8
    out["T'' of kind 7, the classes of two with equal signs"] = (T(m5, m7), [5, 7])
    m11 = [1, 2, 3, 4, 5, 6, 7, 8, 0, 0, 0, 0, 0, 0] + [9, 10] * 4
    m7 = [0] * 8 + [1, 2, 3, 4, 5, 6] + [0] * 8
    out["T'' of kind 11, s = -2v"] = (T(m5, m7, m11), [5, 7, 11])
    m11 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 0, 0, 0, 0] + [0, 10] * 4
    m7 = [0] * 9 + [1, 2, 3, 4, 5] + [6, 0] * 4
    out["T'' of kind 11, s = 0"] = (T(m5, m7, m11), [5, 7, 11])
    m11 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 0, 0, 0, 0] + [0, 0] * 4
    m7 = [0] * 10 + [1, 2, 3, 4] + [5, 6] * 4
    out["T'' of kind 11, s = 2v"] = (T(m5, m7, m11), [5, 7, 11])
    return out

if __name__ == "__main__":
    mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3])
    rnd = random.Random(seed); t0 = time.time()
    B = bases()
    if mode == "bases":
        for name, (tab, mods) in B.items():
            run(tab, mods, name)
    else:
        names = [k for k in B if mode in k]
        best = 0
        while time.time() - t0 < secs:
            name = rnd.choice(names); tab, mods = B[name]
            tab = [r[:] for r in tab]
            for _ in range(rnd.choice([1, 1, 2, 2, 3])):
                j = rnd.randrange(22); c = rnd.randrange(len(mods))
                if mods[c] == 25 and rnd.random() < 0.7:
                    tab[j][c] = tab[j][c] % 5 + 5 * rnd.randrange(5)      # keep the list at 5
                else:
                    tab[j][c] = rnd.randrange(mods[c])
                if rnd.random() < 0.3:                                   # copy another element's residue
                    j2 = rnd.randrange(22); tab[j][c] = tab[j2][c] if mods[c] != 25 else tab[j][c]
            s = run(tab, mods)
            if s["list5"] == (14, 2, 2, 2, 2) and s["exc"] > best:
                best = s["exc"]
                A, n = build(tab, mods)
                print("  new largest |Exc| =", best, "from", name, ": A =", sorted(A), "on Z_%d" % n, sorted(s["pairs"].items()), flush=True)
    print("MODE", mode, "seed", seed, ": multisets", STAT["multisets"], "; with the list (14,2,2,2,2):", STAT["list14"], "; of them with Exc not empty:", STAT["exc_pos"],
          "; largest |Exc|:", STAT["maxexc"], "; multisets with a signing of Fact T'':", STAT["tpp_multisets"], "; largest number of them:", STAT["tpp_max"])
    print("  multisets by (kind 17, kind 13.11, kind beta) numbers of signings:", sorted(STAT["kinds"].items()))
    print("  signings of Fact T'' by (primes of the minimal divisor, |sum|):", sorted(STAT["tpp_sig"].items()))
    print("  signings bad at a higher level of 5 and at no power of 5, by |sum|:", sorted(STAT["hi_sig"].items()))
    print("  no assertion failed; %.0f s" % (time.time() - t0))
