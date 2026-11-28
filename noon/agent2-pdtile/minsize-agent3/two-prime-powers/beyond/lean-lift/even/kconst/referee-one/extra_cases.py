# Hand-built decorations for cases that the random builders do not reach: Lemma P' with p = 11 (d = 33, one cell),
# and with p = 5, 7 in the same two designs for comparison.  All the checks of checks.py, and the numbers printed.
import sys
from fractions import Fraction as Fr
from checks import check, Stats
from core import measure, structure


def res(L, i, x, p):
    """the residue mod L = 3p that is i mod 3 and x mod p"""
    return [z for z in range(L) if z % 3 == i and z % p == x][0]


st = Stats()
for p in (5, 7, 11):
    L = 3 * p
    # design A: pairs at (0, x), x = 1..p-1; pairs at (1, 0) and (2, 0)
    DA = []
    for x in range(1, p):
        DA += [res(L, 0, x, p)] * 2
    DA += [res(L, 1, 0, p)] * 2 + [res(L, 2, 0, p)] * 2
    # design B: single elements at (0, x), (1, x), (2, x) for x = 1, 2; pairs at (0, x) for x = 3..p-1
    DB = []
    for x in (1, 2):
        DB += [res(L, 0, x, p), res(L, 1, x, p), res(L, 2, x, p)]
    for x in range(3, p):
        DB += [res(L, 0, x, p)] * 2
    # design C: as B, with fours in place of the pairs at (0, x) for one x
    DC = list(DB) + [res(L, 0, p - 1, p)] * 2
    for name, D in (("A", DA), ("B", DB), ("C", DC)):
        r, tot, out, ks, ko = measure(L, D)
        live, info = structure(L, D)
        n1 = sum(1 for b in D if b % 3 == 1)
        n2 = sum(1 for b in D if b % 3 == 2)
        o = out[L]
        bd = Fr(5, 4 ** (p - 1))
        v = Fr(o['new_same'], tot)
        print("p = %d design %s: Z_%d, r = %d, n1 = %d, n2 = %d: P(v_d new at d = %d, same parity) = %s; bound of Lemma P' (k = 1): %s; value/bound = %s; Lemma C bound %s, P(exists) = %s; K_same = %s" % (
            p, name, L, r, n1, n2, L, v, bd, v / bd, Fr(1, 2 ** (1 + p - 2)), Fr(o['ex'], tot), ks))
        sys.stdout.flush()
        check(L, D, st)
st.report(sys.stdout)
