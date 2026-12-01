# Audit cross-check: the four numbers of the fourth statement counted word for word after the Lean text (signings as
# tuples of Booleans, flipDigit as defined, BadAt by ONE long division of the whole signed mask by Phi_d over the
# integers, the four sets as written), against the fast counter of dg_lib.four_terms.
import itertools, random, sys
from dg_lib import four_terms, divisors, phi_poly, poly_divmod


def P(e, eps):
    co = [0] * (max(e) + 1 if e else 1)
    for a, b in zip(e, eps):
        co[a] += 1 if b else -1
    return co


def BadAt(e, eps, d):
    q, r = poly_divmod(P(e, eps), phi_poly(d))
    return not any(r)


def flipDigit(j, e, eps):
    return tuple((not eps[k]) if e[k] // 2 ** j % 2 == 1 else eps[k] for k in range(len(e)))


def slow(e, j, K, npr):
    m = len(e)
    D, Dn = divisors(2 ** K * npr), divisors(npr)
    T1 = T2 = T3 = T4 = 0
    for eps in itertools.product([False, True], repeat=m):
        fl = flipDigit(j, e, eps)
        if any(BadAt(e, eps, d) for d in D):
            T1 += 1
        if any(BadAt(e, eps, d) for d in Dn) and any(BadAt(e, fl, d) for d in Dn):
            T2 += 1
        if any(BadAt(e, eps, d) for d in Dn):
            T3 += 1
        if any(BadAt(e, eps, d) and BadAt(e, fl, d) for d in Dn):
            T4 += 1
    return T1, T2, T3, T4


cases = [
    ([0, 0, 1, 1, 2, 5], 0, 1, 3),
    ([9, 0, 0, 2, 10, 10, 8, 0], 0, 1, 3),
    ([9, 0, 0, 2, 10, 10, 8, 0], 1, 1, 3),
    ([276, 38, 258, 6, 64, 37, 276, 200], 1, 2, 9),
]
for line in open(sys.argv[1]) if len(sys.argv) > 1 else []:
    line = line.strip()
    if line.startswith('largest T2-T4 with equality'):
        left, right = line.split(') (')
        npr = int(left.split(',')[1])
        t = eval('(' + right)
        e, j, K = t[0], t[1], t[2]
    elif line.startswith('first equality_and'):
        t = eval(line[line.index('('):])
        e, j, K, npr = t[0], t[1], t[2], t[3]
    else:
        continue
    if len(e) <= 9:
        cases.append((e, j, K, npr))
rng = random.Random(41)
for _ in range(250):
    npr = rng.choice([1, 3, 5, 9, 15])
    K = rng.randrange(0, 4)
    j = rng.randrange(0, 4)
    c = rng.randrange(2 ** j)
    m = rng.randrange(0, 7)
    e = [c + 2 ** j * rng.randrange(2 ** max(K - j, 0) * npr * rng.choice([1, 1, 2])) for _ in range(m)]
    cases.append((e, j, K, npr))
bad = 0
for e, j, K, npr in cases:
    s = slow(e, j, K, npr)
    T1, T3, o = four_terms(e, K, npr, [j])
    f = (T1, o[j][0], T3, o[j][1])
    if s != f:
        bad += 1
        print('MISMATCH', e, j, K, npr, s, f)
for e, j, K, npr in cases[:4] + [x for x in cases[4:-250]]:
    s = slow(e, j, K, npr)
    print('word for word:', e, 'j', j, 'K', K, "n'", npr, '(T1, T2, T3, T4) =', s,
          'holds' if s[0] + s[1] <= 2 * s[2] + s[3] else 'FAILS', '; equality' if s[0] + s[1] == 2 * s[2] + s[3] else '')
print('families compared', len(cases), '; signings', sum(2 ** len(c[0]) for c in cases), '; mismatches', bad)
