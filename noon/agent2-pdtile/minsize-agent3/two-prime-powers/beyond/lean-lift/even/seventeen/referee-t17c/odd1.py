"""Referee's aimed family for the rows (12,4,1), (10,6,1), (8,8,1) (and (14,2,1)): the class C_b with the single
element u is given a structure of 5 or of 7 that an odd number of elements needs for a signing in N
((1^5); (3,1^4), (1^7); (5,1^4), (3,1^6)), C_b is congruent to u at the other primes, and C_a with u gets shapes from
rowtest.lay.  Every multiset goes through rowtest.check.  usage: odd1.py SEED SECONDS"""
import sys, time, random
from rowtest import check, crt, lay, STAT, FAIL, report
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
SH = {3: {5: [[3], [2, 1], [1, 1, 1]], 7: [[3]]}, 5: {5: [[1] * 5, [1] * 5, [3, 1, 1]], 7: [[5]]},
      7: {5: [[3, 1, 1, 1, 1], [3, 1, 1, 1, 1], [5, 1, 1], [7]], 7: [[1] * 7, [7], [7]]},
      9: {5: [[5, 1, 1, 1, 1], [5, 1, 1, 1, 1], [3, 3, 1, 1, 1], [9]], 7: [[3, 1, 1, 1, 1, 1, 1], [9], [9]]}}
splits = [(12, 4, 1), (10, 6, 1), (8, 8, 1), (14, 2, 1)]; i = 0
while time.time() - t0 < secs:
    split = splits[i % 4]; i += 1
    a, b, _ = split; perm = list(range(17)); rnd.shuffle(perm)
    Ca, Cb, u = perm[:a], perm[a:a + b], perm[16]
    primes = rnd.choice([[5, 7, 11, 13], [5, 7, 11, 13], [5, 7], [5, 7, 11, 13, 17]])
    rq = {q: [0] * 17 for q in primes}; base = list(range(17)); rnd.shuffle(base)
    for q in primes:
        lab = lay(rnd, Ca + [u], q, base)
        for e in Ca + [u]: rq[q][e] = lab[e]
        if q in (5, 7):
            sh = rnd.choice(SH[b + 1][q]); order = Cb + [u]; rnd.shuffle(order)
            # the class of u gets the label of u; the other classes get other labels at random
            pos = 0; cls = []
            for size in sh: cls.append(order[pos:pos + size]); pos += size
            others = [x for x in range(q) if x != rq[q][u]]; rnd.shuffle(others)
            for c in cls:
                labq = rq[q][u] if u in c else others.pop()
                for e in c:
                    if e != u: rq[q][e] = labq
        else:
            for e in Cb: rq[q][e] = rq[q][u]
    n = 3
    for q in primes: n *= q
    B = [0] * 17
    for e in range(17):
        r3 = 0 if e in Ca else (1 if e in Cb else 2)
        B[e] = crt([(r3, 3)] + [(rq[q][e], q) for q in primes])[0]
    check(B, n, 'odd1')
report('odd1', seed, t0)
