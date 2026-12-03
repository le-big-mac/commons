"""Referee's recomputation: the rules (O1) to (O6) as formulas with the numbers of T24's "Given",
the largest rows for m = 3..23, the rule for os (with and without Remark O7), and where rule D changes a number."""
from math import comb
from fractions import Fraction as Fr

b = dict(zip(range(1, 24), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526, 219190, 248462, 836930, 947100]))
NP = dict(zip(range(2, 26, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
NUo = dict(zip(range(1, 24, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]))
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)
def NU(r): return NUo[r] if r % 2 else Z(r) + NP[r]
def P(r): return NP[r] if r % 2 == 0 else NUo[r]

def sprime(x, y, z, withD=True):
    """the bound for S' of three classes of one parity; returns (bound, bound without rule D)"""
    s = (x, y, z)
    t = []; u = []
    for c in range(3):
        a, d = [s[k] for k in range(3) if k != c]
        tc = Fr(P(s[c] + a) * P(s[c] + d), 2)
        t.append(tc); u.append(min(tc, P(s[c] + a) * M(d), P(s[c] + d) * M(a)))
    delta = min(P(x + y) * 2 ** z, P(x + z) * 2 ** y, P(y + z) * 2 ** x)
    old = min(sum(t), sum(u) + min(t), t[0] + u[1] + u[2], t[1] + u[0] + u[2], t[2] + u[0] + u[1])
    new = min(old, sum(u) + min(t + [delta]))
    return new, old, delta, min(t)

def Ecount(x, y, z, lo=1):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-min(x, y, z), min(x, y, z) + 1) if s % 2 and abs(s) >= lo)

