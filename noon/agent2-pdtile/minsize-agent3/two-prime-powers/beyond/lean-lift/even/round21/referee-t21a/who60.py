# Referee's test of what follows for the count 248460 (not claimed by the text):
# systems with the single structures at 3, 5, 7 (twelve different single elements), (v) and (vi) of Theorem 2, and
#   family A: (vii), (viii)                              -> 248462 - j(j+1) - 2h      (h = |T_19 n Y|)
#   family B: (viii), 17 at ((3,3,1^15); 0)              -> 248460 - j(j+1) - 2h
#   family C: (vii), 19 at ((1^19); 2), one outside class -> 248460 - j(j+1) - 2h'    (h' = |U_19 n Y|)
#   family D: (vii), 19 at ((1^19); 2), two outside classes of one element -> 248456 - j(j+1)   (Z_19 empty)
# Each multiset also goes through every assertion of chkm.one (Propositions M1, M2).
# usage: who60.py SEED SECONDS
import sys, time, random
from collections import Counter
import chkm

M = 21


def system(rng, fam):
    items = list(range(M))
    rng.shuffle(items)
    S3, S5, S7, K = items[:2], items[2:6], items[6:12], items[12:]
    others = S7 + K
    Y = rng.sample(others, 5)
    T11 = S3 + S5 + Y
    # Z with a chosen overlap with T_11
    j = rng.choice([0, 0, 0, 1, 1, 2, 3])
    notY = [b for b in others if b not in Y]
    Z = rng.sample(Y, j) + rng.sample(notY, 3 - j)
    T13 = S3 + S5 + Z
    res = {}
    res[3] = (3, [0 if b not in S3 else 1 + S3.index(b) for b in range(M)])
    res[5] = (5, [0 if b not in S5 else 1 + S5.index(b) for b in range(M)])
    res[7] = (7, [0 if b not in S7 else 1 + S7.index(b) for b in range(M)])

    def one_class(q, T):
        rest = [b for b in range(M) if b not in T]
        assert len(rest) == q - 1
        return (q, [0 if b in T else 1 + rest.index(b) for b in range(M)])
    res[11] = one_class(11, T11)
    res[13] = one_class(13, T13)
    hk = rng.choice([0, 0, 1, 1, 2])
    if fam in ('A', 'C', 'D'):
        res[17] = one_class(17, rng.sample(range(M), 5))
    else:
        six = rng.sample(range(M), 6)
        rest = [b for b in range(M) if b not in six]
        res[17] = (17, [0 if b in six[:3] else 1 if b in six[3:] else 2 + rest.index(b) for b in range(M)])
    if fam in ('A', 'B'):
        hk = min(hk, 3)
        T19 = rng.sample(Y, hk) + rng.sample([b for b in range(M) if b not in Y], 3 - hk)
        res[19] = one_class(19, T19)
        h = len(set(T19) & set(Y))
    else:
        U = rng.sample(Y, hk) + rng.sample([b for b in range(M) if b not in Y], 2 - hk)
        rest = [b for b in range(M) if b not in U]
        # modulo 361: the nineteen others in one class modulo 19 with nineteen different second digits; the two outside
        # in another class modulo 19, with one second digit (family C) or two (family D)
        r = [0] * M
        for b in range(M):
            if b in U:
                r[b] = 1 + 19 * (5 if fam == 'C' else 5 + U.index(b))
            else:
                r[b] = 0 + 19 * rest.index(b)
        res[19] = (361, r)
        h = len(set(U) & set(Y))
    B = []
    n = 1
    for b in range(M):
        x, n = chkm.crt([(res[p][0], res[p][1][b]) for p in sorted(res)])
        B.append(x)
    sh = rng.randrange(n)
    return [(x + sh) % n for x in B], n, j, h


if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rng = random.Random(seed)
    st = Counter()
    seen = Counter()
    t0 = time.time()
    ex60 = {}
    while time.time() - t0 < secs:
        fam = rng.choice('ABCD')
        B, n, j, h = system(rng, fam)
        cnt = chkm.one(B, n, st)
        want = {'A': 248462 - j * (j + 1) - 2 * h, 'B': 248460 - j * (j + 1) - 2 * h, 'C': 248460 - j * (j + 1) - 2 * h,
                'D': 248456 - j * (j + 1)}[fam]
        chkm.check(cnt == want, "the count of family " + fam, (B, n, j, h, cnt, want))
        seen[(fam, j, h)] += 1
        if cnt == 248460 and fam not in ex60:
            ex60[fam] = (B, n, j, h)
        if cnt == 248460:
            st['count 248460 in family ' + fam] += 1
            chkm.check((fam == 'A' and (j, h) in ((1, 0), (0, 1))) or (fam in 'BC' and j == 0 and h == 0), "248460 outside the list", (B, n, fam, j, h))
    print("seed %d, %.0f s: systems: %d; failures: %d; in every one the exact count equals the formula of its family (asserted), and every assertion of chkm.one holds" % (seed, time.time() - t0, st['multisets'], len(chkm.FAILS)))
    print("  (family, j, h or h') met:", sorted(seen.items()))
    for k in sorted(st):
        if k.startswith('count') or k.startswith('max'):
            print("  %s: %d" % (k, st[k]))
    for fam in sorted(ex60):
        print("  a system of family %s with 248460: %s on Z_%d (j = %d, h = %d)" % ((fam,) + ex60[fam]))
    for f in chkm.FAILS[:10]:
        print("FAILED:", f)
