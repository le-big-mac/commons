# Referee of section 5: common exact tools (integers only; numpy int64 on small numbers).
# Definitions are taken from the text of the paper (sec-slices.tex, sec-two.tex).
import itertools
from functools import lru_cache
from math import gcd
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def prime_factors(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def mu(t):
    f = prime_factors(t)
    return max(((p - 1) * v for p, v in f.items()), default=0)


def phi(d):
    return sum(1 for x in range(1, d + 1) if gcd(x, d) == 1)


# ---------- integer polynomials, lists low -> high ----------
def pmul(a, b, mod=None):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    if mod:
        out = [x % mod for x in out]
    return out


def pdivmod_monic(a, b, mod=None):
    a = list(a)
    db = len(b) - 1
    assert b[-1] == 1
    q = [0] * max(1, len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if mod:
            c %= mod
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
                if mod:
                    a[i - db + j] %= mod
    r = a[:db] if db > 0 else []
    if mod:
        r = [x % mod for x in r]
    return q, r


@lru_cache(None)
def cyclo(d):
    """Phi_d over Z from X^d - 1 = prod_{c | d} Phi_c."""
    num = [-1] + [0] * (d - 1) + [1]
    for c in divisors(d):
        if c < d:
            num, r = pdivmod_monic(num, list(cyclo(c)))
            assert not any(r)
    while len(num) > 1 and num[-1] == 0:
        num.pop()
    assert len(num) - 1 == phi(d) and num[-1] == 1
    return tuple(num)


@lru_cache(None)
def order_poly3(d):
    """For 3 not dividing d: the monic polynomial over F_3 whose roots (all simple) are exactly the
    elements of multiplicative order d of an algebraic closure of F_3.  From the text: X^d - 1 is
    separable over F_3 and its roots are the elements whose order divides d; so
    X^d - 1 = prod_{c | d} E_c.  (Phi_d is NOT used here.)"""
    assert d % 3 != 0
    num = [2] + [0] * (d - 1) + [1]
    for c in divisors(d):
        if c < d:
            num, r = pdivmod_monic(num, list(order_poly3(c)), mod=3)
            assert not any(r)
    while len(num) > 1 and num[-1] == 0:
        num.pop()
    assert len(num) - 1 == phi(d) and num[-1] == 1
    return tuple(num)


def _table(poly, period, mod=None):
    deg = len(poly) - 1
    rows = []
    v = [0] * deg
    # X^0 mod poly
    if deg == 0:
        return np.zeros((period, 0), dtype=np.int64)
    v[0] = 1
    for e in range(period):
        rows.append(list(v))
        # multiply by X
        top = v[-1]
        v = [0] + v[:-1]
        if top:
            for j in range(deg):
                v[j] -= top * poly[j]
        if mod:
            v = [x % mod for x in v]
    # periodicity check: X^period = 1 mod poly
    one = [1] + [0] * (deg - 1)
    assert v == one, (poly, period)
    return np.array(rows, dtype=np.int64)


@lru_cache(None)
def tableZ(d):
    """row e: X^e mod Phi_d over Z, e = 0..d-1 (period d)."""
    return _table(cyclo(d), d)


@lru_cache(None)
def table3(d):
    """row e: X^e mod E_d over F_3, e = 0..d-1 (period d)."""
    return _table(order_poly3(d), d, mod=3)


@lru_cache(None)
def signs(m):
    if m == 0:
        return np.zeros((1, 0), dtype=np.int64)
    a = np.array(list(itertools.product((1, -1), repeat=m)), dtype=np.int64)
    return a


def bad_at(exps, d, S=None):
    """boolean vector over all signings: Phi_d divides S_eps over Z."""
    e = np.asarray(exps, dtype=np.int64)
    S = signs(len(e)) if S is None else S
    R = tableZ(d)[e % d] if len(e) else np.zeros((0, phi(d)), dtype=np.int64)
    return ~((S @ R) != 0).any(axis=1)


def bad3_at(exps, d, S=None):
    """boolean vector over all signings: S_eps vanishes at every element of order d of the closure
    of F_3 (3 not dividing d), i.e. E_d divides S_eps mod 3."""
    e = np.asarray(exps, dtype=np.int64)
    S = signs(len(e)) if S is None else S
    R = table3(d)[e % d] if len(e) else np.zeros((0, phi(d)), dtype=np.int64)
    return ~(((S @ R) % 3) != 0).any(axis=1)


def bad_on(exps, n):
    out = np.zeros(2 ** len(exps), dtype=bool)
    for d in divisors(n):
        out |= bad_at(exps, d)
    return out


# ---------- levels, rank, D*, flat ----------
def live(exps, p, i):
    R = set(e % p ** i for e in exps)
    L = p ** (i - 1)
    return any(all((c + t * L) in R for t in range(p)) for c in range(L))


def rank(exps, p, i):
    return sum(1 for j in range(1, i + 1) if live(exps, p, j))


def Dstar(exps, n):
    out = []
    for d in divisors(n):
        if d > 1 and all(live(exps, p, v) for p, v in prime_factors(d).items()):
            out.append(d)
    return out


def flat(exps, d):
    r = 1
    for p, v in prime_factors(d).items():
        r *= p ** rank(exps, p, v)
    return r


def multisets(n, m):
    return itertools.combinations_with_replacement(range(n), m)


# ---------- explicit finite fields GF(3^k) ----------
class GF3k:
    def __init__(self, k):
        self.k = k
        self.q = 3 ** k
        self.g = self._find_irreducible(k)
        # find a generator of the multiplicative group
        pf = list(prime_factors(self.q - 1).keys()) if self.q > 2 else []
        self.gen = None
        for cand in itertools.product(range(3), repeat=k):
            if not any(cand):
                continue
            if all(self.pow(cand, (self.q - 1) // r) != self.one() for r in pf):
                self.gen = cand
                break
        assert self.gen is not None

    def one(self):
        return tuple([1] + [0] * (self.k - 1))

    @staticmethod
    def _find_irreducible(k):
        if k == 1:
            return [0, 1]  # X ; the field is F_3 itself, elements are constants
        for low in itertools.product(range(3), repeat=k):
            g = list(low) + [1]
            ok = True
            for dd in range(1, k // 2 + 1):
                for lo2 in itertools.product(range(3), repeat=dd):
                    h = list(lo2) + [1]
                    _, r = pdivmod_monic(g, h, mod=3)
                    if not any(r):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                return g
        raise RuntimeError

    def mul(self, a, b):
        if self.k == 1:
            return ((a[0] * b[0]) % 3,)
        prod = pmul(list(a), list(b), mod=3)
        _, r = pdivmod_monic(prod + [0] * max(0, self.k + 1 - len(prod)), self.g, mod=3)
        r = (r + [0] * self.k)[: self.k]
        return tuple(r)

    def pow(self, a, e):
        out = self.one()
        base = a
        while e:
            if e & 1:
                out = self.mul(out, base)
            base = self.mul(base, base)
            e >>= 1
        return out

    def elements_of_order(self, d):
        assert (self.q - 1) % d == 0
        h = self.pow(self.gen, (self.q - 1) // d)
        out = []
        x = self.one()
        for j in range(d):
            if gcd(j, d) == 1:
                out.append(x)
            x = self.mul(x, h)
        assert x == self.one() and len(set(out)) == len(out)
        return out

    def power_table(self, eta, d):
        rows = []
        x = self.one()
        for _ in range(d):
            rows.append(list(x))
            x = self.mul(x, eta)
        assert x == self.one()
        return np.array(rows, dtype=np.int64)


def mult_order(a, n):
    """multiplicative order of a modulo n (n >= 2, gcd = 1); 1 for n = 1."""
    if n == 1:
        return 1
    k, x = 1, a % n
    while x != 1:
        x = (x * a) % n
        k += 1
    return k
