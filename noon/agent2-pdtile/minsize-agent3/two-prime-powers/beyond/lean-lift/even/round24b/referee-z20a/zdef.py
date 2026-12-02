# Referee z20a: a counter of my own, from the definitions.
# bad at d: sum_b eps_b zeta_d^b = 0 for a primitive d-th root of unity zeta_d.
# Two criteria, both mine:
#   (T) exact: Z[zeta_d] as the tensor product of the Z[x]/(1 + x^(p^(a-1)) + ... + x^((p-1)p^(a-1))) over the prime powers p^a || d,
#       with the basis x^r, r < (p-1)p^(a-1); the sum vanishes iff every integer coordinate vanishes.
#       All signings are first sifted by one random integer combination of the coordinates (exact integers, no modulus:
#       a vanishing sum has combination 0), and every signing that passes is verified on ALL coordinates.
#   (F) floating point, literally the definition: |sum eps_b exp(2 pi i b/d)| < 1e-7, for all signings (optional, as a control).
# Z(C) (W18, "Setting and words"): the signings bad at some 3^j*e (j >= 1, 3 not dividing e) and at no divisor of this e (1 included).
import sys, math
import numpy as np


def factor(n):
    f = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0:
                n //= p
                a += 1
            f.append((p, a))
        p += 1
    if n > 1:
        f.append((n, 1))
    return f


def divisors(n):
    ds = [1]
    for p, a in factor(n):
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


def tensor_rows(C, d):
    """integer matrix len(C) x phi(d): the coordinates of zeta_d^b for b in C (up to an automorphism on each factor)."""
    rows = []
    fac = factor(d)
    for b in C:
        vec = np.ones(1, dtype=np.int64)
        for p, a in fac:
            q = p ** a
            r = b % q
            pa = p ** (a - 1)
            u, t = r % pa, r // pa
            ax = np.zeros((pa, p - 1), dtype=np.int64)
            if t < p - 1:
                ax[u, t] = 1
            else:
                ax[u, :] = -1
            vec = np.kron(vec, ax.ravel())
        rows.append(vec)
    return np.array(rows, dtype=np.int64)


def signs_of(idx, m):
    """idx: array of signing numbers; bit t set = sign +1 on element t."""
    idx = np.asarray(idx, dtype=np.int64)
    bits = (idx[:, None] >> np.arange(m, dtype=np.int64)[None, :]) & 1
    return 2 * bits - 1


def half_sums(w, m):
    """all 2^m signed sums of w (length m), as an array indexed by the signing number."""
    lo = m // 2
    hi = m - lo

    def allsums(v):
        s = np.zeros(1, dtype=v.dtype)
        for x in v:  # element t becomes bit t
            s = np.concatenate([s - x, s + x])
        return s
    # concatenate([s - x, s + x]): the new element is the TOP bit so far; so element t is bit t.
    a = allsums(w[:lo])
    b = allsums(w[lo:])
    return (b[:, None] + a[None, :]).ravel()


