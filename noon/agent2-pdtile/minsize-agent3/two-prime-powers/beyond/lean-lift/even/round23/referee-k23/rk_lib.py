# Referee's own library (written from the definitions and from K23's STATEMENTS, not from the author's code).
# Exact: a signing eps of a multiset A is bad at d iff sum eps_b z^b = 0 for z of order d.  In Z[z_d] = tensor of the
# Z[z_(p^k)], an element sum_j r_j z^j (r_j in the rest ring) is 0 iff for each j0 mod p^(k-1) the r_(j0 + t p^(k-1)),
# t = 0..p-1, are all equal (Phi_(p^k)(x) = Phi_p(x^(p^(k-1)))).  Recursing over the prime powers of d gives integer linear
# equations in eps; they are solved exactly over all signings with eps_0 = +1.
import numpy as np
from math import comb
from itertools import combinations

def factor(n):
    f = {}; p = 3
    assert n % 2 == 1
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(fac):
    ds = [()]
    for p in sorted(fac):
        ds = [d + ((p, k),) if k else d for d in ds for k in range(fac[p] + 1)]
    return ds

class Incons(Exception):
    pass

def rows_bad_at(B, idxs, pps):
    out = []
    pps = sorted(pps, reverse=True)
    def rec(terms, j):
        if j == len(pps):
            if len(terms) == 1: raise Incons
            out.append(terms); return
        p, k = pps[j]; pk1 = p ** (k - 1); pk = pk1 * p
        groups = {}
        for i, c in terms.items():
            b = B[i]; groups.setdefault(b % pk1, {}).setdefault(b % pk, {})[i] = c
        for g in groups.values():
            subs = list(g.values())
            if len(subs) < p:
                for s in subs: rec(s, j + 1)
            else:
                s0 = min(subs, key=len)
                for s in subs:
                    if s is s0: continue
                    t = dict(s)
                    for i, c in s0.items():
                        assert i not in t
                        t[i] = -c
                    rec(t, j + 1)
    rec({i: 1 for i in idxs}, 0)
    return out

EMPTY = np.zeros(0, dtype=np.uint32)

def solve(rows, m):
    """rows: dicts idx -> integer coefficient over variables 0..m-1.  Returns codes (uint32) of all signings with
    eps_0 = +1 that satisfy every row; bit (i-1) of a code is set iff eps_i = -1."""
    parent = list(range(m)); par = [1] * m
    def find(i):
        s = 1
        while parent[i] != i:
            s *= par[i]; i = parent[i]
        return i, s
    general = []
    for r in rows:
        items = [(i, c) for i, c in r.items() if c != 0]
        if not items: continue
        if len(items) == 1: return EMPTY
        if len(items) == 2 and abs(items[0][1]) == abs(items[1][1]):
            (i, ci), (j, cj) = items
            rel = -1 if ci == cj else 1
            ri, si = find(i); rj, sj = find(j)
            if ri == rj:
                if si != rel * sj: return EMPTY
            else:
                parent[ri] = rj; par[ri] = si * rel * sj
        else:
            general.append(items)
    rs = [find(i) for i in range(m)]
    r0, s0 = rs[0]
    roots = sorted(set(r for r, _ in rs) - {r0})
    pos = {r: g for g, r in enumerate(roots)}
    f = len(roots)
    red = set()
    for items in general:
        a = [0] * f; const = 0
        for i, c in items:
            r, s = rs[i]
            if r == r0: const += c * s * s0
            else: a[pos[r]] += c * s
        if not any(a):
            if const != 0: return EMPTY
            continue
        # normalise sign
        lead = next(x for x in a if x)
        if lead < 0: a = [-x for x in a]; const = -const
        red.add((tuple(a), const))
    red = sorted(red, key=lambda t: -sum(1 for x in t[0] if x))
    if red:
        a, const = red[0]
        v = np.array([const + sum(a)], dtype=np.int32)
        for g in range(f):
            v = np.concatenate([v, v - 2 * a[g]]) if a[g] else np.concatenate([v, v])
        cand = np.flatnonzero(v == 0).astype(np.int64)
        del v
        for a, const in red[1:]:
            if cand.size == 0: return EMPTY
            val = np.full(cand.size, const + sum(a), dtype=np.int32)
            for g in range(f):
                if a[g]:
                    val -= (2 * a[g]) * ((cand >> g) & 1).astype(np.int32)
            cand = cand[val == 0]
    else:
        cand = np.arange(1 << f, dtype=np.int64)
    if cand.size == 0: return EMPTY
    base = 0; masks = [0] * f
    for i in range(1, m):
        r, s = rs[i]
        if r == r0:
            if s * s0 == -1: base |= 1 << (i - 1)
        else:
            masks[pos[r]] |= 1 << (i - 1)
            if s == -1: base |= 1 << (i - 1)
    codes = np.full(cand.size, base, dtype=np.uint32)
    for g in range(f):
        codes ^= (((cand >> g) & 1) * masks[g]).astype(np.uint32)
    return codes

