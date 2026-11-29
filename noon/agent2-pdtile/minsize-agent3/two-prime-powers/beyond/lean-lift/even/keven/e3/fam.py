"""Families F (fresh pairs for every q; the two pairs of the first layer of 3 overlaid on each q) and G (diagonal:
layer j of 3 overlaid on layer j of q).  Exact K_same by kev.analyse, against the formula of Theorem F."""
import sys
from fractions import Fraction as Fr
from kev import analyse, crt, show


def build(k, qs, kind='F', aq=None):
    """qs: dict q -> m_q.  Returns (L, slots).  kind 'F' or 'G'."""
    mods = {3: 3 ** k}
    for q, m in qs.items():
        mods[q] = q ** m
    aq = aq or {q: 1 for q in qs}
    L = 1
    for m in mods.values():
        L *= m
    slots = []

    def add(res):
        full = {mods[p]: res.get(p, 0) % mods[p] for p in mods}
        slots.append((crt(full)[1], 2))
    for j in range(1, k + 1):
        for t in (1, 2):
            res = {3: t * 3 ** (j - 1)}
            for q, m in qs.items():
                if kind == 'F':
                    if j == 1:
                        res[q] = aq[q]
                else:
                    if j <= m:
                        res[q] = aq[q] * q ** (j - 1)
            add(res)
    for q, m in qs.items():
        for j in range(1, m + 1):
            for c in range(1, q):
                if c == aq[q] % q and (j == 1 or kind == 'G'):
                    continue
                add({q: c * q ** (j - 1)})
    return L, slots


def formulaF(k, qs):
    """Theorem F with the product in place of the subset-sum expectation (exact when no signed sum of distinct
    members of {3} + primes vanishes; true for primes within {5, 7, 11})."""
    c = (1 - Fr(1, 4 ** (k - 1))) / 6
    P = Fr(1)
    S = Fr(0)
    for q, m in qs.items():
        z = Fr(1, 2 ** (q - 1))
        g = Fr(1, 2 ** (q - 2)) * 2 * Fr(1, 4 ** (q - 1)) * sum(z ** i for i in range(m - 1))
        P *= 1 + g
        S += Fr(1, 4 ** (q - 2))
    return Fr(1, 4) * (1 + c) * P + Fr(1, 8) * P + Fr(1, 8) * (2 + S) + Fr(1, 2) * (1 + S)


if __name__ == '__main__':
    cases = [(1, {5: 1}), (2, {5: 1}), (2, {5: 2}), (3, {5: 2}), (1, {7: 1}), (1, {5: 1, 7: 1}), (2, {5: 1, 7: 1}), (1, {7: 2}),
             (1, {11: 1}), (3, {5: 3})]
    which = sys.argv[1] if len(sys.argv) > 1 else 'F'
    sel = [int(x) for x in sys.argv[2:]] or range(len(cases))
    for i in sel:
        k, qs = cases[i]
        L, slots = build(k, qs, which)
        ks, ko, per = show(f"{which} k={k} qs={qs}", L, slots)
        f = formulaF(k, qs)
        print(f"   formula F = {f} = {float(f):.10f}   {'EQUAL' if f == ks else 'DIFFERENT by ' + str(ks - f)}", flush=True)
