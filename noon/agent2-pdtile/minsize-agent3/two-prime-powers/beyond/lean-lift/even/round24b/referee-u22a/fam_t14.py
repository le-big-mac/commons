# Referee u22a: a family around three planned signings whose least divisor has THREE primes, 5 * 7 * 11 (my own construction:
# the vanishing sum of the eleven 11th roots with one term replaced by minus the six other 7th roots, and terms replaced
# by minus the four other 5th roots).  They sit under the list (14,2,2,2,2) at 5.  Looked for: a signing with three
# minimal divisors, new kinds of pairs.  Every multiset is counted exactly (ucount.py) and held against the clauses (uanal.py).
# usage: fam_t14.py SEED SECONDS [plain]
import sys, time, random
from collections import Counter
import numpy as np
import ucount as U, uanal as X

seed, secs = int(sys.argv[1]), float(sys.argv[2])
plain = len(sys.argv) > 3
R = random.Random(seed)
rng = np.random.default_rng(seed)


def crt(res):
    n = 1
    for q in res:
        n *= q
    A = []
    for i in range(22):
        x = 0
        for q, r in res.items():
            m = n // q
            x += r[i] * m * pow(m, -1, q)
        A.append(x % n)
    return A, n


def digits14():
    sizes = R.choice([(6, 2, 2, 2, 2), (4, 4, 2, 2, 2), (10, 1, 1, 1, 1), (8, 3, 1, 1, 1), (6, 5, 1, 1, 1), (3, 3, 3, 3, 2), (14,),
                      (6, 3, 3, 1, 1), (5, 5, 2, 1, 1), (7, 4, 1, 1, 1), (9, 2, 1, 1, 1), (4, 4, 4, 1, 1)])
    rs = R.sample(range(5), len(sizes))
    out = []
    for s, r in zip(sizes, rs):
        out += [r] * s
    R.shuffle(out)
    return out


def template(typ):
    a, b, c = R.sample(range(11), 3)
    others = [i for i in range(11) if i not in (a, b, c)]
    j1, j2 = R.sample(range(1, 7), 2)
    el = []
    sg = []
    if typ == 'A':
        for i in others:
            el.append((0, 0, i)); sg.append(1)
        for i in (a, b):
            for k in range(1, 5):
                el.append((k, 0, i)); sg.append(-1)
        for j in range(1, 7):
            el.append((0, j, c)); sg.append(-1)
    elif typ == 'B':
        for i in others + [a, b]:
            el.append((0, 0, i)); sg.append(1)
        for j in range(1, 7):
            if j not in (j1, j2):
                el.append((0, j, c)); sg.append(-1)
        for k in range(1, 5):
            el.append((k, j1, c)); sg.append(1)
            el.append((k, j2, c)); sg.append(1)
    else:
        for i in others + [b]:
            el.append((0, 0, i)); sg.append(1)
        for j in range(1, 7):
            if j != j1:
                el.append((0, j, c)); sg.append(-1)
        for k in range(1, 5):
            el.append((k, j1, c)); sg.append(1)
            el.append((k, 0, a)); sg.append(-1)
    assert len(el) == 22
    return el, sg


def gen(typ=None, bare=False):
    typ = typ or R.choice('ABC')
    el, sg = template(typ)
    res = {7: [e[1] for e in el], 11: [e[2] for e in el]}
    m5 = [e[0] for e in el]
    if bare or R.random() < 0.45:
        res[5] = m5
    else:
        dg = digits14()
        k = 0
        lift = {r: R.randrange(5) for r in range(1, 5)}
        out = []
        for x in m5:
            if x == 0:
                out.append(5 * dg[k]); k += 1
            else:
                out.append(x + 5 * (lift[x] if R.random() < 0.8 else R.randrange(5)))
        res[25] = out
    if not bare:
        u = R.random()
        if u < 0.3:
            p = 13
        elif u < 0.4:
            p = 17
        elif u < 0.5:
            p = 19
        else:
            p = None
        if p:
            v = R.random()
            if v < 0.4:
                big = 22 - (p - 1)
                rs = R.sample(range(p), p)
                r = [rs[0]] * big + rs[1:]
                R.shuffle(r)
            elif v < 0.8:
                vals = R.sample(range(p), R.choice([1, 2, 2, 3]))
                r = [R.choice(vals) for _ in range(22)]
            else:
                r = [R.randrange(p) for _ in range(22)]
            res[p] = r
        u = R.random()
        if u < 0.3:
            q = R.choice(list(res))
            res[q][R.randrange(22)] = R.randrange(q)
        if u < 0.08:
            q = R.choice(list(res))
            res[q][R.randrange(22)] = R.randrange(q)
    A, n = crt(res)
    return A, n, sg, typ


