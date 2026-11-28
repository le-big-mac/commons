# The proposition on the prime 3 for few elements: for d in D*(n) with flat pattern 3 (d = 3^i, level i of 3 live,
# rank 1), is  #(bad at d) * 16 <= 3 * 2^m  for m = 3, 4, 5, 6?  All signings, exact integer arithmetic.
# Every multiset on Z_3 and Z_9 (m = 3..6); on Z_27 every multiset for m = 3, 4 and a random sample for m = 5, 6.
import itertools, random
from check_statements import cyc, divides, live, rank, vp, primes_of, flat

def bad_count(e, d):
    m = len(e)
    deg = max(e)
    cnt = 0
    for eps in itertools.product((1, -1), repeat=m):
        co = [0] * (deg + 1)
        for k in range(m):
            co[e[k]] += eps[k]
        if divides(d, co):
            cnt += 1
    return cnt

def classes_sizes(e, i):
    # sizes of the three subclasses of the full class, if all elements lie in one class modulo 3^(i-1)
    L = 3 ** (i - 1)
    if len(set(x % L for x in e)) != 1:
        return None
    c = e[0] % L
    return tuple(sorted((sum(1 for x in e if x % (3 * L) == c + t * L) for t in range(3)), reverse=True))

def run(n, m, families, tally):
    for e in families:
        for d in [3 ** i for i in range(1, vp(3, n) + 1)]:
            i = vp(3, d)
            if not live(e, 3, i) or flat(e, d) != 3:
                continue
            b = bad_count(e, d)
            sz = classes_sizes(e, i)
            key = (m, "case 2 " + str(sz) if sz else "case 1")
            t = tally.setdefault(key, [0, 0, 0])
            t[0] += 1
            t[1] = max(t[1], b)
            if b * 16 > 3 * 2 ** m:
                t[2] += 1

if __name__ == "__main__":
    rng = random.Random(4)
    tally = {}
    for n in (3, 9):
        for m in (3, 4, 5, 6):
            run(n, m, [list(c) for c in itertools.combinations_with_replacement(range(n), m)], tally)
    for m in (3, 4):
        run(27, m, [list(c) for c in itertools.combinations_with_replacement(range(27), m)], tally)
    for m in (5, 6):
        run(27, m, [[rng.randrange(27) for _ in range(m)] for _ in range(4000)], tally)
        # and families inside one class modulo 9, where case 2 at the level 3 occurs
        run(27, m, [[rng.choice((2, 11, 20)) for _ in range(m)] for _ in range(400)], tally)
    print("m, kind (sizes of the three classes in case 2): pairs (family, d), largest number bad, bound 3*2^m/16, failures")
    for key in sorted(tally):
        m, kind = key
        t = tally[key]
        print(m, kind, ":", t[0], t[1], 3 * 2 ** m / 16, t[2])
