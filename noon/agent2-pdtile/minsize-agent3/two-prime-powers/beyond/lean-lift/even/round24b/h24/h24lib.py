"""H24: the structure of a level of 5 of a multiset, and the check of every clause of the text on the exact sets of
signings (cnt24copy.py is an unchanged copy of N24's cnt24.py, N22's counting program)."""
import numpy as np
from collections import Counter
import cnt24copy as cnt
import tabh24 as tab
def v5(d):
    k = 0
    while d % 5 == 0: d //= 5; k += 1
    return k
def level(B, i):
    """level i of 5: (full groups, sorted lists of five sizes, largest list first; the sizes of the classes outside the full groups;
    the number of groups that are not full)"""
    groups = {}
    for b in B: groups.setdefault(b % 5 ** (i - 1), Counter())[b % 5 ** i] += 1
    full = tuple(sorted([tuple(sorted(c.values(), reverse=True)) for c in groups.values() if len(c) == 5], reverse=True))
    rest = [c for c in groups.values() if len(c) < 5]
    lam = tuple(sorted([x for c in rest for x in c.values()], reverse=True))
    return full, lam, len(rest)
def is_heavy(B, a5):
    for i in range(1, a5 + 1):
        full, lam, g = level(B, i)
        if len(full) == 1 and not lam and full[0][0] % 2 == 0 and len(set(x % 2 for x in full[0])) == 1: return True
    return False
