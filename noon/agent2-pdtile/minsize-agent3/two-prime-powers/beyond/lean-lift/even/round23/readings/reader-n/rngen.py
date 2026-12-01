# Builds multisets of twenty-three elements with the structures of the ten conditions (i) to (x), by the Chinese remainder
# theorem, with what the conditions leave free (and what (ix), (x) forbid) given as parameters.  Reader of section 38's numbers.
import random
from math import comb


def crt(res_mod):
    """res_mod: list of (residue, modulus), moduli pairwise coprime"""
    x, M = 0, 1
    for r, m in res_mod:
        # solve x + M*t = r (mod m)
        t = ((r - x) * pow(M, -1, m)) % m
        x += M * t
        M *= m
    return x, M


def build(rng, a=0, b=0, s3=1, h=0, hy=None, t17="any", with23=False, levels=None, n5in19=None):
    """a = |T_13 meet S_7|, b = [y in T_13], s3 = |T_19 meet S_3|, h = |T_19 meet (S_7 u {y})|,
    hy: whether y is among the h (None: random when possible), t17: kind of the seventh element of T_17,
    levels: dict prime -> 1 or 2 (the level at which the structure of that prime stands).
    returns (B, n, info)"""
    levels = levels or {}
    perm = list(range(23))
    rng.shuffle(perm)
    S3, S5, S7, y, R = perm[:2], perm[2:6], perm[6:12], perm[12], perm[13:]
    Y = S7 + [y]
    # T_13
    assert 0 <= a <= 5 and b in (0, 1) and a + b <= 5
    Z = rng.sample(S7, a) + ([y] if b else []) + rng.sample(R, 5 - a - b)
    T13 = S3 + S5 + Z
    # T_17
    others = [x for x in perm if x not in S3 + S5]
    kinds = {"S7": S7, "y": [y], "R13": [x for x in R if x in Z], "Rnot13": [x for x in R if x not in Z], "any": others}
    pool = kinds[t17] or others
    T17 = S3 + S5 + [rng.choice(pool)]
    # T_19
    assert 0 <= s3 <= 2 and 0 <= h <= 5 and s3 + h <= 5
    if hy is None:
        hy = rng.random() < 0.5 if 0 < h < 7 else False
    if h == 0:
        hy = False
    fromY = ([y] if hy else []) + rng.sample(S7, h - (1 if hy else 0))
    rest = 5 - s3 - h
    pool2 = S5 + R
    if n5in19 is None:
        fill = rng.sample(pool2, rest)
    else:
        k5 = min(n5in19, rest, 4)
        fill = rng.sample(S5, k5) + rng.sample(R, rest - k5)
    T19 = rng.sample(S3, s3) + fromY + fill
    T11 = S3 + S5 + S7 + [y]
    classes = {3: ([x for x in perm if x not in S3]), 5: [x for x in perm if x not in S5], 7: [x for x in perm if x not in S7],
               11: T11, 13: T13, 17: T17, 19: T19}
    resmods = [[] for _ in range(23)]
    n = 1
    primes = [3, 5, 7, 11, 13, 17, 19] + ([23] if with23 else [])
    for p in primes:
        if p == 23:
            digits = list(range(23))
            rng.shuffle(digits)
            digit = {x: digits[i] for i, x in enumerate(range(23))}
        else:
            big = classes[p]
            singles = [x for x in range(23) if x not in big]
            assert len(singles) == p - 1, (p, len(singles))
            vals = list(range(p))
            rng.shuffle(vals)
            digit = {x: vals[0] for x in big}
            for i, x in enumerate(singles):
                digit[x] = vals[1 + i]
        lev = levels.get(p, 1)
        if lev == 1:
            for x in range(23):
                resmods[x].append((digit[x], p))
            n *= p
        else:
            c = rng.randrange(p)
            for x in range(23):
                resmods[x].append((c + p * digit[x], p * p))
            n *= p * p
    B = []
    for x in range(23):
        v, M = crt(resmods[x])
        assert M == n
        B.append(v)
    shift = rng.randrange(n)
    B = [(v + shift) % n for v in B]
    j = a + b
    S3inT19 = 1 if s3 == 2 else 0
    formula = 947100 - 2 * (comb(j, 2) + comb(j, 3) + 2 * b + S3inT19 + comb(h, 2))
    info = dict(S3=S3, S5=S5, S7=S7, y=y, R=R, T13=T13, T17=T17, T19=T19, a=a, b=b, j=j, s3=s3, h=h, hy=hy, formula=formula,
                ten=(b == 0 and a <= 1 and s3 <= 1 and h <= 1))
    return B, n, info
