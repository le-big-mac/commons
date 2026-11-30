# Referee, second look: Proposition T2' (1) of the nineteen text at the prime 17.
# Systems with (i) to (vi) of Theorem 2, with and without (viii), and every structure of 17; exact counts by tens19.
import sys, itertools
from tens19 import factorize, divisors, bad_at, crt

M = 19
S3, S5, S7 = [0, 1], [2, 3, 4, 5], [6, 7, 8, 9, 10, 11]

def classes(B, mod):
    cl = {}
    for j, b in enumerate(B):
        cl.setdefault(b % mod, []).append(j)
    return cl

def is_live(B, p, a):
    for g, mem in classes(B, p ** (a - 1)).items():
        if len(classes([B[j] for j in mem], p ** a)) == p:
            return True
    return False

def col_single(p, S):
    c = [0] * M
    for t, j in enumerate(S):
        c[j] = t + 1
    return c

def col_big(q, T):
    c = [None] * M
    r = 1
    for j in range(M):
        if j in T:
            c[j] = 0
        else:
            c[j] = r
            r += 1
    assert r == q
    return c

def system(z, col17, mod17):
    T11 = S3 + S5 + [12, 13, 14]
    T13 = S3 + S5 + [z]
    cols = [col_single(3, S3), col_single(5, S5), col_single(7, S7), col_big(11, T11), col_big(13, T13), col17]
    mods = [3, 5, 7, 11, 13, mod17]
    n = 1
    for x in mods:
        n *= x
    return n, [crt([c[j] for c in cols], mods) for j in range(M)]

def count(n, B):
    allbad, Z17 = set(), set()
    for d in divisors(n):
        s = set(bad_at(B, d).tolist())
        allbad |= s
        fd = factorize(d)
        if fd and max(fd) == 17 and all(is_live(B, p, a) for p, a in fd.items()):
            Z17 |= s
    return 2 * len(allbad), 2 * len(Z17)

def describe17(B, n):
    a = factorize(n)[17]
    out = []
    for lev in range(1, a + 1):
        out.append(f"modulo 17^{lev}: sizes {sorted((len(v) for v in classes(B, 17 ** lev).values()), reverse=True)}, live: {is_live(B, 17, lev)}")
    return "; ".join(out)

cases = []
# level 1: ((3,1^16); 0) and ((2,2,1^15); 0)
c = col_big(17, [16, 17, 18]); cases.append(("((3,1^16); 0), class of three {16,17,18}", c, 17, 6))
c = col_big(17, [0, 17, 18]); cases.append(("((3,1^16); 0), class of three {0,17,18}", c, 17, 6))
c = [None] * M
c[17] = c[18] = 0; c[15] = c[16] = 1
r = 2
for j in range(M):
    if c[j] is None:
        c[j] = r; r += 1
cases.append(("((2,2,1^15); 0)", c, 17, 0))
# level 2: ((1^17); 2)
for pair in ([17, 18], [0, 1], [6, 7], [2, 12], [0, 6], [15, 16], [12, 15]):
    for kind, r1, r2, exp in (("one class modulo 289", 52, 52, 4), ("two classes modulo 289 inside one class modulo 17", 52, 86, 0),
                              ("two classes modulo 17", 52, 2, 0)):
        c = [None] * M
        c[pair[0]], c[pair[1]] = r1, r2
        t = 0
        for j in range(M):
            if c[j] is None:
                c[j] = 17 * t; t += 1
        assert t == 17
        cases.append((f"((1^17); 2), outside elements {pair} in {kind}", c, 289, exp))
# level 2: ((2,1^16); 1)
c = [None] * M
c[18] = 52; c[16] = c[17] = 0
t = 1
for j in range(M):
    if c[j] is None:
        c[j] = 17 * t; t += 1
assert t == 17
cases.append(("((2,1^16); 1), outside element 18", c, 289, 0))

bad_rows = 0
for name, c17, mod17, exp in cases:
    for z, viii in ((15, True), (12, False)):
        n, B = system(z, c17, mod17)
        cnt, z17 = count(n, B)
        want = 65520 + exp - 2 * (not viii)
        ok = (z17 == exp and cnt == want)
        bad_rows += not ok
        print(f"{name}; (viii) {'holds' if viii else 'fails'}: n = {n}; {describe17(B, n)}; |Z_17| = {z17} (predicted {exp}); count = {cnt} (formula {want}); {'as predicted' if ok else 'DIFFERS'}")
print("systems:", 2 * len(cases), "; rows that differ:", bad_rows)