def r6(x, y, z):   # X odd, Y, Z even
    f = lambda y, z: NU(x + y) * min(NU(x + z) // 2, M(z) + NP[y + z] // 2, 2 ** z)
    return min(f(y, z), f(z, y))
def r6pp(x, y, z): return min(NU(x + y) * M(z), NU(x + z) * M(y)) + NP[y + z] * 2 ** x
def r5(a, c): return 2 * (NU(a + 1) // 2) * (NU(c + 1) // 2)

def rows(m, os_tab=None):
    """list of (split, row number for all bad signings, number for the bad signings with a sum other than +-3)"""
    out = [((m,), NU(m), NU(m))]
    if m >= 2: out.append(((m - 1, 1), NU(m), NU(m)))
    for c in range(2, m // 2 + 1):
        a = m - c
        if a < 2: continue
        v = NU(m) + b[a] * b[c]
        w = v
        if os_tab is not None:
            for cc, aa in ((c, a), (a, c)):
                if cc in (2, 4) and aa % 2 == 1:
                    w = min(w, NU(m) + b[cc] * os_tab[aa])
        out.append(((a, c), v, w))
    for x in range(m - 2, 0, -1):
        for y in range(min(x, m - x - 1), 0, -1):
            z = m - x - y
            if z > y or z < 1: continue
            sizes = (x, y, z)
            odd = [s for s in sizes if s % 2]
            cands = []; cands_os = []
            if len(odd) == 3:
                sp = sprime(x, y, z)[0]
                bbb = b[x] * b[y] * b[z]
                cands.append(NU(m) + Ecount(x, y, z) + sp + bbb)
                cands_os.append(NU(m) + Ecount(x, y, z, 3) + sp + bbb)
                if z == 1:
                    cands.append(NU(m) + r5(x, y))
                    cands_os.append(NU(m) + min(sp, r5(x, y) - 2 * comb(x, (x + 1) // 2) * comb(y, (y + 1) // 2)))
            else:
                assert len(odd) == 1
                xo = odd[0]; ev = [s for s in sizes if s % 2 == 0]
                v = NU(m) + min(r6(xo, *ev), r6pp(xo, *ev)) + b[x] * b[y] * b[z]
                cands.append(v); cands_os.append(v)
                if xo == 1:
                    v = NU(m) + r5(*ev); cands.append(v); cands_os.append(v)
            out.append((sizes, min(cands), min(cands_os)))
    return out

claimed_rows = dict(zip(range(5, 24, 2), [8, 28, 96, 346, 1262, 4668, 17454, 65832, 249772, 953916]))
claimed_os = dict(zip(range(3, 24, 2), [0, 6, 24, 82, 284, 1018, 3722, 13756, 51456, 193890, 737202]))
claimed_os7 = dict(zip(range(3, 24, 2), [0, 2, 18, 74, 268, 954, 3538, 13072, 49036, 184582, 701110]))
claimed_m211 = dict(zip(range(3, 24, 2), [0, 2, 8, 26, 94, 338, 1236, 4584, 17212, 65016, 248484]))
os7 = {1: 0}
ok = True
for m in range(3, 24, 2):
    R = rows(m)
    top = max(R, key=lambda r: r[1]); topos = max(R, key=lambda r: r[2])
    R7 = rows(m, os7)
    top7 = max(R7, key=lambda r: r[2]); os7[m] = top7[2]
    r211 = [r for r in R if r[0] == (m - 2, 1, 1)][0]
    line = "m=%d rows=%d largest row %s = %s (b(m)=%d, not below: %s)" % (m, len(R), top[0], top[1], b[m], top[1] >= b[m])
    ok &= top[1] >= b[m]
    if m in claimed_rows:
        line += " claimed %d %s" % (claimed_rows[m], "OK" if claimed_rows[m] == top[1] and top[0] == (m - 2, 1, 1) else "DIFFERENT")
        ok &= claimed_rows[m] == top[1]
    line += " | os: %s at %s, claimed %d %s" % (topos[2], topos[0], claimed_os[m], "OK" if topos[2] == claimed_os[m] else "DIFFERENT")
    line += " | os with O7: %s at %s, claimed %d %s" % (top7[2], top7[0], claimed_os7[m], "OK" if top7[2] == claimed_os7[m] else "DIFFERENT")
    line += " | row (m-2,1,1) os: %s, claimed %d %s" % (r211[2], claimed_m211[m], "OK" if r211[2] == claimed_m211[m] else "DIFFERENT")
    ok &= topos[2] == claimed_os[m] and top7[2] == claimed_os7[m] and r211[2] == claimed_m211[m]
    # every row not below nothing? rows against the exact b(m) are only an upper-bound check for the largest
    print(line)
# rule D: where it changes the bound of S'
for name, lo, par in (("three even classes, each >= 2, total <= 24", 2, 0), ("three odd classes, each >= 3, total <= 23", 3, 1), ("three odd classes, each >= 1, total <= 23", 1, 1)):
    n = 0; ch = 0; dsm = 0
    for x in range(lo, 25, 2):
        for y in range(lo, x + 1, 2):
            for z in range(lo, y + 1, 2):
                if x + y + z > 24 - par: continue
                new, old, delta, mint = sprime(x, y, z)
                n += 1; ch += new < old; dsm += delta < mint
    print("rule D, %s: rows %d, bound for S' changes in %d, delta < min(t) in %d" % (name, n, ch, dsm))
# (O3), (O4) never larger than the odd tables' rules, m <= 23
worse = 0; cnt = 0
for m in range(5, 24, 2):
    for x in range(m - 2, 0, -1):
        for y in range(min(x, m - x - 1), 0, -1):
            z = m - x - y
            if z > y or z < 2: continue
            odd = [s for s in (x, y, z) if s % 2]
            if len(odd) == 3:
                mine = Ecount(x, y, z) + sprime(x, y, z)[0]
                theirs = Ecount(x, y, z) + NP[x + y] * 2 ** z + NP[x + z] * 2 ** y + NP[y + z] * 2 ** x
            else:
                xo = odd[0]; ev = [s for s in (x, y, z) if s % 2 == 0]
                mine = min(r6(xo, *ev), r6pp(xo, *ev))
                theirs = min(NU(xo + ev[0]) * 2 ** ev[1], NU(xo + ev[1]) * 2 ** ev[0])
            cnt += 1; worse += mine > theirs
print("(O3)/(O4) for II against the odd tables' rules (classes >= 2), m = 5..23: rows %d, mine larger in %d" % (cnt, worse))
print("ALL AS CLAIMED:", ok and worse == 0)
assert ok and worse == 0
