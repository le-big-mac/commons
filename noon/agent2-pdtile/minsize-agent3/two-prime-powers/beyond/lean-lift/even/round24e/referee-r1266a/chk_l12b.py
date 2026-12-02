# Referee's built families for the clauses of Lemma L12 that random multisets do not reach:
#  x332: X (8,2,2) whose class of eight is (3,3,2) with O(X_8) on TWO levels (needs 5 in the modulus);
#  x75 : X (7,5) with signings of O* at a level strictly between j_X and l (the kind (N) of the class of five);
#  t12 : T12's multiset with 1078 bad signings (o* = 146 for (8,2,2)).
# The checks are those of chk_l12.py (its function check), loaded from its source without its last line.
# usage: chk_l12b.py N COUNT SEED     (N = 3^K * 5 or 3^K * 35, K >= 4)
import sys, random
src = open('chk_l12.py').read().rstrip()
assert src.endswith('main()')
exec(compile(src[:-len('main()')], 'chk_l12.py', 'exec'))

def build332(K, rng):
    jX = rng.choice([1, 2]) if K >= 5 else 1
    dP, dQ, d8 = rng.sample(range(3), 3)
    j8 = min(jX + rng.choice([1, 1, 2]), K - 1)
    a, b, c = rng.sample(range(3), 3)
    t1 = rng.randint(j8 + 1, K)
    t2 = t1 if rng.random() < 0.7 else rng.randint(j8 + 1, K)
    base8 = d8 * 3 ** (jX - 1)
    r3 = [dP * 3 ** (jX - 1)] * 2 + [dQ * 3 ** (jX - 1)] * 2
    C3 = [base8 + a * 3 ** (j8 - 1) + s * 3 ** (t1 - 1) for s in range(3)]
    C3b = [base8 + b * 3 ** (j8 - 1) + s * 3 ** (t2 - 1) for s in range(3)]
    Q = [base8 + c * 3 ** (j8 - 1)] * 2
    r3 += C3 + C3b + Q
    tri = rng.sample(range(5), 5)
    r5 = [rng.randrange(5), rng.randrange(5)]
    r5 = [r5[0], r5[0], r5[1], r5[1]] if rng.random() < 0.7 else [rng.randrange(5) for _ in range(4)]
    p2 = tri[:3][:]
    if rng.random() < 0.3:
        rng.shuffle(p2)
    r5 += tri[:3] + p2 + tri[3:]
    if rng.random() < 0.2:
        r5[rng.randrange(12)] = rng.randrange(5)
    return r3, r5

def build75(K, rng):
    jX = 1 if K == 4 else rng.choice([1, 2])
    d7, d5 = rng.sample(range(3), 2)
    j7 = jX + 1
    v = j7 + 1
    j5 = rng.randint(v + 1, K)
    b7 = d7 * 3 ** (jX - 1)
    b5 = d5 * 3 ** (jX - 1)
    a, b, c = rng.sample(range(3), 3)
    C = [b7 + a * 3 ** (j7 - 1) + s * 3 ** (v - 1) for s in range(3)]
    A = [b7 + b * 3 ** (j7 - 1)] * 2
    Bp = [b7 + c * 3 ** (j7 - 1)] * 2
    if rng.random() < 0.6 or j5 == K:
        X5 = [b5, b5, b5, b5 + 3 ** (j5 - 1), b5 + 2 * 3 ** (j5 - 1)]          # (3,1,1) at level j5
    else:
        t = rng.randint(j5 + 1, K)                                           # (3,2), the three parted at level t
        X5 = [b5 + s * 3 ** (t - 1) for s in range(3)] + [b5 + 3 ** (j5 - 1)] * 2
    r3 = C + A + Bp + X5
    c0 = rng.randrange(5)
    r5 = [c0] * 3 + [rng.randrange(5)] * 2 + [rng.randrange(5)] * 2 + rng.sample(range(5), 5)
    if rng.random() < 0.2:
        r5[rng.randrange(12)] = rng.randrange(5)
    return r3, r5

def main2():
    n, count, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    K = v3(n); q3 = 3 ** K; m = n // q3
    assert m % 5 == 0 and K >= 4
    rest = m // 5
    def mk(r3, r5):
        out = []
        pool = [rng.randrange(rest) for _ in range(rng.choice([1, 1, 2]))] if rest > 1 else [0]
        for a, c in zip(r3, r5):
            rm = c if rest == 1 else crt(c, 5, rng.choice(pool), rest)
            out.append(crt(a, q3, rm, m))
        return out
    kinds = collections.Counter()
    for it in range(count):
        if it % 2 == 0:
            r3, r5 = build332(K, rng); kinds["x332"] += 1
        else:
            r3, r5 = build75(K, rng); kinds["x75"] += 1
        check(mk(r3, r5), n)
    # T12's multiset, on Z_45 residues lifted: residue modulo 9 kept modulo 3^K, residue modulo 5 kept
    T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
    before = dict(mx[(8, 2, 2)])
    Xt = [crt(t % 9, q3, (t % 5) if rest == 1 else crt(t % 5, 5, 0, rest), m) for t in T12]
    a = An(Xt, n)
    print("T12's multiset lifted to Z_%d: %s: 3-split %s, |O*| = %d, at j_X: %d, n' = %d, alpha by level: %s" % (
        n, Xt, a.split, int(a.Ostar.sum()), int((a.Ostar & (a.mu == a.j)).sum()), int(a.Nprime.sum()), [a.alpha(v) for v in range(1, K + 1)]))
    check(Xt, n)
    print("Lemma L12, referee's built families, Z_%d, seed %d: %s and T12's multiset" % (n, seed, dict(kinds)))
    print("   clause failures: %d" % len(fails))
    for f in fails[:12]:
        print("   FAIL", f)
    for s in [(8, 2, 2), (7, 5)] + [t for t in seen if t not in ((8, 2, 2), (7, 5))]:
        if seen[s]:
            print("   %-10s %6d multisets; largest values met: %s" % (s, seen[s], dict(mx[s])))
    print("   clauses asserted (name: times):")
    for k_, v_ in sorted(clause_hits.items()):
        print("      %s: %d" % (k_, v_))

main2()