def bad_sets(C, n, rng, floatcheck=False, ds=None):
    """dict d -> sorted array of the signing numbers bad at d (exact)."""
    m = len(C)
    out = {}
    for d in (ds if ds is not None else divisors(n)):
        V = tensor_rows(C, d)
        r = rng.integers(1, 1 << 20, size=V.shape[1], dtype=np.int64)
        w = V @ r
        S = half_sums(w, m)
        cand = np.nonzero(S == 0)[0]
        keep = np.zeros(len(cand), dtype=bool)
        step = max(1, (1 << 22) // max(1, V.shape[1]))
        for i in range(0, len(cand), step):
            sg = signs_of(cand[i:i + step], m)
            keep[i:i + step] = ~np.any(sg @ V, axis=1)
        out[d] = cand[keep]
        if floatcheck:
            z = np.exp(2j * np.pi * (np.array([b % d for b in C], dtype=np.float64)) / d)
            Sf = half_sums(z, m)
            cf = np.nonzero(np.abs(Sf) < 1e-7)[0]
            if not np.array_equal(cf, out[d]):
                raise AssertionError("float and exact criteria differ at d = %d: %d against %d" % (d, len(cf), len(out[d])))
    return out


def zparts(C, n, rng, floatcheck=False):
    """the sets of the definition, as boolean arrays over the signings, and the least witness divisor."""
    m = len(C)
    ds = divisors(n)
    bs = bad_sets(C, n, rng, floatcheck)
    N = 1 << m
    B = {}
    for d in ds:
        x = np.zeros(N, dtype=bool)
        x[bs[d]] = True
        B[d] = x
    F0 = B[1]
    nodiv = {}  # e prime to 3 -> the signings bad at no divisor of e
    for e in ds:
        if e % 3:
            x = np.ones(N, dtype=bool)
            for g in ds:
                if e % g == 0:
                    x &= ~B[g]
            nodiv[e] = x
    inZ = np.zeros(N, dtype=bool)
    least = np.zeros(N, dtype=np.int64)  # least witness divisor 3^j*e (0: none)
    wit_j = {}  # j -> boolean array: has a witness (j, e)
    for d in ds:  # increasing
        j = 0
        e = d
        while e % 3 == 0:
            e //= 3
            j += 1
        if j == 0:
            continue
        w = B[d] & nodiv[e]
        if j not in wit_j:
            wit_j[j] = np.zeros(N, dtype=bool)
        wit_j[j] |= w
        least[w & ~inZ] = d
        inZ |= w
    anyp = np.zeros(N, dtype=bool)   # bad at some e > 1 prime to 3
    atpow3 = np.zeros(N, dtype=bool)  # bad at some 3^j, j >= 1
    bad = np.zeros(N, dtype=bool)
    for g in ds:
        bad |= B[g]
        if g > 1 and g % 3 != 0:
            anyp |= B[g]
        if g > 1 and set(p for p, a in factor(g)) == {3}:
            atpow3 |= B[g]
    Nprime = (~F0) & anyp
    return dict(ds=ds, B=B, F0=F0, Z=inZ, least=least, wit_j=wit_j, Nprime=Nprime, atpow3=atpow3, bad=bad)


def split_level(C, n):
    j = 1
    while n % (3 ** j) == 0:
        cl = sorted(set(b % 3 ** j for b in C))
        if len(cl) > 1:
            return j, cl
        j += 1
    return None, None


def class_sums(C, m, classes_idx):
    """classes_idx: list of lists of element positions; returns list of arrays over the signings (the class sums)."""
    res = []
    for idxs in classes_idx:
        w = np.zeros(m, dtype=np.int64)
        for t in idxs:
            w[t] = 1
        res.append(half_sums(w, m))
    return res


def report(name, C, n, rng, floatcheck=False):
    m = len(C)
    P = zparts(C, n, rng, floatcheck)
    Z = P['Z']
    lw = {}
    vals, cnts = np.unique(P['least'][Z], return_counts=True)
    for v, c in zip(vals, cnts):
        lw[int(v)] = int(c)
    j1, cl = split_level(C, n)
    line = "%s on Z_%d (%d elements): |Z(C)| = %d; by the least witness divisor: %s; bad at a power of 3: %d, at none: %d; |N'(C)| = %d; Z meets N': %d; bad in all: %d; outside F_0: %d" % (
        name, n, m, int(Z.sum()), lw, int((Z & P['atpow3']).sum()), int((Z & ~P['atpow3']).sum()), int(P['Nprime'].sum()), int((Z & P['Nprime']).sum()),
        int(P['bad'].sum()), int((P['bad'] & ~P['F0']).sum()))
    if j1 is not None:
        sizes = sorted([sum(1 for b in C if b % 3 ** j1 == c) for c in cl], reverse=True)
        zII = P['wit_j'].get(j1, np.zeros(1 << m, dtype=bool))
        zIII = np.zeros(1 << m, dtype=bool)
        for j, w in P['wit_j'].items():
            if j > j1:
                zIII |= w
        line += "; split level %d, 3-split %s; |Z_II| = %d, |Z_III| = %d, both: %d" % (j1, tuple(sizes), int(zII.sum()), int(zIII.sum()), int((zII & zIII).sum()))
    return line, P


if __name__ == "__main__":
    rng = np.random.default_rng(20261201)
    sets = {
        "plan31848": (2025, None),
    }
    print("see fact8.py")