def check(B, n):
    """every clause, asserted; returns a dict of what was seen"""
    assert len(B) == 24 and n % 3 != 0
    a5 = v5(n)
    res, bs = cnt.analyse(B, n)                    # exact sets, half of the signings (first sign +); analyse asserts (F2)
    F0 = bs[1]; nz = ~F0
    def U(sel):
        t = np.zeros_like(F0)
        for d in bs:
            if d > 1 and sel(d): t |= bs[d]
        return t
    NPs = U(lambda d: True) & nz; NP = 2 * int(NPs.sum()); assert NP == res['Nprime']
    A = U(lambda d: d % 5 != 0) & nz
    LEV = {k: U(lambda d: v5(d) == k) for k in range(1, a5 + 1)}        # bad at some d with 5^k || d (F_0 not removed)
    PURE = {k: bs[5 ** k] & nz for k in range(1, a5 + 1)}
    live5 = cnt.live_levels(B, 5, a5)
    heavy = is_heavy(B, a5)
    out = dict(NP=NP, heavy=heavy, A=2 * int(A.sum()), case=None, i=None, tpp=0, high=0, struct=None, live5=live5)
    lows = [k for k in range(1, a5 + 1) if PURE[k].any()]
    for k in range(1, a5 + 1):                       # Tool 1 is exact at every level (tabh24.tool1 against the count)
        full, lam, g = level(B, k)
        want = tab.tool1(full, lam) if all(u % 2 == 0 for u in lam) and all(len(set(x % 2 for x in t)) == 1 for t in full) else 0
        assert 2 * int(PURE[k].sum()) == want, ('Tool 1', B, n, k)
        if k not in live5: assert not PURE[k].any()
    if heavy:
        out['case'] = 'heavy'; return out
    # ---- B is not heavy ----
    assert NP <= 17440, ('THEOREM', B, n, NP)
    if n % 11: assert NP <= 17432, ('Statement 6 (e), prime to 11', B, n, NP)
    if n % 7: assert NP <= 15392, ('Statement 6 (e), prime to 7', B, n, NP)
    if n % 7 and n % 11: assert NP <= 15384, ('Statement 6 (e), prime to 77', B, n, NP)
    if not lows:
        out['case'] = 'no5'; assert NP <= 14572; assert not (NPs & ~U(lambda d: any(d % q == 0 for q in (7, 11, 13, 17, 19)))).any()
        return out
    i = lows[0]; S = level(B, i); info = tab.INFO[S]; c = info['case']; out.update(case=c, i=i, struct=S)
    assert c not in ('none', 'heavy')
    if NP > 16456: assert S == (((6, 4, 4, 4, 4),), (2,), 1), ('more than 16456', B, n)
    if NP > 16252: assert S in ((((6, 4, 4, 4, 4),), (2,), 1), (((6, 6, 4, 4, 2),), (2,), 1), (((8, 4, 4, 4, 2),), (2,), 1)), ('more than 16252', B, n)
    Tpp = LEV[i] & nz & ~PURE[i]                      # N24's T''(B, i)
    HIGH = np.zeros_like(F0)
    for k in range(i + 1, a5 + 1): HIGH |= LEV[k]
    HIGHnz = HIGH & nz
    out['tpp'] = 2 * int(Tpp.sum()); out['high'] = 2 * int(HIGHnz.sum())
    out['tpp_only'] = 2 * int((Tpp & ~A).sum())
    if c in ('M', 'O24'):
        # Lemma M: no level of 5 but i is live below i, none above carries a signing; N' in Pure_i, A, T''; |T''| at most X
        assert all(k >= i for k in live5), ('M: a live level below', B, n)
        assert not HIGH.any(), ('M: a signing at a higher level', B, n)
        assert not (NPs & ~A & ~PURE[i] & ~Tpp).any(), ('M: inclusion', B, n)
        assert out['tpp'] <= info['X'], ('M: T\'\'', B, n, out['tpp'], info['X'])
        assert NP <= info['bound'], ('M: bound', B, n)
    elif c == 'E+':
        assert all(k >= i for k in live5), ('E+: a live level below', B, n)
        assert not (NPs & ~A & ~PURE[i] & ~Tpp & ~HIGHnz).any(), ('E+: inclusion', B, n)
        assert out['tpp'] <= info['X'], ('E+: T\'\'', B, n, out['tpp'], info['X'])
        assert out['high'] <= info['T'], ('E+: higher levels', B, n, out['high'], info['T'])
        # Statement 3 (e'): T+ is the set at the LIVE higher levels (mended after the second looks: as it stood, all higher exponents were held against T32)
        HL = np.zeros_like(F0)
        for k in range(i + 1, a5 + 1):
            if k in live5: HL |= LEV[k]
        out['highlive'] = 2 * int((HL & nz).sum())
        assert out['highlive'] <= info['T32'], ('E+: live higher levels, with Proposition T24', B, n, out['highlive'], info['T32'])
        assert NP <= info['P'] + info['T32'] + info['X'] + 2056, ('E+: bound with Proposition T24', B, n)
        assert NP <= info['bound'], ('E+: bound', B, n)
    elif c == 'E24':
        assert all(k >= i for k in live5), ('E24 (a): a live level below', B, n)
        assert NP <= info['bound'], ('E24: N24\'s bound', B, n)
    elif c == 'V':
        # Lemma V: two even full groups: N' is Pure_i and A(B)
        assert all(k >= i for k in live5), ('V: a live level below', B, n)
        assert not (NPs & ~A & ~PURE[i]).any(), ('V: inclusion', B, n)
        assert out['tpp'] == 0 and out['high'] == 0, ('V: T\'\' or higher levels', B, n)
        assert NP <= info['P'] + 2056, ('V: bound', B, n)
    elif c == 'C5':
        # Lemma C5: five groups at level i; at most one live level j below, where B is one full group whose classes are the five groups;
        # N' in Pure_i, A(B) and the signings bad at a divisor with 5^j exactly; these number at most 1202 or 420
        below = [k for k in live5 if k < i]
        assert len(below) <= 1, ('C5: two live levels below', B, n)
        assert not HIGH.any(), ('C5: a signing at a higher level', B, n)
        assert out['tpp'] == 0, ('C5: T\'\'', B, n)
        MIX = np.zeros_like(F0)
        if below:
            j = below[0]; fullj, lamj, gj = level(B, j)
            assert len(fullj) == 1 and not lamj and fullj[0] in ((13, 5, 2, 2, 2), (10, 5, 5, 2, 2)), ('C5: level j', B, n, fullj, lamj)
            MIX = LEV[j] & nz
        out['mix'] = 2 * int(MIX.sum())
        assert out['mix'] <= info['MIX'], ('C5: the mixed signings', B, n, out['mix'], info['MIX'])
        assert not (NPs & ~A & ~PURE[i] & ~MIX).any(), ('C5: inclusion', B, n)
        assert NP <= info['bound'], ('C5: bound', B, n)
        if not below: assert NP <= info['nolow'] <= 4072, ('C5: no live level below', B, n, NP)
    elif c == 'C':
        N5 = np.zeros_like(F0)
        for k in range(1, a5 + 1): N5 |= PURE[k]
        assert (N5 == PURE[i]).all(), ('C: pure signings at another level', B, n)
        assert NP <= info['P'] + 14572, ('C: bound', B, n)
        # Statement 4c (after the reports): T'' empty, nothing above i; N' in Pure_i, A(B) and the signings at the live levels below i
        below = [k for k in live5 if k < i]
        assert not HIGH.any() and out['tpp'] == 0, ('C: T\'\' or a higher level', B, n)
        XL = np.zeros_like(F0)
        for k in below: XL |= LEV[k]
        XL &= nz
        assert not (NPs & ~A & ~PURE[i] & ~XL).any(), ('C: the cover of Statement 4c', B, n)
        out['mixC'] = 2 * int(XL.sum()); out['below'] = len(below)
        if not below: assert NP <= info['nolow'] <= 3736, ('C: no live level below', B, n, NP)
        out['beyond'] = NP - info['P']            # what the other primes and the mixed divisors add
    return out
