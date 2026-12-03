# Referee ta, second look: statement (I): the recursion started at an even size s0 (18 in the statement),
# with b(s) given only for s < s0, os(s) given only for s <= 13 (and s < s0), NP(2..24), NU(1..23) of T24's "Given",
# J's NP from 26 on, R's U(r) from 25 on. Written from (I) (c) of the revised text and R's words (rtab.py).
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
from rtab import *

_UC = {}


def Ucache(m):
    if m not in _UC:
        _UC[m] = U_of(m)[0]
    return _UC[m]


def run_I(start=18, top=38, opt=None, npfun=jnp, os_given_upto=13, over=None, keep=False, nu_U_from=25, np_J_from=26, b_given=None):
    """over: {('NP', r): v, ('NU', r): v, ('b', r): v} replaces a given number.
    os_given_upto: T24's os(s) is taken for odd s <= min(os_given_upto, start - 1); 1 = no os given at all.
    nu_U_from: odd sizes from here on take U(r) (25 in the statement; 5 = U(r) for every odd r from 5 on).
    np_J_from: even sizes from here on take J's formula (26 in the statement)."""
    opt = opt or {}
    b, NP, NUo, os_ = read_t24_given()
    S = Store()
    S.b = {r: b[r] for r in range(1, start)}
    if b_given:
        S.b.update(b_given)
    S.NP = dict(NP)
    S.NUo = dict(NUo)
    for r in range(nu_U_from, 24, 2):
        S.NUo[r] = Ucache(r)
    for r in range(np_J_from, 25, 2):
        S.NP[r] = npfun(r)
    if over:
        for (name, r), v in over.items():
            getattr(S, 'NUo' if name == 'NU' else name)[r] = v
    S.os = {}
    S.given_taken = set()
    res = {}
    # below the start: os of T24 for s <= os_given_upto, else by (O6) with Remark O7 beside the given b(s)
    for r in range(3, start, 2):
        if r <= os_given_upto:
            S.os[r] = os_[r]
        else:
            S.limit = r
            S.taken = set()
            rows = [odd_row(S, sp, opt) for sp in parts(r)]
            S.limit = None
            S.given_taken |= S.taken
            ro = max(q['osn'] for q in rows)
            # the clause (os): "if a given os(r) is larger, O(r) takes its place" (it never is with the numbers of (I): asserted in sl1.py, which ran with an assertion here)
            S.capped = getattr(S, 'capped', []) + ([r] if ro > S.b[r] else [])
            S.os[r] = min(ro, S.b[r])
            res[('os', r)] = (ro, [q['split'] for q in rows if q['osn'] == ro], len(rows))
    for m in range(start, top + 1):
        S.limit = m
        S.taken = set()
        if m % 2:
            if m >= 25:
                S.NUo[m] = Ucache(m)
            rows = [odd_row(S, sp, opt) for sp in parts(m)]
            S.limit = None
            bm = max(q['num'] for q in rows)
            om = max(q['osn'] for q in rows)
            assert om <= bm
            S.b[m] = bm
            S.os[m] = om
            res[m] = dict(rows=rows if keep else None, n=len(rows), b=bm, os=om, NU=S.NUo[m],
                          at=[q['split'] for q in rows if q['num'] == bm],
                          osat=[q['split'] for q in rows if q['osn'] == om], taken=set(S.taken))
        else:
            if m >= 26:
                S.NP[m] = npfun(m)
            rows = [even_row(S, sp, opt) for sp in parts(m)]
            S.limit = None
            big = max(q['num'] for q in rows)
            X = Z(m) + big
            S.b[m] = X
            res[m] = dict(rows=rows if keep else None, n=len(rows), X=X, big=big, NP=S.NP[m],
                          at=[q for q in rows if q['num'] == big], taken=set(S.taken))
        S.given_taken |= S.taken
    return S, res
