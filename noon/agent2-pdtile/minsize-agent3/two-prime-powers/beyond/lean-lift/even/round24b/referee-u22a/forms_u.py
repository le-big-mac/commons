# Referee u22a: which FORMS do the minimal divisors have (the primes of each member of M(eta), with |sum|), over walks from
# the named multisets and from my three multisets with a least divisor 5*7*11?  A walk: up to forty steps, each changes one
# residue of one element modulo one prime power; a step is kept if the number of signings with at least two minimal
# divisors plus the number of signings with a minimal divisor of at least three primes does not fall.
# Looked for: three minimal divisors; forms not in the text's lists.  Exact counts by ucount.py.
# usage: forms_u.py SEED SECONDS
import re, sys, time, random
from collections import Counter
import numpy as np
import ucount as U, uanal as X

seed, secs = int(sys.argv[1]), float(sys.argv[2])
R = random.Random(seed)
rng = np.random.default_rng(seed)
starts = []
for l in open('../u22/named-4.out'):
    m = re.match(r'(.*?): A = \[(.*?)\] on Z_(\d+): ', l)
    if m:
        starts.append(([int(x) for x in m.group(2).split(',')], int(m.group(3))))
for l in open('t14-plain.out'):
    m = re.match(r'type (.) : A = \[(.*?)\] on Z_(\d+) ', l)
    if m:
        starts.append(([int(x) for x in m.group(2).split(',')], int(m.group(3))))
        starts.append(([int(x) for x in m.group(2).split(',')], int(m.group(3))))


def lift(A, n):
    """the same multiset on a modulus with one more prime (residues modulo the new prime: few values, or a structure)"""
    ps = [p for p in (5, 7, 11, 13, 17, 19) if n % p]
    if n % 25 and n % 5 == 0 and R.random() < 0.4:
        # 25 in place of 5: second digits structured
        dig = [R.choice([0, 0, 0, 1, 2]) for _ in range(22)]
        m = n // 5
        out = []
        for a, d in zip(A, dig):
            r25 = a % 5 + 5 * d
            mm = n * 5 // 25
            x = (r25 * mm * pow(mm, -1, 25) + (a % m) * 25 * pow(25, -1, m)) % (n * 5)
            out.append(x)
        return out, n * 5
    if not ps:
        return A, n
    p = R.choice(ps)
    v = R.random()
    if v < 0.4 and 22 - (p - 1) >= 1:
        rs = R.sample(range(p), p)
        r = [rs[0]] * (22 - (p - 1)) + rs[1:]
        R.shuffle(r)
    elif v < 0.8:
        vals = R.sample(range(p), R.choice([1, 2, 2, 3]))
        r = [R.choice(vals) for _ in range(22)]
    else:
        r = [R.randrange(p) for _ in range(22)]
    out = [(a * p * pow(p, -1, n) + rr * n * pow(n, -1, p)) % (n * p) for a, rr in zip(A, r)]
    return out, n * p


def step(A, n):
    A = list(A)
    i = R.randrange(22)
    p = R.choice(U.primes_of(n))
    q = p ** U.vp(n, p)
    m = n // q
    r = R.randrange(q)
    A[i] = (A[i] + (r - A[i] % q) * m * pow(m, -1, q)) % n
    return A


def look(A, n):
    divs, mask, sig, rej = U.count_all(A, n, rng)
    idxN = np.nonzero((mask != 0) & (sig != 0))[0]
    key = (mask[idxN] << np.uint64(6)) | ((sig[idxN] + 22) // 2).astype(np.uint64)
    uk, cnt = np.unique(key, return_counts=True)
    forms = Counter()
    two = three = big = 0
    kinds = Counter()
    for k, c in zip(uk, cnt):
        m_ = int(k) >> 6
        s = abs(int(k & np.uint64(63)) * 2 - 22)
        D = [d for t, d in enumerate(divs) if (m_ >> t) & 1]
        M = X.minimal(D)
        for e in M:
            pr = tuple(U.primes_of(e))
            forms[(pr, s)] += 2 * int(c)
            if len(pr) >= 3:
                big += 2 * int(c)
        if len(M) >= 2:
            two += 2 * int(c)
            kinds[(tuple(sorted(tuple(U.primes_of(e)) for e in M)), s)] += 2 * int(c)
        if len(M) >= 3:
            three += 2 * int(c)
            print('THREE MINIMAL DIVISORS', A, n, sorted(M), s, flush=True)
    return forms, two, three, big, kinds


t0 = time.time()
allforms = Counter()
allkinds = Counter()
ex = {}
exk = {}
nm = 0
walks = 0
threes = 0
while time.time() - t0 < secs:
    A, n = R.choice(starts)
    if R.random() < 0.5:
        A, n = lift(A, n)
    if len(U.divisors_gt1(n)) > 56:
        continue
    walks += 1
    forms, two, three, big, kinds = look(A, n)
    score = two + big
    for _ in range(40):
        if time.time() - t0 > secs:
            break
        B = step(A, n)
        f2, two2, three2, big2, k2 = look(B, n)
        nm += 1
        threes += three2
        for k, v in f2.items():
            allforms[k] += v
            ex.setdefault(k, (n, B))
        for k, v in k2.items():
            allkinds[k] += v
            exk.setdefault(k, (n, B))
        if two2 + big2 >= score:
            A, score = B, two2 + big2
print('forms: seed', seed, ': walks', walks, '; multisets counted', nm, '; signings with three minimal divisors', threes, '; %d s' % (time.time() - t0))
print('forms of the minimal divisors met (primes of the divisor, |sum|): signings (summed over the multisets); an example')
for k, v in sorted(allforms.items(), key=str):
    print('   ', k, ':', v, '; on Z_%d' % ex[k][0], ex[k][1] if (len(k[0]) >= 3 or v < 50) else '')
print('kinds of signings with at least two minimal divisors:')
for k, v in sorted(allkinds.items(), key=str):
    print('   ', k, ':', v, '; on Z_%d' % exk[k][0], exk[k][1] if v < 200 else '')
