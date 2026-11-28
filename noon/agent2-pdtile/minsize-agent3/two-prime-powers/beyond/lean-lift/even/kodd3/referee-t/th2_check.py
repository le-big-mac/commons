# validation of the referee's library: (a) the numpy value test against polynomial arithmetic modulo Phi_d
# (the definition); (b) the mask method against a plain listing of all signings; (c) (s3), (s4), (s5).
import random, itertools, sys
from fractions import Fraction as Fr
from math import comb
from th2_lib import *
random.seed(7)
# (a)
tot = 0; bad = 0
for g in (15, 21, 35, 105, 385):
    zz = Z(g)
    for _ in range(400):
        r = random.randint(1, 14)
        kind = random.random()
        if kind < 0.5:
            elems = [random.randrange(g) for _ in range(r)]
        else:  # structured: points of lines through 0, so that values do exist
            elems = []
            for p in zz.ps:
                if random.random() < 0.8:
                    elems += [(g // p) * k % g for k in range(1, p)] if random.random() < 0.7 else [(g // p) * k % g for k in range(p)]
            elems += [0] * random.randint(0, 2)
        signs = [random.choice((1, -1)) for _ in elems]
        if kind >= 0.5 and random.random() < 0.6:
            # flat signs by line
            signs = []; 
            for p in zz.ps:
                pass
            signs = [1] * len(elems)
        for d in [d for d in range(1, g + 1) if g % d == 0]:
            ax = tuple(i for i, p in enumerate(zz.ps) if d % p != 0)
            a = zz.arr(elems, signs)
            if ax: a = a.sum(axis=ax)
            v1 = zz.val(a); v2 = val_poly(d, elems, signs)
            tot += 1
            if v1 != v2: bad += 1
        if zz.newval(zz.arr(elems, signs)) != newval_poly(g, zz.ps, elems, signs): bad += 1
print("(a) value test by iterated differences against arithmetic modulo Phi_d: %d comparisons (all divisors of 15, 21, 35, 105, 385; 2000 signed decorations), disagreements %d" % (tot, bad))
# (b)
cnt = {}; badb = 0; exist = 0
for g in (15, 21, 35, 105):
    zz = Z(g); cache = {}
    for _ in range(120):
        kind = random.choice(("random", "lines", "lines+"))
        if kind == "random":
            elems = [random.randrange(g) for _ in range(random.randint(2, 11))]
        else:
            elems = []
            base = [random.randrange(p) for p in zz.ps]
            for i, p in enumerate(zz.ps):
                pt = tuple(base) if random.random() < 0.6 else tuple(0 for _ in zz.ps)
                for x in range(p):
                    q = pt[:i] + (x,) + pt[i + 1:]
                    if random.random() < 0.9: elems += [zz.back[q]] * (1 if random.random() < 0.75 else 2)
            if kind == "lines+": elems += [random.randrange(g)]
            elems = elems[:13]
        places, mult = deco_to_places(zz, elems)
        if not places: continue
        a = shares(zz, places, mult, cache); b = plain(zz, elems)
        n0 = len(elems) - sum(mult)
        cnt[(g, kind)] = cnt.get((g, kind), 0) + 1
        if b[0]: exist += 1
        if not (a[0] * 2 ** n0 == b[0] and a[1] * 2 ** n0 == b[1]): badb += 1; print("DISAGREE", g, elems, a, b)
print("(b) mask method against the plain listing of all signings:", sum(cnt.values()), "decorations by (modulus, kind)", dict(sorted(cnt.items())), "; with a new value at g in", exist, "; disagreements", badb)
# (c)
def P(n, t):
    if (n + t) % 2 or abs(t) > n: return Fr(0)
    return Fr(comb(n, (n + t) // 2), 2 ** n)
ok3 = all(P(n, c) <= Fr(1, 4) for n in range(2, 401, 2) for c in range(-n, n + 1) if c != 0)
m3 = max(P(n, c) for n in range(2, 401, 2) for c in range(1, n + 1))
ok4 = True; m4 = Fr(0)
for n in range(1, 121):
    vals = [P(n, t) for t in range(0, n + 1)]
    for a in range(1, n + 1):
        for b in range(a + 1, n + 2):
            s = vals[a] + (vals[b] if b <= n else 0)
            if s > m4: m4 = s; arg4 = (n, a, b)
            if s > Fr(1, 2): ok4 = False
ok5 = True; m5 = Fr(0)
for n in range(1, 401):
    for b in range(4, n + 2):
        s = P(n, 0) + P(n, b)
        if s > m5: m5 = s; arg5 = (n, b)
        if s > Fr(1, 2): ok5 = False
print("(c) (s3) P_n(c) <= 1/4 for even n in 2..400, c != 0:", ok3, "largest", m3, "; (s4) P_n(a) + P_n(b) <= 1/2 for 0 < a < b, n <= 120:", ok4, "largest", m4, "at (n, a, b) =", arg4, "; (s5) P_n(0) + P_n(b) <= 1/2 for b >= 4, n <= 400:", ok5, "largest", m5, "at (n, b) =", arg5)
print("    P_n(0) + P_n(2) for n = 2, 4, 6:", P(2, 0) + P(2, 2), P(4, 0) + P(4, 2), P(6, 0) + P(6, 2), "(so (s5) needs |b| >= 4; it is used with b = +-2c, c even, c != 0)")
