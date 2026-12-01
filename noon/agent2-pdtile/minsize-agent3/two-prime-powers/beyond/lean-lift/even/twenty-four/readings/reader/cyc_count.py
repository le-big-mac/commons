# Reader's own exact count of bad signings of a multiset on an odd modulus.
#
# Method (exact, integers only):
#   A multiset is given by its distinct residues b_i with multiplicities mu_i.
#   A signing matters only through t_i = (sum of the signs at b_i), t_i = 2 u_i - mu_i,
#   u_i in 0..mu_i, which arises in C(mu_i, u_i) ways.
#   For d | n, d = prod p^j, the ring Z[zeta_d] is the tensor product of the Z[zeta_{p^j}],
#   and Z[zeta_{p^j}] has the Z-basis zeta^r omega^q (0 <= r < p^(j-1), 0 <= q <= p-2),
#   omega = zeta^(p^(j-1)), omega^(p-1) = -(1 + omega + ... + omega^(p-2)).
#   So  sum_i t_i zeta_d^{b_i} = 0  iff every coordinate of the tensor is 0: a finite list of
#   integer linear forms in t (each with coefficients in {-1,0,1}).  The forms are row-reduced
#   over Q with Fractions; the free coordinates are enumerated and the pivot coordinates solved
#   in int64 (divisibility and range tested), so every solution in the box is found and nothing else.
#   For each row u the least divisor at which it is bad is kept.
import sys, json, itertools, math
from fractions import Fraction
import numpy as np


def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)


def forms_at(d, residues):
    K = len(residues)
    pf = sorted(factor(d).items())
    forms = {}
    for idx, b in enumerate(residues):
        key_r = []
        choices = []
        sign = 1
        for p, j in pf:
            pj1 = p ** (j - 1)
            r = b % pj1
            q = (b % (pj1 * p)) // pj1
            key_r.append(r)
            if q < p - 1:
                choices.append([q])
            else:
                choices.append(list(range(p - 1)))
                sign = -sign
        key_r = tuple(key_r)
        for qs in itertools.product(*choices):
            key = (key_r, qs)
            f = forms.setdefault(key, {})
            f[idx] = f.get(idx, 0) + sign
    rows = set()
    for f in forms.values():
        row = [0] * K
        for i, c in f.items():
            row[i] = c
        if any(row):
            lead = next(c for c in row if c)
            if lead < 0:
                row = [-c for c in row]
            rows.add(tuple(row))
    return sorted(rows)


def rref(rows, K):
    basis = []  # list of (pivot, row of Fractions), kept reduced
    for row in rows:
        r = [Fraction(c) for c in row]
        for piv, br in basis:
            if r[piv] != 0:
                c = r[piv]
                r = [x - c * y for x, y in zip(r, br)]
        piv = next((i for i, x in enumerate(r) if x != 0), None)
        if piv is None:
            continue
        c = r[piv]
        r = [x / c for x in r]
        # reduce the earlier rows by the new one
        nb = []
        for p2, br in basis:
            if br[piv] != 0:
                c2 = br[piv]
                br = [x - c2 * y for x, y in zip(br, r)]
            nb.append((p2, br))
        nb.append((piv, r))
        basis = nb
    return basis


