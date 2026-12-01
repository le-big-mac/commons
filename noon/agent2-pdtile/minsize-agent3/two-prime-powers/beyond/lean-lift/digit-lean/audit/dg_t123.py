# Audit test of the first three statements (badAt_congr, badAt_add_left_iff, badAt_mul_left_iff): every signing of
# every family, exact integer polynomial division.  usage: dg_t123.py exh | rand SEED COUNT
import sys, random, itertools
from math import gcd
import numpy as np
from dg_lib import bad_vec, bad_long, lean_div, phi_poly, poly_divmod

mode = sys.argv[1]
C = {}


def add(key, n=1):
    C[key] = C.get(key, 0) + n


first = {}


def note(key, what):
    if key not in first:
        first[key] = what


def same(a, b):
    return bool((a == b).all())


def check_family(e, rng, dmax, extra_ds):
    m = len(e)
    nsig = 1 << m
    add('families')
    add('signings', nsig)
    ds = list(range(0, dmax + 1)) + extra_ds
    base = {}

    def B(d):
        if d not in base:
            base[d] = bad_vec(e, d)
        return base[d]

    for d in ds:
        bd = B(d)
        # cross-check of the fast remainder against one long division of the whole mask, on a sample
        if m and rng.random() < 0.02:
            i = rng.randrange(nsig)
            add('longdiv_compared')
            if bad_long(e, i, d) != bool(bd[i]):
                add('longdiv_MISMATCH')
        # ---- statement 1: exponents equal modulo d (Lean: x % 0 = x) ----
        variants = []
        if d == 0:
            variants.append(list(e))
        else:
            variants.append([a % d for a in e])
            variants.append([a % d + d * rng.randrange(0, 4) for a in e])
            variants.append([a + d * rng.randrange(0, 3) for a in e])
        for e2 in variants:
            assert all((a % d if d else a) == (b % d if d else b) for a, b in zip(e, e2))
            add('S1_checks')
            add('S1_signing_checks', nsig)
            add('S1_checks_d0' if d == 0 else ('S1_checks_d1' if d == 1 else 'S1_checks_d>=2'))
            if not same(bd, bad_vec(e2, d)):
                add('S1_FAIL')
                note('S1_FAIL', (e, e2, d))
        # false variant of 1: equal modulo a proper divisor d2 of d only (d >= 2), or modulo d+1
        if d >= 2 and m >= 1:
            pd = [t for t in range(1, d) if d % t == 0]
            d2 = rng.choice(pd)
            e2 = [a + d2 * rng.randrange(0, d // d2) for a in e]
            add('V1a_checks')
            if not same(bd, bad_vec(e2, d)):
                add('V1a_fails(equal modulo a proper divisor of d)')
                note('V1a', (e, e2, d, d2))
            e3 = [a + (d + 1) * rng.randrange(0, 3) for a in e]
            add('V1b_checks')
            if not same(bd, bad_vec(e3, d)):
                add('V1b_fails(equal modulo d+1)')
                note('V1b', (e, e3, d))
        # ---- statement 2: c + e ----
        for c in list(range(0, 9)) + [rng.randrange(9, 400)]:
            add('S2_checks')
            add('S2_signing_checks', nsig)
            add('S2_checks_d0' if d == 0 else 'S2_checks_d>=1')
            if not same(bd, bad_vec([c + a for a in e], d)):
                add('S2_FAIL')
                note('S2_FAIL', (e, c, d))
            # false variant of 2: c added to the first element only
            if m >= 2 and c >= 1:
                add('V2_checks')
                if not same(bd, bad_vec([c + e[0]] + list(e[1:]), d)):
                    add('V2_fails(c added to one element only)')
                    note('V2', (e, c, d))
        # ---- statement 3: m * e against d / gcd d m (Lean division: x / 0 = 0) ----
        for mm in range(0, 13):
            lhs = bad_vec([mm * a for a in e], d)
            g = gcd(d, mm)
            rhs = B(lean_div(d, g))
            if mm >= 1 and d >= 1:
                key = 'S3'
            elif mm == 0 and d >= 1:
                key = 'S3x_m0'
            elif mm >= 1 and d == 0:
                key = 'S3x_d0'
            else:
                key = 'S3x_m0_d0'
            add(key + '_checks')
            add(key + '_signing_checks', nsig)
            if key == 'S3':
                add('S3_checks_gcd>1' if g > 1 else 'S3_checks_gcd=1')
                if mm == 1:
                    add('S3_checks_m1')
                if d == 1:
                    add('S3_checks_d1')
            if not same(lhs, rhs):
                add(key + '_FAIL')
                note(key + '_FAIL', (e, mm, d))
            if key == 'S3':
                # false variants of 3: d in place of d / gcd d m; d / m in place of it; d / gcd with m and e swapped
                add('V3_checks')
                if not same(lhs, bd):
                    add('V3a_fails(d in place of d/gcd)')
                    note('V3a', (e, mm, d))
                if not same(lhs, B(lean_div(d, mm))):
                    add('V3b_fails(d/m in place of d/gcd)')
                    note('V3b', (e, mm, d))
                if not same(lhs, B(g)):
                    add('V3c_fails(gcd d m in place of d/gcd)')
                    note('V3c', (e, mm, d))


if mode == 'exh':
    rng = random.Random(1)
    top, msize, dmax = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    for m in range(0, msize + 1):
        for e in itertools.combinations_with_replacement(range(top), m):
            check_family(list(e), rng, dmax, [])
    print('exhaustive: every multiset of at most %d exponents from 0..%d; d = 0..%d; m = 0..12; c = 0..8 and one larger'
          % (msize, top - 1, dmax))
else:
    seed, count = int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    for _ in range(count):
        m = rng.randrange(0, 8)
        top = rng.choice([2, 6, 12, 40, 200])
        e = [rng.randrange(top) for _ in range(m)]
        if m >= 2 and rng.random() < 0.4:
            # structured: unions of progressions with step q (signings bad at divisors of orders related to q)
            q = rng.choice([2, 3, 4, 5, 6, 8, 9, 10, 12, 15])
            e = []
            while len(e) < m:
                a = rng.randrange(60)
                p = rng.choice([2, 3, 5])
                e += [a + t * q for t in range(p)]
            e = e[:m]
        extra = sorted(set(rng.randrange(31, 121) for _ in range(6)))
        check_family(e, rng, 30, extra)
    print('random, seed %d: %d families, 0 to 7 exponents below 2, 6, 12, 40, 200 or progressions; d = 0..30 and 6 of '
          '31..120; m = 0..12; c = 0..8 and one of 9..399' % (seed, count))

for k in sorted(C):
    print('%-48s %d' % (k, C[k]))
for k in sorted(first):
    print('first', k, first[k])
