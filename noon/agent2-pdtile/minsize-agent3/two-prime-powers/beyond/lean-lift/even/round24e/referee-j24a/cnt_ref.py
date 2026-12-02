# cnt_ref.py -- the referee's own counter of bad signings, from the definition.
# A signing eps of B on Z_n is bad at d (d | n) if  sum_b eps_b zeta^b = 0  for the primitive d-th roots zeta.
# Criterion used (integers only; NOT the author's reduction by cyclotomic polynomials of prime powers):
#   P(x) = sum_b eps_b x^(b mod d) vanishes at the primitive d-th roots
#   <=>  P(x) * prod_{p | d} (1 - x^(d/p)) = 0  in Z[x]/(x^d - 1),
# because prod_p (1 - x^(d/p)) vanishes at exactly the d-th roots that are not primitive and x^d - 1 has no double root.
# So each element b gives the sparse integer vector  sum_{S subset of primes of d} (-1)^|S| e_{(b + sum_{p in S} d/p) mod d},
# and a signing is bad at d iff the signed sum of the 24 vectors is the zero vector.  All 2^24 signings: two halves of
# twelve elements; the 4096 x 4096 table of signings is marked divisor by divisor; no array of the size of the modulus.
import sys, re, itertools
import numpy as np

EVEN = "/home/agent3/lean/lift-check/even/"

def flat(path):
    return " ".join(open(path, encoding="utf-8").read().split())

def factor(n):
    f, p = [], 2
    while p * p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0:
                n //= p; a += 1
            f.append((p, a))
        p += 1
    if n > 1:
        f.append((n, 1))
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n):
        ds = [d * p**k for d in ds for k in range(a + 1)]
    return sorted(ds)

def first_split(B, n):
    """sizes of the classes of B modulo 3^j for the least j (3^j | n) at which B meets more than one class;
    (len(B),) with level None if no power of 3 dividing n parts B."""
    v, m = 0, n
    while m % 3 == 0:
        m //= 3; v += 1
    for j in range(1, v + 1):
        cls = {}
        for b in B:
            cls[b % 3**j] = cls.get(b % 3**j, 0) + 1
        if len(cls) > 1:
            return tuple(sorted(cls.values(), reverse=True)), j
    return (len(B),), None

