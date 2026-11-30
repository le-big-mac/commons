# t16f.py SEED SECONDS -- second look: Lemma U16+ on sixteen elements, by the referee's own counter (rc.py).
# Builds multisets with the four structures of 11 of the proof (and (4,1^12) of 13), the single elements congruent
# modulo the part made of 5 and 7, the other elements placed so that signings bad at 11^a 7^l 5^i occur, then perturbed.
# For every signing of N': asserts that the least divisor at which it is bad divides all the others (Lemma U16) and
# that its primes are one of {5}, {7}, {5,7}, {5,11}, {7,11}, {5,13} (Lemma U16+ (2)); counts the signings bad at a
# divisor with three or more primes (Lemma U16+ (1) is about these).
import sys, time, random
import numpy as np
from rc import *

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
ALLOWED = {(5,), (7,), (5, 7), (5, 11), (7, 11), (5, 13)}


def crt_all(res, mods):
    n = 1
    for q in mods:
        n *= q
    out = []
    for i in range(len(res[0])):
        x = 0
        for r, q in zip(res, mods):
            M = n // q
            x = (x + r[i] * M * pow(M, -1, q)) % n
        out.append(x)
    return n, out


count = fails = 0
least = {}
three = {}
kinds = {}
nthree = 0
while time.time() - t0 < secs:
    kind = rng.choice(['1^11;5', '4,1^10;2', '4,3,1^9', '6,1^10', '6,1^10', '13'])
    m = 16
    if kind == '6,1^10':
        subs, out_, p, q = [list(range(6))], [], 11, 11
        singles = list(range(6, 16))
    elif kind == '4,3,1^9':
        subs, out_, p, q = [[0, 1, 2, 3], [4, 5, 6]], [], 11, 11
        singles = list(range(7, 16))
    elif kind == '4,1^10;2':
        subs, out_, p, q = [[0, 1, 2, 3]], [14, 15], 11, 121
        singles = list(range(4, 14))
    elif kind == '1^11;5':
        subs, out_, p, q = [], [11, 12, 13, 14, 15], 11, 121
        singles = list(range(11))
    else:
        subs, out_, p, q = [[0, 1, 2, 3]], [], 13, 13
        singles = list(range(4, 16))
    b0 = singles[0]
    cl = rng.sample(range(p), p)
    rp = [0] * m
    g0, g1 = rng.sample(range(p), 2)
    k = 0
    for sblock in subs:
        for i in sblock:
            rp[i] = cl[k]
        k += 1
    for i in singles:
        rp[i] = cl[k]
        k += 1
    if q > p:
        t = rng.randrange(p)
        rp = [g0 + p * r for r in rp]
        for i in out_:
            rp[i] = g1 + p * t
    q5 = rng.choice([5, 5, 5, 25])
    q7 = rng.choice([7, 7, 7, 49])
    s5, s7 = rng.randrange(q5), rng.randrange(q7)
    r5 = [s5] * m
    r7 = [s7] * m

    def spread(block, which):
        # the block with b0: distinct first digits at the prime `which`, congruent at the other prime
        pp = 5 if which == 5 else 7
        base = s5 if which == 5 else s7
        qq = q5 if which == 5 else q7
        oth = [c for c in range(pp) if c != base % pp]
        rng.shuffle(oth)
        for t_, i in enumerate(block):
            val = oth[t_ % len(oth)] + (pp * (base // pp) if qq > pp else 0)
            if which == 5:
                r5[i] = val
            else:
                r7[i] = val

    for sblock in subs + ([out_] if out_ else []):
        mode = rng.random()
        if len(sblock) == 2:
            if mode < 0.8:
                x5, x7 = rng.randrange(q5), rng.randrange(q7)
                for i in sblock:
                    r5[i], r7[i] = x5, x7
            else:
                for i in sblock:
                    r5[i], r7[i] = rng.randrange(q5), rng.randrange(q7)
        elif len(sblock) == 3:
            if mode < 0.7:
                x5, x7 = rng.randrange(q5), rng.randrange(q7)
                r5[sblock[1]], r7[sblock[1]] = x5, x7
                r5[sblock[2]], r7[sblock[2]] = x5, x7
            else:
                for i in sblock:
                    r5[i], r7[i] = rng.randrange(q5), rng.randrange(q7)
        elif len(sblock) == 5:
            # five outside: (1^5) at 5, congruent at 7 (or random)
            if mode < 0.7:
                x7 = rng.randrange(q7)
                d5 = rng.sample(range(5), 5)
                for t_, i in enumerate(sblock):
                    r5[i], r7[i] = d5[t_] + (5 * rng.randrange(5) if q5 > 5 and rng.random() < 0.3 else 0) % q5, x7
            else:
                for i in sblock:
                    r5[i], r7[i] = rng.randrange(q5), rng.randrange(q7)
        elif mode < 0.4:
            spread(sblock, 5)
        elif mode < 0.75 and len(sblock) == 6:
            spread(sblock, 7)
        elif mode < 0.75:
            spread(sblock, 5)
        else:
            for i in sblock:
                r5[i], r7[i] = rng.randrange(q5), rng.randrange(q7)
    res, mods = [rp, r5, r7], [q, q5, q7]
    if rng.random() < 0.12:
        qx = 13 if p == 11 else 11
        y = rng.randrange(qx)
        res.append([y if rng.random() < 0.9 else rng.randrange(qx) for _ in range(m)])
        mods.append(qx)
    if rng.random() < 0.25:
        t_ = rng.randrange(len(mods))
        res[t_][rng.randrange(m)] = rng.randrange(mods[t_])
    n, A = crt_all(res, mods)
    if n > 60000:
        continue
    ds = list(divisors(n))
    tab = bad_table(A, n, ds)
    Np = orr(tab, ds, m) & ~tab[1]
    count += 1
    kinds[kind] = kinds.get(kind, 0) + 1
    if not Np.any():
        continue
    idx = np.nonzero(Np)[0]
    first = np.zeros(len(idx), dtype=np.int64)
    big = np.zeros(len(idx), dtype=bool)
    for e in ds:
        b = tab[e][idx]
        first[b & (first == 0)] = e
        if len(factor(e)) >= 3:
            big |= b
            if b.any():
                three[e] = three.get(e, 0) + int(b.sum())
    for e in ds:
        b = tab[e][idx]
        if (e % first[b]).any():
            fails += 1
            print('FAILURE U16 (least does not divide)', n, A, e, flush=True)
    nthree += int(big.sum())
    for e in np.unique(first):
        pr = tuple(sorted(factor(int(e))))
        least[pr] = least.get(pr, 0) + int((first == e).sum())
        if pr not in ALLOWED:
            fails += 1
            print('FAILURE U16+ (form)', n, A, int(e), flush=True)
print('t16f seed %d: %d multisets of sixteen elements, %d seconds; failures %d; false positives of the screen %d' % (seed, count, time.time() - t0, fails, FALSEPOS[0]))
print('by structure:', sorted(kinds.items()))
print('least divisors of the signings of N\', by their primes (signings):', sorted(least.items()))
print('signings of N\' bad at some divisor with three or more primes: %d; by such a divisor: %s' % (nthree, sorted(three.items())))
