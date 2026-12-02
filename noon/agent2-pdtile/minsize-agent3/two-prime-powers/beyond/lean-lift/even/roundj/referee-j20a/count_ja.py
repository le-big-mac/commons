# Referee j20a: an exact counter of bad signings, written from the definition.
# A signing eps of B (elements of Z_n) is bad at d | n  iff  sum_b eps_b zeta^b = 0 for zeta a primitive d-th root of 1
# iff  the polynomial sum_b eps_b x^(b mod d) is divisible by the cyclotomic polynomial Phi_d  (Phi_d is the minimal
# polynomial of zeta over Q, monic with integer coefficients), iff sum_b eps_b r_b = 0, r_b = x^(b mod d) mod Phi_d,
# an integer vector of length phi(d).  Integers only (numpy int64, sizes asserted).  The two halves of ten elements
# are met: the signings (s, t) with S1[s] + S2[t] = 0 are found by a dictionary on the exact rows.
import sys, re, time, random, cmath
import numpy as np
EV = '/home/agent3/lean/lift-check/even/'

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def mobius(k):
    m = 1; p = 2
    while p * p <= k:
        if k % p == 0:
            k //= p
            if k % p == 0:
                return 0
            m = -m
        p += 1
    if k > 1:
        m = -m
    return m

def cyclotomic(d):
    """Phi_d = prod_{e | d} (x^e - 1)^{mu(d/e)}, by exact integer shifts and exact divisions; low degree first."""
    num = [e for e in divisors(d) if mobius(d // e) == 1]
    den = [e for e in divisors(d) if mobius(d // e) == -1]
    deg = sum(num)
    p = np.zeros(deg + 1, dtype=np.int64); p[0] = 1
    cur = 0
    for e in num:      # multiply by (x^e - 1)
        q = np.zeros(deg + 1, dtype=np.int64)
        q[e:cur + e + 1] = p[:cur + 1]
        q[:cur + 1] -= p[:cur + 1]
        p = q; cur += e
    for e in den:      # exact division by (x^e - 1):  p[i] = q[i-e] - q[i]  =>  q[i] = q[i-e] - p[i]
        q = np.zeros(deg + 1, dtype=np.int64)
        for start in range(0, cur - e + 1, e):
            blk = slice(start, min(start + e, cur - e + 1))
            L = blk.stop - blk.start
            if start == 0:
                q[blk] = -p[blk]
            else:
                q[blk] = q[start - e:start - e + L] - p[blk]
        # the remainder must be 0: check the top e coefficients
        top = np.zeros(deg + 1, dtype=np.int64)
        top[e:cur + 1] = q[:cur - e + 1]
        top[:cur - e + 1] -= q[:cur - e + 1]
        assert np.array_equal(top[:cur + 1], p[:cur + 1]), ('division not exact', d, e)
        p = q; cur -= e
    phi = p[:cur + 1].copy()
    assert phi[cur] == 1
    return phi

def residues(d, exps):
    """x^k mod Phi_d for the k in exps (k < d), as integer vectors of length phi(d)."""
    phi = cyclotomic(d)
    m = len(phi) - 1
    low = phi[:m]
    need = set(exps)
    out = {}
    v = np.zeros(m, dtype=np.int64) if m > 0 else np.zeros(0, dtype=np.int64)
    if m == 0:
        raise ValueError
    v[0] = 1
    top = max(need)
    for k in range(0, top + 1):
        if k in need:
            out[k] = v.copy()
        if k == top:
            break
        lead = v[m - 1]
        w = np.empty(m, dtype=np.int64)
        w[1:] = v[:m - 1]; w[0] = 0
        if lead != 0:
            w -= lead * low
        v = w
        assert np.abs(v).max() < 2 ** 40
    return out, m

def signs(k):
    idx = np.arange(1 << k, dtype=np.int64)
    return np.array([1 - 2 * ((idx >> t) & 1) for t in range(k)], dtype=np.int64).T   # (2^k, k)

def count_bad(B, n, verbose=False):
    m = len(B)
    h = m // 2
    S_a = signs(h); S_b = signs(m - h)
    bad = np.zeros((1 << h, 1 << (m - h)), dtype=bool)
    per_d = {}
    for d in divisors(n):
        if d == 1:
            # zeta = 1: the signs add up to 0
            R = np.ones((m, 1), dtype=np.int64)
        else:
            res, deg = residues(d, [b % d for b in B])
            R = np.array([res[b % d] for b in B], dtype=np.int64)
        H1 = S_a @ R[:h]
        H2 = -(S_b @ R[h:])
        assert max(np.abs(H1).max(), np.abs(H2).max()) < 2 ** 31
        H1 = np.ascontiguousarray(H1.astype(np.int32)); H2 = np.ascontiguousarray(H2.astype(np.int32))
        table = {}
        for i in range(H1.shape[0]):
            table.setdefault(H1[i].tobytes(), []).append(i)
        cnt = 0
        for j in range(H2.shape[0]):
            L = table.get(H2[j].tobytes())
            if L:
                bad[L, j] = True
                cnt += len(L)
        per_d[d] = cnt
        if verbose:
            print('      d = %d: bad at d: %d' % (d, cnt), flush=True)
    total = int(bad.sum())
    return total, per_d, bad

def first_split(B, n):
    j = 1
    while n % (3 ** j) == 0:
        q = 3 ** j
        cl = {}
        for b in B:
            cl[b % q] = cl.get(b % q, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True)), j
        j += 1
    return (len(B),), None

def selftest():
    # against the definition in floating point: |sum eps_b zeta^b| < 1e-9 at zeta = exp(2 pi i / d), every d | n
    # (vanishing at one primitive d-th root is vanishing at all of them); and Phi_d against known small cases
    assert list(cyclotomic(1)) == [-1, 1] and list(cyclotomic(3)) == [1, 1, 1] and list(cyclotomic(9)) == [1, 0, 0, 1, 0, 0, 1]
    assert list(cyclotomic(15)) == [1, -1, 0, 1, -1, 1, 0, -1, 1]
    c105 = cyclotomic(105); assert len(c105) == 49 and c105[7] == -2 and c105[41] == -2
    rng = random.Random(7)
    ntest = 0; nbad = 0
    for n in (9, 15, 21, 27, 45, 63, 75, 105, 135, 315, 35, 25, 49, 189, 225):
        for rep in range(4):
            m = rng.choice((6, 7, 8, 9, 10))
            if rep % 2 == 0:   # pairs and structure, to have many bad signings
                base = [rng.randrange(n) for _ in range(m // 2)]
                B = (base + base + [rng.randrange(n)])[:m]
            else:
                B = [rng.randrange(n) for _ in range(m)]
            total, per_d, bad = count_bad(B, n)
            h = m // 2
            cnt = 0
            for s in range(1 << m):
                eps = [1 - 2 * ((s >> t) & 1) for t in range(m)]
                isbad = False
                for d in divisors(n):
                    z = cmath.exp(2j * cmath.pi / d)
                    val = sum(e * z ** (b % d) for e, b in zip(eps, B))
                    if abs(val) < 1e-9:
                        isbad = True
                        break
                # my counter's index: first half bits s_low, second half bits s_high
                i = s & ((1 << h) - 1); j = s >> h
                assert bool(bad[i, j]) == isbad, (n, B, s)
                cnt += isbad
            assert cnt == total
            ntest += 1; nbad += total
    print('self-test: %d multisets of 6 to 10 elements on 15 moduli, every signing, every divisor: the exact counter agrees signing by signing with the definition in floating point (%d bad signings in all)' % (ntest, nbad))

def cut(role, stem):
    raw = open(EV + 'round20/%s/result.final.md' % role, encoding='utf-8').read()
    flat = re.sub(r'\s+', ' ', raw)
    hits = [m for m in re.finditer(r'\[([0-9, ]+)\]', flat) if m.group(1).startswith(stem)]
    lists = []
    for m in hits:
        L = [int(x) for x in m.group(1).split(',')]
        ctx = flat[max(0, m.start() - 230):m.end() + 330]
        lists.append((L, ctx))
    return lists

if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'selftest':
        selftest()
    else:
        role, stem, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
        lists = cut(role, stem)
        print('%s: bracketed lists beginning with "%s" in the final text: %d' % (role, stem, len(lists)))
        distinct = []
        for L, ctx in lists:
            if L not in distinct:
                distinct.append(L)
            print('   context: ...%s...' % ctx)
        assert len(distinct) == 1, distinct
        B = distinct[0]
        assert len(B) == 20 and all(0 <= b < n for b in B)
        fs, j = first_split(B, n)
        total, per_d, bad = count_bad(B, n, verbose=False)
        # sum 0
        h = 10
        S_a = signs(h).sum(axis=1); S_b = signs(len(B) - h).sum(axis=1)
        sum0 = (S_a[:, None] + S_b[None, :]) == 0
        n0 = int(sum0.sum())
        assert not (sum0 & ~bad).any()
        print('   multiset %s on Z_%d (%d divisors): first split %s at level %s of 3' % (B, n, len(divisors(n)), fs, j))
        print('   COUNT: bad signings %d of %d; of sum 0: %d; outside sum 0: %d' % (total, 1 << len(B), n0, total - n0))
        print('   bad at d (not disjoint): ' + ', '.join('%d: %d' % (d, c) for d, c in per_d.items() if c))
    print('seconds: %.1f' % (time.time() - t0))