def vecs(B, d):
    primes = [p for p, _ in factor(d)]
    shifts = [(0, 1)]
    for p in primes:
        shifts = shifts + [((s + d // p) % d, -c) for s, c in shifts]
    pos, rows = {}, []
    for b in B:
        r = {}
        for s, c in shifts:
            k = (b + s) % d
            r[k] = r.get(k, 0) + c
        rows.append(r)
        for k in r:
            pos.setdefault(k, len(pos))
    M = np.zeros((len(B), len(pos)), dtype=np.int16)
    for i, r in enumerate(rows):
        for k, c in r.items():
            M[i, pos[k]] = c
    return M

def half_sums(M):
    U = np.zeros((1, M.shape[1]), dtype=np.int16)
    for i in range(M.shape[0]):
        U = np.concatenate([U - M[i], U + M[i]], axis=0)     # bit i of the row index: sign of element i
    return U

def count(B, n):
    """returns (number of bad signings, {d: number bad at d})"""
    B = list(B)
    h = len(B) // 2
    L, R = B[:h], B[h:]
    bad = np.zeros((1 << h, 1 << (len(B) - h)), dtype=bool)
    per = {}
    for d in divisors(n):
        M = vecs(B, d)
        U = half_sums(M[:h]); V = half_sums(M[h:])
        both = np.concatenate([U, -V], axis=0)
        _, inv = np.unique(both, axis=0, return_inverse=True)
        inv = inv.ravel()
        lu, lv = inv[: U.shape[0]], inv[U.shape[0]:]
        eq = lu[:, None] == lv[None, :]
        per[d] = int(eq.sum())
        bad |= eq
    return int(bad.sum()), per

# ---------- self-test against long division by the cyclotomic polynomial, signing by signing ----------
def cyclo(d, memo={}):
    if d in memo:
        return memo[d]
    num = [0] * (d + 1); num[0] = -1; num[d] = 1          # x^d - 1, coefficients from the constant term up
    for e in divisors(d):
        if e < d:
            den = cyclo(e)
            q = [0] * (len(num) - len(den) + 1)
            num = num[:]
            for i in range(len(q) - 1, -1, -1):
                c = num[i + len(den) - 1]                  # den is monic
                q[i] = c
                for j, a in enumerate(den):
                    num[i + j] -= c * a
            assert not any(num)
            num = q
    memo[d] = num
    return num

def bad_by_division(B, eps, n):
    for d in divisors(n):
        P = [0] * d
        for b, e in zip(B, eps):
            P[b % d] += e
        phi = cyclo(d); k = len(phi) - 1
        for i in range(d - 1, k - 1, -1):
            c = P[i]
            if c:
                for j, a in enumerate(phi):
                    P[i - k + j] -= c * a
        if not any(P[:k]) and not any(P[k:]):
            return True
    return False

def selftest():
    import random
    rnd = random.Random(20261202)
    done = met = 0
    for n in [1, 3, 5, 9, 15, 21, 27, 35, 45, 63, 75, 105, 135, 225, 315, 385, 1155]:
        for m in ([6, 7, 8] if n <= 315 else [6]):
            for trial in range(2):
                ps = [p for p, _ in factor(n)]
                B = []
                while len(B) < m:                           # elements with many vanishing sums: steps of n/p
                    b = rnd.randrange(n)
                    B.append(b)
                    if ps and len(B) < m and rnd.random() < 0.7:
                        p = rnd.choice(ps)
                        B.append((b + rnd.randrange(1, p) * (n // p)) % n)
                    if len(B) < m and rnd.random() < 0.3:
                        B.append(b)
                B = B[:m]
                tot, per = count(B, n)
                direct = sum(bad_by_division(B, eps, n) for eps in itertools.product((1, -1), repeat=m))
                assert tot == direct, (n, B, tot, direct)
                done += 1; met += tot
    print(f"selftest: {done} multisets of 6 to 8 elements on 17 moduli from 1 to 1155: the counter and long division by Phi_d "
          f"agree on every one; bad signings met in all: {met}")

# ---------- the multisets of the final texts ----------
def cases():
    out = []
    t24 = flat(EVEN + "round24e/t24/result.final.md")
    for m in re.finditer(r"Z_(\d+), first split \(([\d,]+)\): (\d+) bad signings", t24):
        tail = t24[m.end(): m.end() + 600]
        mm = re.search(r"pairs at \[([\d, ]+)\]", tail)
        nxt = re.search(r"Z_\d+, first split", tail)
        if mm and (nxt is None or mm.start() < nxt.start()):
            out.append(("T24 part 3", int(m.group(1)), tuple(int(x) for x in m.group(2).split(",")), int(m.group(3)),
                        [int(x) for x in mm.group(1).split(",")]))
    for name, pat, split in [
        ("R1086", r"the twelve pairs at \[([\d, ]+)\] on Z_(\d+) \(each element twice\) have \*\*(\d+) =", (10, 8, 6)),
        ("R1266", r"The twelve pairs at \[([\d, ]+)\] on Z_(\d+) = Z_\(3\^5·5\^2·7·11\) \(each element twice\) have \*\*\d+\*\* bad signings outside F_0 \((\d+) in all\)", (12, 6, 6)),
    ]:
        t = flat(EVEN + f"round24e/{name.lower()}/result.final.md")
        ms = list(re.finditer(pat, t))
        assert len(ms) == 1, (name, len(ms))
        m = ms[0]
        out.append((name, int(m.group(2)), split, int(m.group(3)), [int(x) for x in m.group(1).split(",")]))
    t = flat(EVEN + "round24e/r888/result.final.md")
    ms = list(re.finditer(r"The twelve pairs on Z_(\d+) = Z_\(81·25·7\) at \*\*\[([\d, ]+)\]\*\* \(each element twice; \"D0\"\) have \*\*(\d+) bad signings\*\*", t))
    assert len(ms) == 1
    m = ms[0]
    out.append(("R888", int(m.group(1)), (8, 8, 8), int(m.group(3)), [int(x) for x in m.group(2).split(",")]))
    return out

if __name__ == "__main__":
    if sys.argv[1] == "selftest":
        selftest()
    else:
        rownum = {}
        for ln in open(sys.argv[2], encoding="utf-8"):       # a file "a,b,c number" written by sums_ref.py from the final texts
            k, v = ln.split()
            rownum[tuple(int(x) for x in k.split(","))] = int(v)
        want = sys.argv[3:]                                  # optional: only these first splits, as "18,4,2"
        diff = n_done = 0
        for src, n, split, said, lst in cases():
            if want and ",".join(map(str, split)) not in want:
                continue
            B = sorted(lst * 2 if len(lst) == 12 else lst)
            assert len(B) == 24, (src, len(B))
            fs, lev = first_split(B, n)
            tot, per = count(B, n)
            outside = tot - per[1]
            ok = fs == split and tot == said and outside <= rownum[split]
            diff += not ok; n_done += 1
            print(f"{src}: Z_{n} ({len(per)} divisors), first split by my definition {fs} at level {lev} (the text: {split}); "
                  f"bad {tot} (the text: {said}); sum 0: {per[1]}; outside: {outside}; the row's number {rownum[split]}; "
                  f"{'agrees, at most the row number' if ok else 'DIFFERS'}", flush=True)
        print(f"counted: {n_done}; differences or counts above the row's number: {diff}")
