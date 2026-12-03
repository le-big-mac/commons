# tb2.py : second look. Statement (I) (the recursion from a first size on) with other numbers in the places of single inputs.
from math import isqrt
import tbrules as R
import tbrun as V

SIZES = list(range(26, 39, 2))

def build(first=18, np_over=None, nu_over=None, b_over=None, os_given='t24', top=38, lam=None, cconst=None, b24=None):
    """below 'first': b of T24 (b_over on top), os: T24's for r <= 13 if os_given == 't24' and the rule's beside it (the smaller),
    or the rule's alone if os_given == 'none'; from 'first' on b and os by the rules.  If first is None: statement (II) (start 25)."""
    b, NP, NU, os24 = R.read_t24()
    b = dict(b)
    if first is None:
        b[24] = 3206110 if b24 is None else b24
    if b_over: b.update(b_over)
    for m in range(26, 44, 2):
        NP[m] = R.jnp(m)
    if lam is not None:      # one factor (millionths) on J's numbers, rounded down to an even number
        for m in range(26, 40, 2):
            NP[m] = 2 * ((lam * R.jnp(m)) // (2 * 10 ** 6))
    if cconst is not None:   # J's form with another constant c = cconst / 10^12
        for m in range(26, 40, 2):
            NP[m] = 2 * ((cconst * 2 ** (m - 1)) // 10 ** 12)
    for r in range(25, 43, 2):
        NU[r] = R.U(r)[0]
    if np_over: NP.update(np_over)
    if nu_over: NU.update(nu_over)
    T = R.Tab(b, NP, NU, {})
    T.os = {1: 0}
    T.capped = []
    start = 25 if first is None else first
    for r in range(3, start, 2):
        rows, _ = R.form(T, r)
        rule = max(o for (_, _, o, _) in rows)
        given = os24.get(r) if (os_given == 't24' and r <= 13) else None
        T.os[r] = rule if given is None else min(rule, given)
        if T.os[r] > T.b[r]:      # the clause (os): O(r) takes the place of a larger os(r) (met only in runs with raised numbers)
            T.capped.append((r, T.os[r], T.b[r])); T.os[r] = T.b[r]
    low = {}
    for m in range(start, 25):
        rows, took = R.form(T, m)
        big = max(n for (_, n, _, _) in rows)
        if m % 2 == 0:
            T.b[m] = R.Z(m) + big
        else:
            T.b[m] = big
            T.os[m] = max(o for (_, _, o, _) in rows)
            assert T.os[m] <= T.b[m]
        low[m] = dict(rows=rows, took=took)
    res = V.recursion(T, top=top)
    res.update(low)
    return T, res

def Xs(res, top=38):
    return [res[m]['X'] for m in range(26, top + 1, 2)]

def closes(X):
    return [x * x * m < 4 ** m for x, m in zip(X, SIZES)]

def shares(X):
    return [V.share_up(x, m) for x, m in zip(X, SIZES)]

def lost(X):
    return [m for x, m in zip(X, SIZES) if not x * x * m < 4 ** m]