def solutions(basis, mu, strides, chunk=1 << 21):
    """yield arrays of codes u (mixed radix) of all t in the box with all forms 0"""
    K = len(mu)
    pivs = [p for p, _ in basis]
    free = [i for i in range(K) if i not in pivs]
    fs = [mu[i] + 1 for i in free]
    NF = 1
    for s in fs:
        NF *= s
    fstr = []
    acc = 1
    for s in fs:
        fstr.append(acc)
        acc *= s
    prow = []
    for p, br in basis:
        D = 1
        for i in free:
            D = D * br[i].denominator // math.gcd(D, br[i].denominator)
        M = [int(br[i] * D) for i in free]
        prow.append((p, D, M))
    for start in range(0, NF, chunk):
        idx = np.arange(start, min(NF, start + chunk), dtype=np.int64)
        us = []
        ts = []
        code = np.zeros(len(idx), dtype=np.int64)
        for k, i in enumerate(free):
            u = (idx // fstr[k]) % fs[k]
            us.append(u)
            ts.append(2 * u - mu[i])
            code += u * strides[i]
        alive = None
        for p, D, M in prow:
            val = np.zeros(len(code), dtype=np.int64)
            for k in range(len(free)):
                if M[k]:
                    val -= M[k] * ts[k]
            ok = (val % D == 0)
            tp = val // D
            ok &= (np.abs(tp) <= mu[p]) & (((tp - mu[p]) % 2) == 0)
            if not ok.all():
                code = code[ok]
                tp = tp[ok]
                ts = [t[ok] for t in ts]
            if len(code) == 0:
                break
            code = code + ((tp + mu[p]) // 2) * strides[p]
        if len(code):
            yield code


def count(n, residues, mu, verbose=True, only_divs=None):
    K = len(residues)
    strides = []
    acc = 1
    for i in range(K):
        strides.append(acc)
        acc *= mu[i] + 1
    N = acc
    divs = divisors(n) if only_divs is None else sorted(only_divs)
    assert len(divs) < 255
    least = np.zeros(N, dtype=np.uint8)
    ranks = {}
    for di, d in enumerate(divs):
        rows = forms_at(d, residues)
        basis = rref(rows, K)
        ranks[d] = len(basis)
        nsol = 0
        for code in solutions(basis, mu, strides):
            nsol += len(code)
            sel = code[least[code] == 0]
            least[sel] = di + 1
        if verbose and nsol > 1:
            print(f"  d={d}: forms {len(rows)}, rank {len(basis)}, rows that solve {nsol}", flush=True)
    # weights
    first = {}
    chunk = 1 << 22
    tot = np.zeros(len(divs) + 1, dtype=np.int64)
    for start in range(0, N, chunk):
        idx = np.arange(start, min(N, start + chunk), dtype=np.int64)
        l = least[start:start + len(idx)]
        nz = l != 0
        idx = idx[nz]
        l = l[nz]
        w = np.ones(len(idx), dtype=np.int64)
        for i in range(K):
            if mu[i] > 1:
                u = (idx // strides[i]) % (mu[i] + 1)
                tab = np.array([math.comb(mu[i], k) for k in range(mu[i] + 1)], dtype=np.int64)
                w *= tab[u]
        tot += np.bincount(l, weights=w.astype(np.float64), minlength=len(divs) + 1).astype(np.int64)
    for di, d in enumerate(divs):
        if tot[di + 1]:
            first[d] = int(tot[di + 1])
    return first, ranks, least, divs, strides


def from_elements(elems, n):
    c = {}
    for b in elems:
        c[b % n] = c.get(b % n, 0) + 1
    residues = sorted(c)
    mu = [c[b] for b in residues]
    # put the coordinates of largest multiplicity first, so that they become pivots
    order = sorted(range(len(residues)), key=lambda i: -mu[i])
    return [residues[i] for i in order], [mu[i] for i in order]


if __name__ == "__main__":
    rec = json.load(open("/home/agent3/lean/lift-check/even/twenty-four/final24.json"))
    for key in sys.argv[1:]:
        r = rec[key]
        n = r["n"]
        elems = []
        for b in r["pairs"]:
            elems += [b, b]
        assert len(elems) == r["m"], (len(elems), r["m"])
        residues, mu = from_elements(elems, n)
        print(f"m={r['m']} n={n} distinct residues {len(residues)} multiplicities {sorted(mu, reverse=True)}", flush=True)
        first, ranks, least, divs, strides = count(n, residues, mu)
        total = sum(first.values())
        print(f"RESULT m={r['m']} total={total} first={json.dumps({str(k): v for k, v in sorted(first.items())})}")
        theirs = {int(k): v for k, v in r["first"].items()}
        print(f"COMPARE m={r['m']} total_equal={total == r['count']} first_equal={first == theirs} record_total={r['count']}")
        if first != theirs:
            for d in sorted(set(first) | set(theirs)):
                if first.get(d, 0) != theirs.get(d, 0):
                    print(f"   DIFF at d={d}: mine {first.get(d, 0)} record {theirs.get(d, 0)}")