if plain:
    # the three bare templates on Z_385: the planned signing, its set D and its minimal divisors, by the exact count
    for typ in 'ABC':
        A, n, sg, _ = gen(typ, bare=True)
        divs, mask, sig, rej = U.count_all(A, n, rng)
        if sg[0] < 0:
            sg = [-x for x in sg]
        ix = sum((1 << (k - 1)) for k in range(1, 22) if sg[k] < 0)
        D = [d for t, d in enumerate(divs) if (int(mask[ix]) >> t) & 1]
        r = X.analyse(A, n, rng)
        print('type', typ, ': A =', sorted(A), 'on Z_%d' % n, '; the planned signing has sum', sum(sg), 'and is bad exactly at', D,
              '; minimal:', X.minimal(D))
        print("     |N'| = %d, |Exc| = %d, |A(A)| = %d, list at 5: %s, largest number of minimal divisors %d, kinds of pairs %s, fails %s" % (
            r['N'], r['Exc'], r['AA'], r['heavy'], r['maxM'], dict(r['exc_kinds']), r['fails'][:3]))
        # all signings of N' with a least divisor of three primes
        idxN = np.nonzero((mask != 0) & (sig != 0))[0]
        c3 = Counter()
        for m_, s_ in zip(mask[idxN], sig[idxN]):
            Dm = [d for t, d in enumerate(divs) if (int(m_) >> t) & 1]
            for e in X.minimal(Dm):
                if len(U.primes_of(e)) >= 3:
                    c3[(e, abs(int(s_)))] += 2
        print('     signings with a minimal divisor of three primes, by (divisor, |sum|):', dict(c3))
    sys.exit()

t0 = time.time()
tot = Counter()
pairk = Counter()
examples = {}
three = Counter()
fails = 0
maxM = 0
maxExc = 0
while time.time() - t0 < secs:
    A, n, sg, typ = gen()
    if len(U.divisors_gt1(n)) > 56:
        continue
    r = X.analyse(A, n, rng)
    tot['multisets'] += 1
    tot['type ' + typ] += 1
    tot['with Exc not empty'] += r['Exc'] > 0
    tot['with the list (14,2,2,2,2)'] += r['heavy'] == (14, 2, 2, 2, 2)
    tot['with 25 in the modulus'] += n % 25 == 0
    maxM = max(maxM, r['maxM'])
    maxExc = max(maxExc, r['Exc'])
    for k, v in r['pairkinds'].items():
        pairk[k] += v
        if k not in examples:
            examples[k] = (n, r['examples'][k], A)
    if r['fails']:
        fails += 1
        print('FAIL', A, n, r['fails'][:5], flush=True)
    if r['maxM'] >= 3:
        print('THREE MINIMAL DIVISORS', A, n, dict(r['exc_kinds']), flush=True)
print('family t14 seed', seed, ': %d s' % (time.time() - t0))
for k, v in tot.items():
    print('  ', k, ':', int(v))
print('   largest number of minimal divisors:', maxM, '; largest |Exc|:', maxExc)
for k, v in sorted(pairk.items(), key=str):
    print('   kind of signings with at least two minimal divisors', k, ':', v, '; e.g. on Z_%d' % examples[k][0], examples[k][1], examples[k][2])
print('   multisets with a failed assertion:', fails)
