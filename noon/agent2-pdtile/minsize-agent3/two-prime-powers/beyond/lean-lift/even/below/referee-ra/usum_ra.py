"""Referee's recomputation of Statement 3 of role R: U(m), T3 against T1, in exact fractions.
Own listing of the patterns (recursive over the primes, not the author's program)."""
from fractions import Fraction as Fr
from math import comb
import sys

def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

def c_plain(r):
    assert r >= 1
    return Fr(comb(r, r // 2), 2 ** r)

def c_star(r):          # root/three: 1/2 for r <= 0
    return c_plain(r) if r >= 1 else Fr(1, 2)

def c_circ(r):          # root/one: 1 for r <= 0
    return c_plain(r) if r >= 1 else Fr(1)

def patterns(m, with3=False):
    """all patterns (dict prime -> rank) with need <= m; primes >= 5 unless with3."""
    ps = [p for p in primes_upto(m) if p % 2 == 1 and (with3 or p != 3)]
    out = []
    def rec(i, cur):
        if i == len(ps):
            if cur:
                q = max(cur)
                s = max((j - 1) * (p - 1) for p, j in cur.items())
                need = q + 2 * s
                if len(cur) >= 2 and s == 0:
                    need = q + 1
                if need <= m:
                    out.append((dict(cur), q, s, need))
            return
        p = ps[i]
        rec(i + 1, cur)
        j = 1
        while p + 2 * (j - 1) * (p - 1) <= m:      # a necessary condition: q >= p, s >= (j-1)(p-1)
            cur[p] = j
            rec(i + 1, cur)
            j += 1
        if p in cur:
            del cur[p]
    rec(0, {})
    return out

def T3(pat, q, s, m):
    kap = s + q - 1
    kp = kap if len(pat) == 1 else kap + 1
    return Fr(1, 2 ** (kp - 1)) * c_star(m - 2 * kp + 2)

def gamma(m, N):
    best = Fr(0)
    for r in range(1, (m - 1) // 2 + 1):
        v = 2 * c_circ(r) * c_circ(max(m - 2 * r, r) - 2 * (N - 3))
        if v > best:
            best = v
    return best

def T1(pat, q, s, m):
    N = s + q
    return Fr(1, 2 ** (N - 2)) * gamma(m, N)

claimed = [2, 10, 36, 130, 494, 1780, 6370, 23750, 88876, 330946, 1241204, 4664560, 17713138,
           67629926, 259283380, 996494992, 3844076506, 14857376820]
claimed_npat = [1, 2, 3, 4, 9, 17, 18, 39, 75, 81, 158, 177, 197, 400, 679, 767, 941, 1679]
NU = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1202, 17: 4448, 19: 16668, 21: 62838, 23: 240278}

ok = True
gcache = {}
for idx, m in enumerate(range(5, 41, 2)):
    pats = patterns(m)
    tot3 = Fr(0); tot1 = Fr(0); totmin = Fr(0)
    strict = 0; t1smaller = 0; equal = 0
    for pat, q, s, need in pats:
        a = T3(pat, q, s, m)
        key = (m, s + q)
        if key not in gcache:
            gcache[key] = Fr(1, 2 ** (s + q - 2)) * gamma(m, s + q)
        b = gcache[key]
        tot3 += a; tot1 += b; totmin += min(a, b)
        if a < b: strict += 1
        elif a == b: equal += 1
        else: t1smaller += 1
    U = (2 ** m * tot3).numerator // (2 ** m * tot3).denominator
    line = "m=%d patterns=%d U=%d claimed=%d claimed_patterns=%d  T3<T1:%d T3=T1:%d T1<T3:%d  sum_min==sum_T3:%s" % (
        m, len(pats), U, claimed[idx], claimed_npat[idx], strict, equal, t1smaller, totmin == tot3)
    if m in NU:
        line += "  NU=%d U>=NU:%s" % (NU[m], U >= NU[m])
        ok &= U >= NU[m]
    line += "  U/M=%.4f" % (U / comb(m, m // 2))
    print(line)
    ok &= (U == claimed[idx]) and (len(pats) == claimed_npat[idx]) and t1smaller == 0 and totmin == tot3
    assert U == claimed[idx], (m, U)
    assert len(pats) == claimed_npat[idx], (m, len(pats))
    assert t1smaller == 0

# R3's own Psi(m) for odd m (all patterns, 3 included) as a check of my listing against R3's printed fractions
psi_r3 = {1: Fr(0), 3: Fr(1, 4), 5: Fr(1, 4), 7: Fr(21, 64), 9: Fr(79, 256), 11: Fr(299, 1024), 13: Fr(1129, 4096),
          15: Fr(2095, 8192), 17: Fr(3855, 16384), 19: Fr(57769, 262144)}
for m in sorted(psi_r3):
    pats = patterns(m, with3=True)
    tot = sum((T3(pat, q, s, m) for pat, q, s, need in pats), Fr(0))
    print("Psi(%d) mine=%s R3=%s equal=%s" % (m, tot, psi_r3[m], tot == psi_r3[m]))
    assert tot == psi_r3[m]

# T3 <= T1 for every pattern (3 included) and every m from 3 to 60, both parities
viol = 0; cases = 0; eqs = 0
for m in range(3, 61):
    for pat, q, s, need in patterns(m, with3=True):
        a = T3(pat, q, s, m); b = T1(pat, q, s, m)
        cases += 1
        if a > b: viol += 1
        if a == b: eqs += 1
print("T3<=T1, all patterns with need<=m (3 included), m=3..60, both parities: cases=%d, T3>T1: %d, equal: %d" % (cases, viol, eqs))
assert viol == 0
# even m: the same sum (the text's remark), printed only
for m in range(6, 26, 2):
    pats = patterns(m)
    tot3 = sum((T3(pat, q, s, m) for pat, q, s, need in pats), Fr(0))
    v = 2 ** m * tot3
    print("even m=%d: floor(2^m * sum T3, prime to 3)=%d" % (m, v.numerator // v.denominator))
print("ALL ASSERTED:", ok)
