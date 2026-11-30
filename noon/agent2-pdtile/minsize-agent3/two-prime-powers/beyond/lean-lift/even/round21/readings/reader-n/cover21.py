"""Reader's test for point 1: the four definitions of 'in the setting M', each written from its own text, on random
multisets of twenty-one elements on odd moduli (with and without the primes 3, 5, 7; with higher powers):
  K21: 'for each p of 3, 5, 7: p divides n, and at the first level i_p >= 1 at which B meets more than one class modulo
        p^(i_p), the classes of B modulo p^(i_p) are one class of 22 - p elements and p - 1 classes of one element each'
  O21: single structure at p (level i_p): 'B lies in one class modulo p^(i_p - 1) and modulo p^(i_p) its classes are one
        class T_p of at least two elements and p - 1 classes of exactly one element each'; cases (O1), (O2), (O3)
  T21: 3-split (19,1,1) (N1: j_0 the least j with more than one class modulo 3^j; sizes largest first); heavy at 5, at 7:
        some level has a full group with structure ((17,1^4); 0), ((15,1^6); 0) (a class modulo p^(i-1) all of whose p
        subclasses are occupied, with these sizes, and no element outside it)
  section 37: (i) to (iii) as worded (words21.conditions)
usage: cover21.py SEED TRIALS"""
import random, sys, time
from exactn import factor
from words21 import conditions, M


def k21_range(B, n):
    for p in (3, 5, 7):
        if n % p:
            return False
        k = factor(n)[p]; first = None
        for i in range(1, k + 1):
            if len(set(b % p ** i for b in B)) > 1:
                first = i; break
        if first is None:
            return False
        cl = {}
        for b in B:
            cl[b % p ** first] = cl.get(b % p ** first, 0) + 1
        if sorted(cl.values(), reverse=True) != [22 - p] + [1] * (p - 1):
            return False
    return True


def o21_single(B, n, p):
    k = factor(n).get(p, 0)
    for i in range(1, k + 1):
        if len(set(b % p ** (i - 1) for b in B)) != 1:
            continue
        cl = {}
        for b in B:
            cl[b % p ** i] = cl.get(b % p ** i, 0) + 1
        sizes = sorted(cl.values(), reverse=True)
        if len(sizes) == p and sizes[0] >= 2 and all(s == 1 for s in sizes[1:]):
            return True
    return False


def t21_3split(B, n):
    k = factor(n).get(3, 0)
    if len(set(b % 3 ** k for b in B)) == 1:
        return (len(B),)
    j0 = next(j for j in range(1, k + 1) if len(set(b % 3 ** j for b in B)) > 1)
    cl = {}
    for b in B:
        cl[b % 3 ** j0] = cl.get(b % 3 ** j0, 0) + 1
    return tuple(sorted(cl.values(), reverse=True))


def t21_heavy(B, n, p, sizes_wanted):
    k = factor(n).get(p, 0)
    for i in range(1, k + 1):
        groups = {}
        for b in B:
            groups.setdefault(b % p ** (i - 1), {}).setdefault(b % p ** i, []).append(b)
        for g, subs in groups.items():
            if len(subs) == p:                                       # a full group
                sizes = sorted((len(v) for v in subs.values()), reverse=True)
                outside = len(B) - sum(sizes)
                if sizes == sizes_wanted and outside == 0:
                    return True
    return False


def random_multiset(rng):
    exps = {3: rng.choice([0, 1, 1, 2, 3]), 5: rng.choice([0, 1, 1, 2]), 7: rng.choice([0, 1, 1, 2]), 11: rng.choice([0, 1])}
    n = 1
    for p, e in exps.items():
        n *= p ** e
    if n == 1:
        n = 3
        exps[3] = 1
    res = []
    mods = []
    for p, e in exps.items():
        if e == 0:
            continue
        q = p ** e; mods.append(q)
        kind = rng.random()
        level = rng.randint(1, e)
        low = rng.randrange(p ** (level - 1))
        if kind < 0.6 and p in (3, 5, 7):          # the single structure at this level
            cls = list(range(p)); rng.shuffle(cls)
            order = list(range(M)); rng.shuffle(order)
            rr = [None] * M
            for t in order[:p - 1]:
                rr[t] = cls.pop()
            for t in order[p - 1:]:
                rr[t] = cls[0]
        elif kind < 0.85 and p in (3, 5, 7):       # near it: one single element put into another class, or a class left empty
            cls = list(range(p)); rng.shuffle(cls)
            order = list(range(M)); rng.shuffle(order)
            rr = [None] * M
            for t in order[:p - 1]:
                rr[t] = cls.pop()
            for t in order[p - 1:]:
                rr[t] = cls[0]
            t = order[0]
            rr[t] = rng.choice([c for c in range(p) if c != rr[t]])
        else:
            rr = [rng.randrange(p) for _ in range(M)]
        rr = [(low + c * p ** (level - 1) + p ** level * rng.randrange(p ** (e - level))) % q for c in rr]
        res.append(rr)
    # CRT
    B = []
    for t in range(M):
        x = 0
        for rr, q in zip(res, mods):
            nq = n // q
            x += rr[t] * nq * pow(nq, -1, q)
        B.append(x % n)
    return B, n


rng = random.Random(int(sys.argv[1])); trials = int(sys.argv[2]); t0 = time.time()
inM = 0; cases = {'O1': 0, 'O2': 0, 'O3': 0}; nop = 0
for _ in range(trials):
    B, n = random_multiset(rng)
    k = k21_range(B, n)
    s3, s5, s7 = (o21_single(B, n, p) for p in (3, 5, 7))
    o1 = not s3; o2 = s3 and not s5; o3 = s3 and s5 and not s7
    t3 = t21_3split(B, n) == (19, 1, 1); t5 = t21_heavy(B, n, 5, [17, 1, 1, 1, 1]); t7 = t21_heavy(B, n, 7, [15, 1, 1, 1, 1, 1, 1])
    c, s, j, h = conditions(B, n)
    assert (s3, s5, s7) == (t3, t5, t7) == (c['i'], c['ii'], c['iii']), (B, n)
    assert k == (s3 and s5 and s7), (B, n)
    assert int(k) + int(o1) + int(o2) + int(o3) == 1, (B, n)
    if n % 105:
        nop += 1
        assert not k
    if k:
        inM += 1
    for name, v in (('O1', o1), ('O2', o2), ('O3', o3)):
        cases[name] += int(v)
print('%d multisets of twenty-one elements on odd moduli (%d on a modulus that 3, 5 or 7 does not divide): the single structure at 3, at 5, at 7 is the same by O21\'s words, by T21\'s (3-split; heavy) and by section 37\'s (i) to (iii) in every one; K21\'s range is "all three" in every one; in K21\'s range %d, in (O1) %d, (O2) %d, (O3) %d; each multiset in exactly one of the four; %.0f s'
      % (trials, nop, inM, cases['O1'], cases['O2'], cases['O3'], time.time() - t0))
