# Audit test of the fourth statement (card_exists_badAt_add_card_le_of_digit): T1 + T2 <= 2*T3 + T4 with
#   T1 = #{eps | exists d | 2^K n', BadAt e eps d}
#   T2 = #{eps | (exists d | n', BadAt e eps d) and (exists d | n', BadAt e (flipDigit j e eps) d)}
#   T3 = #{eps | exists d | n', BadAt e eps d}
#   T4 = #{eps | exists d | n', BadAt e eps d and BadAt e (flipDigit j e eps) d}
# under the hypothesis: all e_k % 2^j = c.  Every signing of every family; exact integer polynomial division.
# usage: dg_t4.py exh | rand SEED COUNT | built SEED COUNT | even SEED COUNT | nohc SEED COUNT
import sys, random, itertools
from dg_lib import four_terms, divisors, phi_poly, poly_divmod, bad_vec, bad_long

mode = sys.argv[1]
C = {}
first = {}
best = {}


def add(key, n=1):
    C[key] = C.get(key, 0) + n


def note(key, what):
    if key not in first:
        first[key] = what


def rel(j, K):
    return 'j<K' if j < K else ('j=K' if j == K else 'j>K')


def check(e, j, K, npr, pre=None):
    """the statement for a family that satisfies the hypothesis hc at j; also the variants with the twist at j+1, j-1"""
    m = len(e)
    c = e[0] % 2 ** j if m else 0
    assert all(a % 2 ** j == c for a in e)
    tw = [j, j + 1] + ([j - 1] if j >= 1 else [])
    T1, T3, o = pre if pre is not None else four_terms(e, K, npr, tw)
    T2, T4 = o[j]
    add('families')
    add('signings', 1 << m)
    add('families_' + rel(j, K))
    add('families_j=%d' % j)
    add('families_K=%d' % K)
    add('families_m=%02d' % m)
    add('families_n\'=%d' % npr)
    if c:
        add('families_c>0')
    if m and max(e) >= 2 ** K * npr:
        add('families_some_exponent>=2^K*n\'')
    varies = len(set((a // 2 ** j) % 2 for a in e)) == 2
    if varies:
        add('families_digit_j_not_constant')
    if not (T1 + T2 <= 2 * T3 + T4):
        add('FAIL')
        note('FAIL', (e, j, K, npr, T1, T2, T3, T4))
    if T4 > T2:
        add('T4>T2 (should never be)')
    if T1 + T2 == 2 * T3 + T4:
        add('equality')
        if T1 > 0:
            add('equality_T1>0')
        if T2 > T4:
            add('equality_and_T2>T4')
            add('equality_and_T2>T4_j=%d' % j)
            add('equality_and_T2>T4_m=%02d' % m)
            add('equality_and_T2>T4_n\'=%d' % npr)
            if j >= 1:
                note('equality_and_T2>T4_j>=1', (e, j, K, npr, T1, T2, T3, T4))
            if c:
                note('equality_and_T2>T4_c>0', (e, j, K, npr, T1, T2, T3, T4))
            key = ('eq_T2>T4', npr, m)
            if m >= 7 and (key not in best or T2 - T4 > best[key][-1]):
                best[key] = (e, j, K, T1, T2, T3, T4, T2 - T4)
    if T2 > T4:
        add('T2>T4')
        add('T2>T4_' + rel(j, K))
        add('T2>T4_j=%d' % j)
        add('T2>T4_m=%02d' % m)
        add('T2>T4_n\'=%d' % npr)
        if not varies:
            add('T2>T4_with_digit_j_constant (should never be)')
    if rel(j, K) != 'j<K' and T1 != T3:
        add('j>=K_but_T1!=T3 (should never be)')
    if not varies and T1 != T3:
        # all exponents agree modulo 2^(j+1): the true count; the statement gives 2*T3 only
        add('digit_j_constant_and_T1!=T3')
    # the bridge: with e = c + 2^j f, the four numbers are those of f with the parity twist and K - j (n' odd)
    if npr % 2 == 1:
        f = [(a - c) // 2 ** j for a in e]
        assert all(c + 2 ** j * x == a for x, a in zip(f, e))
        F1, F3, fo = four_terms(f, max(K - j, 0), npr, [0])
        add('bridge_checks')
        if (F1, fo[0][0], F3, fo[0][1]) != (T1, T2, T3, T4):
            add('bridge_MISMATCH')
            note('bridge_MISMATCH', (e, j, K, npr, (T1, T2, T3, T4), (F1, fo[0][0], F3, fo[0][1])))
    # variants: the last term left out; the second term counted twice
    add('Vterms_checks')
    if not (T1 + T2 <= 2 * T3):
        add('Vnolast_fails(last term left out)')
        note('Vnolast', (e, j, K, npr, T1, T2, T3, T4))
    if not (T1 + 2 * T2 <= 2 * T3 + T4):
        add('Vdouble_fails(second term counted twice)')
        note('Vdouble', (e, j, K, npr, T1, T2, T3, T4))
    # variant: twist at digit j+1 (hypothesis at j)
    V2, V4 = o[j + 1]
    add('Vup_checks')
    if not (T1 + V2 <= 2 * T3 + V4):
        add('Vup_fails(twist at digit j+1)')
        add('Vup_fails_' + rel(j, K))
        note('Vup', (e, j, K, npr, T1, V2, T3, V4))
    if j >= 1:
        W2, W4 = o[j - 1]
        add('Vdown_checks')
        if not (W2 == T3 and W4 == T3):
            add('Vdown_not_trivial (should never be)')
        if not (T1 + W2 <= 2 * T3 + W4):
            add('Vdown_fails(twist at digit j-1)')
            note('Vdown', (e, j, K, npr, T1, W2, T3, W4))
    # is the bound 2*T3 of Corollary U beaten by the statement, and is the statement exact where U is not
    if T2 > T4 and T1 + T2 == 2 * T3 + T4:
        add('exact_count_given_where_Corollary_U_is_slack')
    return T1, T2, T3, T4


def check_nohc(e, j, K, npr, pre=None):
    """variant: the hypothesis hc dropped (exponents NOT all congruent modulo 2^j), twist at digit j"""
    T1, T3, o = pre if pre is not None else four_terms(e, K, npr, [j])
    T2, T4 = o[j]
    add('Vnohc_checks')
    add('Vnohc_checks_' + rel(j, K))
    if not (T1 + T2 <= 2 * T3 + T4):
        add('Vnohc_fails(hc dropped)')
        add('Vnohc_fails_' + rel(j, K))
        note('Vnohc', (e, j, K, npr, T1, T2, T3, T4))


def poly_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for k, y in enumerate(b):
            r[i + k] += x * y
    return r


def rand_f(rng, m, npr, Kf):
    """m exponents f, in one of several ways; Kf = number of binary digits of f that matter"""
    N = 2 ** Kf * npr
    w = rng.random()
    if w < 0.3:
        return [rng.randrange(N) for _ in range(m)]
    if w < 0.45:
        return [rng.randrange(3 * N + 5) for _ in range(m)]
    if w < 0.7:
        pool = [rng.randrange(N) for _ in range(rng.randrange(1, 5))]
        return [rng.choice(pool) for _ in range(m)]
    # unions of cosets of subgroups of Z_N (signings bad at the primes of n' and at 2)
    f = []
    ps = [p for p in divisors(N) if p in (2, 3, 5, 7)]
    while len(f) < m:
        a = rng.randrange(N)
        if ps:
            p = rng.choice(ps)
            f += [(a + t * (N // p)) % N + N * rng.randrange(0, 2) * rng.randrange(0, 2) for t in range(p)]
        else:
            f.append(a)
    rng.shuffle(f)
    return f[:m]


if mode == 'exheven':
    lst = [(2, 0, 6), (2, 1, 6), (2, 2, 5), (2, 3, 4), (4, 0, 6), (4, 1, 5), (4, 2, 4), (6, 0, 5), (6, 1, 4), (6, 2, 3),
           (8, 0, 5), (8, 1, 4), (10, 1, 4), (12, 0, 4), (12, 1, 3), (18, 1, 3)]
    for npr, K, msize in lst:
        n = 2 ** K * npr
        for m in range(0, msize + 1):
            for e in itertools.combinations_with_replacement(range(n), m):
                e = list(e)
                pre = four_terms(e, K, npr, list(range(0, 7)))
                add('exhaustive_multisets')
                for j in range(0, 6):
                    if len(set(a % 2 ** j for a in e)) <= 1:
                        check(e, j, K, npr, pre)
    print('exhaustive, n\' EVEN: every multiset of at most msize exponents from 0..2^K n\' - 1, every j = 0..5 for which')
    print('all exponents agree modulo 2^j; (n\', K, msize) =', lst)
elif mode == 'exh':
    # every multiset of at most msize exponents from 0..2^K n' - 1, and every j from 0 to 5 for which hc holds
    lst = [(1, 0, 6), (1, 1, 6), (1, 2, 6), (1, 3, 5), (1, 4, 4), (3, 0, 6), (3, 1, 6), (3, 2, 5), (3, 3, 4), (3, 4, 3),
           (5, 0, 5), (5, 1, 5), (5, 2, 4), (5, 3, 3), (7, 1, 4), (7, 2, 3), (9, 0, 4), (9, 1, 4), (9, 2, 3), (15, 1, 3),
           (15, 2, 3)]
    for npr, K, msize in lst:
        n = 2 ** K * npr
        for m in range(0, msize + 1):
            for e in itertools.combinations_with_replacement(range(n), m):
                e = list(e)
                pre = four_terms(e, K, npr, list(range(0, 7)))
                add('exhaustive_multisets')
                for j in range(0, 6):
                    if len(set(a % 2 ** j for a in e)) <= 1:
                        check(e, j, K, npr, pre)
                    else:
                        check_nohc(e, j, K, npr, pre)
    print('exhaustive: every multiset of at most msize exponents from 0..2^K n\' - 1, every j = 0..5 for which all')
    print('exponents agree modulo 2^j (the others go to the variant "hc dropped"); (n\', K, msize) =', lst)
elif mode in ('rand', 'even'):
    seed, count = int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    ns = [1, 3, 5, 7, 9, 15, 21, 25, 27, 35, 45] if mode == 'rand' else [2, 4, 6, 8, 10, 12, 18, 20, 30]
    for _ in range(count):
        npr = rng.choice(ns)
        K = rng.randrange(0, 5) if mode == 'rand' else rng.randrange(0, 4)
        j = rng.randrange(0, 5)
        c = rng.randrange(2 ** j) if rng.random() < 0.7 else 0
        m = rng.randrange(0, 11) if npr * 2 ** K <= 200 else rng.randrange(0, 9)
        f = rand_f(rng, m, npr, max(K - j, 0) + (1 if mode == 'even' else 0))
        e = [c + 2 ** j * a for a in f]
        if m and max(e) > 9000:
            e = [c + 2 ** j * (a % (2 ** max(K - j, 0) * npr)) for a in f]
        check(e, j, K, npr)
    print('%s, seed %d: %d families; n\' in %s; K = 0..%d; j = 0..4; c < 2^j; 0 to 10 elements'
          % (mode, seed, count, ns, 4 if mode == 'rand' else 3))
elif mode == 'nohc':
    seed, count = int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    for _ in range(count):
        npr = rng.choice([1, 3, 5, 9, 15, 21])
        K = rng.randrange(1, 5)
        j = rng.randrange(1, 5)
        m = rng.randrange(2, 10)
        f = rand_f(rng, m, npr, max(K - j, 0))
        g = rand_f(rng, m, npr, K)
        e = [(b % 2 ** j) + 2 ** j * a for a, b in zip(f, g)]
        if len(set(a % 2 ** j for a in e)) <= 1:
            continue
        check_nohc(e, j, K, npr)
    print('hc dropped, seed %d: families with exponents NOT all congruent modulo 2^j, j = 1..4, K = 1..4' % seed)
elif mode == 'built':
    # families built so that some signing is bad at a | n' and its twist at digit j is bad at b | n', a != b:
    # the signed mask of f is X^t * Phi_a(X^u) * Phi_2b(X^u) (plus free elements), and e = c + 2^j * f.
    seed, count = int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    made = 0
    while made < count:
        npr = rng.choice([3, 9, 15, 21])
        dv = divisors(npr)
        a, b = rng.sample(dv, 2)
        q = poly_mul(phi_poly(a), phi_poly(2 * b))
        size = sum(abs(x) for x in q)
        if size > 10:
            continue
        paired = rng.random() < 0.8
        if paired:
            ms = [x for x in range(max(size, 7), 11) if (x - size) % 2 == 0]
            if not ms:
                continue
            m = rng.choice(ms)
        else:
            m = rng.randrange(max(size, 7), 11)
        j = rng.randrange(0, 5)
        K = rng.randrange(j + 1, 6) if rng.random() < 0.9 else rng.randrange(0, j + 1)
        if K > 4:
            K = 4
        N2 = 2 * npr
        u = rng.choice([x for x in range(1, N2) if all(x % p for p in (2, 3, 5, 7) if N2 % p == 0)])
        t = rng.randrange(N2)
        f = []
        for i, x in enumerate(q):
            f += [(u * i + t) % N2] * abs(x)
        while len(f) < m:
            if paired:
                y = rng.randrange(N2)
                f += [y, y]
            else:
                f.append(rng.choice(f) if rng.random() < 0.5 else rng.randrange(N2))
        rng.shuffle(f)
        lift = 2 ** max(K - j - 1, 0)
        f = [x + N2 * rng.randrange(lift) for x in f]
        if rng.random() < 0.15:
            f = [x + 2 * lift * N2 * rng.randrange(0, 3) for x in f]
        c = rng.randrange(2 ** j)
        e = [c + 2 ** j * x for x in f]
        if max(e) > 9000:
            continue
        check(e, j, K, npr)
        made += 1
    print('built, seed %d: %d families of 7 to 10 elements on n\' = 3, 9, 15, 21; j = 0..4; K = 0..4 (mostly K > j)'
          % (seed, count))

for k in sorted(C):
    print('%-52s %d' % (k, C[k]))
for k in sorted(first):
    print('first', k, first[k])
for k in sorted(best):
    print('largest T2-T4 with equality', k, best[k])
