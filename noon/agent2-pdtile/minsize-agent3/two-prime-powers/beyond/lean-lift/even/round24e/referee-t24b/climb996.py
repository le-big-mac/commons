# Referee: a climb on the number of signings of II with unequal sums of the two odd classes (first split (9,9,6)),
# from the planner's family with the structure of 7 added (7660); every multiset met is put through t996.check (all clauses asserted).
import sys, time, random
from t996 import check, crt

def start(n_extra):
    ms = [3, 5, 7] + n_extra
    pad = [0] * len(n_extra)
    X = [crt([0, 0, 0] + pad, ms)] * 6
    Y = [crt([1, 0, 0] + pad, ms)] * 3 + [crt([1, 0, k] + pad, ms) for k in (1, 2)] + [crt([1, k, k + 2] + pad, ms) for k in (1, 2, 3, 4)]
    Z = [crt([2, 0, 0] + pad, ms)] * 3 + [crt([2, 0, k] + pad, ms) for k in (1, 2)] + [crt([2, k, k + 2] + pad, ms) for k in (1, 2, 3, 4)]
    n = 1
    for m in ms:
        n *= m
    return X + Y + Z, n, ms[1:]

if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    extra = [int(a) for a in sys.argv[3:]]
    rnd = random.Random(seed)
    out, fails = [], []
    B, n, primes = start(extra)
    cur = check(B, n, 'climb', out, fails)
    best = (cur['ne'], list(B), cur)
    t0 = time.time()
    steps = 0
    while time.time() - t0 < secs:
        B2 = list(B)
        for _ in range(rnd.choice([1, 1, 2])):
            i = rnd.randrange(24)
            q = rnd.choice(primes)
            B2[i] = (B2[i] + (n // q) * rnd.randrange(1, q)) % n
        r = check(B2, n, 'climb', out, fails)
        steps += 1
        if r is None:
            continue
        if r['ne'] >= cur['ne'] or rnd.random() < 0.02:
            B, cur = B2, r
        if r['ne'] > best[0]:
            best = (r['ne'], list(B2), r)
    print('climb on unequal sums, seed %d, modulus %d: %d multisets in %.0f seconds, all clauses asserted in each; failures %d' % (seed, n, len(out), time.time() - t0, len(fails)))
    print('  the largest number with unequal sums:', best[0], 'of 34816 at', sorted(best[1]), best[2])
    print('  the largest |II| met:', max(r['II'] for r in out), '; multisets with unequal sums above 7660:', sum(1 for r in out if r['ne'] > 7660))
