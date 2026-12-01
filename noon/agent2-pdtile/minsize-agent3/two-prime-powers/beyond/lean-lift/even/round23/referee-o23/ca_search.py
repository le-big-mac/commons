# COUNTS-A: search outside the setting M on Z_111546435 (squarefree; every level is level 1), exact counts by ca_count.
# usage: ca_search.py SEED SECONDS TEMP START     START in propx, brief7 (brief with 7 spoiled), brief5, brief3, mix
# Every multiset counted is classified (O1), (O2), (O3) with (15,3,1^5), (O3) other, and the count is held against
# the theorem's number of its case; a count above it prints REFUTATION.
import sys, time, random, math
from ca_count import Counter, classes

PR = [3, 5, 7, 11, 13, 17, 19, 23]
N = 1
for p in PR:
    N *= p
BRIEF = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480,
         19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990,
         109793970, 81964155, 88174800]
PROPX = [6933990, 16166150, 16418535, 19702155, 21609000, 34575015, 42687480, 48939345, 51765714, 60920860,
         61056996, 67301325, 72645573, 72722925, 76271580, 88174800, 93525432, 95708250, 97899360, 108263265,
         109108545, 109783800, 109793970]


def crt(res):
    """res: dict p -> residue; returns the element of Z_N."""
    x = 0
    for p in PR:
        M = N // p
        x += res[p] * M * pow(M, -1, p)
    return x % N


def to_res(B):
    return [{p: b % p for p in PR} for b in B]


def from_res(R):
    return [crt(r) for r in R]


def case_of(B):
    c3, c5, c7 = classes(B, 3), classes(B, 5), classes(B, 7)
    s3 = c3 == (21, 1, 1)
    h5 = c5 == (19, 1, 1, 1, 1)
    h7 = c7 == (17, 1, 1, 1, 1, 1, 1)
    if s3 and h5 and h7:
        return 'M', 947100
    if not s3:
        return 'O1', 798668
    if not h5:
        return 'O2', 928450
    if c7 == (15, 3, 1, 1, 1, 1, 1):
        return 'O3-153', 936492
    return 'O3-other', 934432


def main():
    seed, secs, temp, start = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
    rnd = random.Random(seed)
    t0 = time.time()

    def spoil(B, p, k):
        R = to_res(B)
        for _ in range(k):
            j = rnd.randrange(23)
            R[j][p] = rnd.randrange(p)
        return from_res(R)

    def start_multiset():
        if start == 'propx':
            return list(PROPX)
        if start == 'brief7':
            return spoil(BRIEF, 7, rnd.choice([1, 2, 3]))
        if start == 'brief5':
            return spoil(BRIEF, 5, rnd.choice([1, 2]))
        if start == 'brief3':
            return spoil(BRIEF, 3, rnd.choice([1, 2]))
        if start == 'mix':
            B = list(rnd.choice([PROPX, BRIEF]))
            for _ in range(rnd.choice([1, 2, 3])):
                B = spoil(B, rnd.choice(PR), 1)
            return B
        raise ValueError(start)

    best = {}       # case -> (count, multiset)
    ncount = {}
    nref = 0
    seen = {}

    def count(B):
        nonlocal nref
        key = tuple(sorted(B))
        if key in seen:
            return seen[key]
        cs, bound = case_of(B)
        if cs == 'M':
            seen[key] = None
            return None
        total, res = Counter(B, N).by_least()
        ncount[cs] = ncount.get(cs, 0) + 1
        if total > bound:
            nref += 1
            print('REFUTATION: case', cs, 'count', total, '> bound', bound, sorted(B), res)
            sys.stdout.flush()
        if total > 947100:
            print('REFUTATION OF THE ROUND: count', total, sorted(B))
        if cs not in best or total > best[cs][0]:
            best[cs] = (total, sorted(B), res)
            print('  new best in case', cs, ':', total, 'bound', bound, 'by least divisor', res,
                  'classes 3,5,7,11,13:', [classes(B, q) for q in [3, 5, 7, 11, 13]], 'at %.0f s' % (time.time() - t0))
            sys.stdout.flush()
        seen[key] = total
        return total

    nstarts = 0
    while time.time() - t0 < secs:
        B = start_multiset()
        cur = count(B)
        if cur is None:
            continue
        nstarts += 1
        steps = 0
        while time.time() - t0 < secs and steps < 400:
            steps += 1
            R = to_res(B)
            u = rnd.random()
            p = rnd.choice(PR) if rnd.random() < 0.5 else rnd.choice([5, 7, 11, 13])
            if u < 0.6:
                i, j = rnd.sample(range(23), 2)
                if R[i][p] == R[j][p]:
                    continue
                R[i][p], R[j][p] = R[j][p], R[i][p]
            else:
                j = rnd.randrange(23)
                if rnd.random() < 0.7:
                    r = R[rnd.randrange(23)][p]
                else:
                    r = rnd.randrange(p)
                if r == R[j][p]:
                    continue
                R[j][p] = r
            B2 = from_res(R)
            new = count(B2)
            if new is None:
                continue
            if new >= cur or rnd.random() < math.exp((new - cur) / temp):
                B, cur = B2, new
    print('seed', seed, 'start', start, 'temp', temp, ': starts', nstarts, '; exact counts by case:', ncount,
          '; seconds %.0f' % (time.time() - t0), '; counts above the bound of their case:', nref)
    for cs in sorted(best):
        print('  best in case', cs, ':', best[cs][0], best[cs][1], 'by least divisor', best[cs][2])


if __name__ == '__main__':
    main()