def bad_at(B, pps, idxs=None):
    m = len(B)
    if idxs is None:
        try: rows = rows_bad_at(B, range(m), pps)
        except Incons: return EMPTY
        return solve(rows, m)
    # sub-multiset: renumber
    A = [B[i] for i in idxs]
    try: rows = rows_bad_at(A, range(len(A)), pps)
    except Incons: return EMPTY
    return solve(rows, len(A))

def code_of(signs):
    assert signs[0] in (1, -1)
    if signs[0] == -1: signs = [-s for s in signs]
    return sum(1 << (i - 1) for i in range(1, len(signs)) if signs[i] == -1)

def signs_of(code, m):
    return [1] + [-1 if (code >> (i - 1)) & 1 else 1 for i in range(1, m)]

# ---------- reading a multiset ----------
def level_groups(B, idxs, q, k):
    """groups at level k of q: list of lists of subclasses (each a sorted list of indices)"""
    g = {}
    for i in idxs:
        g.setdefault(B[i] % q ** (k - 1), {}).setdefault(B[i] % q ** k, []).append(i)
    return [list(x.values()) for x in g.values()]

def live_levels(B, idxs, q, e):
    return [k for k in range(1, e + 1) if any(len(g) == q for g in level_groups(B, idxs, q, k))]

def single_structure(B, p, e):
    m = len(B)
    for k in range(1, e + 1):
        cl = {}
        for i in range(m): cl.setdefault(B[i] % p ** k, []).append(i)
        if len(cl) > 1:
            sizes = sorted(len(c) for c in cl.values())
            if len(cl) == p and sizes == [1] * (p - 1) + [m - (p - 1)] and m - (p - 1) >= 2:
                S = sorted(c[0] for c in cl.values() if len(c) == 1)
                return k, S
            return None
    return None

def crt_build(digs, exps):
    """digs: dict p -> list over elements of residues modulo p^exps[p].  Returns (n, B)."""
    n = 1
    for p in digs: n *= p ** exps[p]
    m = len(next(iter(digs.values())))
    B = [0] * m
    for p in digs:
        pe = p ** exps[p]; other = n // pe; inv = pow(other, -1, pe)
        for i in range(m):
            assert 0 <= digs[p][i] < pe
            B[i] = (B[i] + digs[p][i] * other * inv) % n
    return n, B

# ---------- the sets of K23's statements, as linear rows ----------
def rows_E(m, Ss):
    """E for a list of (p, S_p): eps constant on each S_p and total sum = sum p * eps(S_p)"""
    rows = []; tot = {i: 1 for i in range(m)}
    for p, S in Ss:
        for u in S[1:]: rows.append({u: 1, S[0]: -1})
        tot[S[0]] = tot[S[0]] - p
    rows.append(tot)
    return rows

def rows_H(B, q, a, P, Sp):
    """Lemma H for A = B at level a of q, the set P (list of primes), Sp: dict p -> list.  Returns rows or None if
    (H1)'s conditions on the multiset fail."""
    m = len(B)
    cls = {}
    for i in range(m): cls.setdefault(B[i] % q ** a, []).append(i)
    where = {}
    used = set()
    for p in P:
        S = Sp[p]
        if used & set(S): return None
        used |= set(S)
        c = {B[u] % q ** a for u in S}
        if len(c) != 1: return None
        where[p] = c.pop()
    rows = []
    for p in P:
        for u in Sp[p][1:]: rows.append({u: 1, Sp[p][0]: -1})
    def form(key, members):
        r = {i: 1 for i in members}
        for p in P:
            if where[p] == key:
                u = Sp[p][0]; r[u] = r.get(u, 0) - p
        return r
    for g in level_groups(B, range(m), q, a):
        forms = [form(B[c[0]] % q ** a, c) for c in g]
        if len(g) == q:
            f0 = forms[0]
            for f1 in forms[1:]:
                r = dict(f1)
                for i, c in f0.items(): r[i] = r.get(i, 0) - c
                rows.append(r)
        else:
            rows.extend(forms)
    return rows

def subsets(P):
    return [list(c) for r in range(len(P) + 1) for c in combinations(P, r)]

def N(f, s):
    if f < 0 or abs(s) > f or (f + s) % 2: return 0
    return comb(f, (f + s) // 2)
