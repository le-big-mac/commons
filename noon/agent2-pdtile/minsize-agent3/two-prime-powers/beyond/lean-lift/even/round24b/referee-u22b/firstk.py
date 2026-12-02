# Referee u22b: the FIRST kind with k > i ((IV) (a), (V) (a), (V') at a higher power of 5): the six of 17 placed so that
# the large class has five equal sums at level 2 of 5 and every small class has sum 0; then residues changed at random.
# usage: firstk.py SEED MAXSECONDS
import sys, time, random
import fam2 as F

def build(lst, rnd):
    cls = F.layout(lst)
    D = cls[0]
    r5 = [0] * 22
    for ci, c in enumerate(cls):
        for j in c: r5[j] = ci
    six = []
    if lst[0] == 10:       # (2^5) at level 2, all of D in the class of sixteen
        for t, j in enumerate(D): r5[j] = 5 * (t // 2)
    elif lst[0] == 12:     # (4,2,2,2,2) at level 2, one of the six in the class of four
        for t, j in enumerate(D): r5[j] = 5 * (0 if t < 4 else (t - 2) // 2)
        six.append(D[0])
    else:                  # fourteen: (6,2,2,2,2) at level 2 with two of the six in the class of six
        for t, j in enumerate(D): r5[j] = 5 * (0 if t < 6 else (t - 4) // 2)
        six += [D[0], D[1]]
    for c in cls[1:]:
        six += c[: len(c) // 2]
    assert len(six) == 6, six
    r7 = [0] * 22; r17 = [0] * 22; t = 1
    for u, j in enumerate(six): r7[j] = u + 1
    for j in range(22):
        if j not in six:
            r17[j] = t; t += 1
    return {25: r5, 7: r7, 17: r17}

if __name__ == "__main__":
    seed = int(sys.argv[1]); maxsec = float(sys.argv[2])
    rnd = random.Random(seed); t0 = time.time()
    for lst in ((10, 4, 4, 2, 2), (10, 6, 2, 2, 2), (12, 4, 2, 2, 2), (14, 2, 2, 2, 2)):
        res = build(lst, rnd)
        A, n = F.crt(res); s = F.check(A, n)
        print(F.line("the first kind at a higher power of 5, %s" % (lst,), A, n, s))
    while time.time() - t0 < maxsec:
        lst = rnd.choice([(10, 4, 4, 2, 2), (10, 6, 2, 2, 2), (12, 4, 2, 2, 2), (14, 2, 2, 2, 2)])
        res = F.perturb(build(lst, rnd), rnd, rnd.choice([1, 1, 2]))
        A, n = F.crt(res); F.check(A, n)
    print("MODE firstk seed %d: %.0f s; no assertion failed" % (seed, time.time() - t0))
    for k in sorted(F.STAT):
        print("  %s: %d" % (k, F.STAT[k]))
