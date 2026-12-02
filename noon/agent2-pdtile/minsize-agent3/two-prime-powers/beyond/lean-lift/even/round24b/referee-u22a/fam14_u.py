# Referee u22a, second look: Statement 7 of the revised U22 (the list (14,2,2,2,2)) against exact counts by my own counter.
# Multisets of twenty-two elements, one full group (14,2,2,2,2) at a level of 5 (and their changed neighbours, whatever list
# they have: clause (a) is asserted for every multiset).  A failed clause is RECORDED and printed.
# usage: fam14_u.py MODE SEED SECONDS      MODE: k3 (my own templates of the third kind), k1 (kind 17 placed), seeds (the
# referee's two multisets and my three on Z_385, changed), climb (walks that keep |Exc| from falling)
import sys, time, random, re
from collections import Counter
import numpy as np
import ucount as U

mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
R = random.Random(seed)
rng = np.random.default_rng(seed)


def minimal(D):
    return [d for d in D if not any(e != d and d % e == 0 for e in D)]


def is_pow(d, p):
    while d % p == 0:
        d //= p
    return d == 1


def crt(res):
    n = 1
    for q in res:
        n *= q
    A = []
    for i in range(22):
        x = 0
        for q, r in res.items():
            m = n // q
            x += (r[i] % q) * m * pow(m, -1, q)
        A.append(x % n)
    return A, n


def analyse(A, n):
    F = []
    divs, mask, sig, rej = U.count_all(A, n, rng)
    nd = len(divs)
    hv = U.heavy_list(A, n)
    is14 = hv is not None and hv[1] == (14, 2, 2, 2, 2)
    i5 = hv[0] if hv else None
    idxN = np.nonzero((mask != 0) & (sig != 0))[0]
    key = (mask[idxN] << np.uint64(6)) | ((sig[idxN] + 22) // 2).astype(np.uint64)
    uk, cnt = np.unique(key, return_counts=True)
    res = dict(N=2 * len(idxN), Exc=0, kinds=Counter(), T2=0, is14=is14, three=0, forms5=Counter(), maxM=0)
    for k, c in zip(uk, cnt):
        m = int(k) >> 6
        s = abs(int(k & np.uint64(63)) * 2 - 22)
        c2 = 2 * int(c)
        D = [divs[t] for t in range(nd) if (m >> t) & 1]
        M = minimal(D)
        res['maxM'] = max(res['maxM'], len(M))
        D15 = [d for d in D if d % 5]
        g = min(D15) if D15 else None
        gp = tuple(U.primes_of(g)) if g else None
        # clause (a), every multiset
        if g and any(tuple(U.primes_of(e)) == (5, 7) for e in M) and gp not in ((11, 13), (11,)):
            F.append(('7(a)', sorted(M), g, s))
        if len(M) >= 2:
            res['Exc'] += c2
            kind = (tuple(sorted(tuple(U.primes_of(e)) for e in M)), s)
            res['kinds'][kind] += c2
        if any(len(U.primes_of(e)) >= 3 for e in M):
            res['three'] += c2
        if not is14:
            continue
        q = 5 ** i5
        pw5 = [d for d in D if is_pow(d, 5)]
        if any(d % q == 0 and d != q for d in D if U.vp(d, 5) == i5) and q not in D:
            res['T2'] += c2
        E5 = [e for e in M if e % 5 == 0]
        if pw5:
            if s != 10:
                F.append(("(V')(a) sum at a power of 5", s))
            if not set(M) <= {min(pw5), g} or (len(M) == 2 and gp != (7, 17)):
                F.append(("(V')(a) M", sorted(M), s))
        elif E5:
            if len(E5) != 1:
                F.append(('7(b) more than one member divisible by 5', sorted(M), s))
            e = E5[0]
            ep = tuple(U.primes_of(e))
            res['forms5'][(ep, s, 'level i' if U.vp(e, 5) == i5 else 'above i')] += c2
            if U.vp(e, 5) == i5:
                if not ((ep == (5, 7) and s in (14, 4)) or (ep == (5, 7, 11) and s in (4, 14, 6))):
                    F.append(('7(b1) form or sum', e, s))
                if len(M) != 1:
                    F.append(('7(b1) M is not {e}', sorted(M), s))
            else:
                if ep == (5, 7):
                    if s not in (2, 12) or not set(M) <= {e, g} or (len(M) == 2 and gp != (11, 13)):
                        F.append(('7(b2)', sorted(M), s))
                elif ep == (5, 11):
                    if s != 6 or not set(M) <= {e, g} or (len(M) == 2 and gp != (7, 13)):
                        F.append(('7(b3)', sorted(M), s))
                    # the structure of D at the level of e: (10,1^4)
                    kk = U.vp(e, 5)
                    Dcl = max(hv[2], key=len)
                    grp = {}
                    for el in Dcl:
                        grp.setdefault(A[el] % 5 ** (kk - 1), {}).setdefault(A[el] % 5 ** kk, []).append(el)
                    if len(grp) != 1 or sorted(len(x) for x in list(grp.values())[0].values()) != [1, 1, 1, 1, 10]:
                        F.append(('7(b3) D is not (10,1^4) at that level', e))
                else:
                    F.append(('7(b) a member above level i that is neither 5^k 7^j nor 5^k 11^a', e, s))
    if is14:
        K1 = ((((5,), (7, 17)), 10))
        K2 = ((((5, 7), (11, 13)), 2))
        K3 = ((((5, 11), (7, 13)), 6))
        for kind, v in res['kinds'].items():
            if kind not in (K1, K2, K3):
                F.append(('7(c) a signing of Exc outside the three kinds', kind, v))
        if res['kinds'][K1] > 2 or res['kinds'][K2] > 2 or res['kinds'][K3] > 8:
            F.append(('7(c) numbers', dict(res['kinds'])))
        if res['kinds'][K3] and (res['kinds'][K1] or res['kinds'][K2]):
            F.append(('7(d) the third kind beside another', dict(res['kinds'])))
        if res['Exc'] > 8:
            F.append(('7(d) more than 8', res['Exc']))
        if res['T2'] > 64:
            F.append(("Fact T'' 64", res['T2']))
        if res['N'] + res['Exc'] > 7128:
            F.append(('4(3) 7128', res['N'], res['Exc']))
    res['fails'] = F
    return res


# ---------- my own templates of the third kind, on Z_25025 = Z_(25*7*11*13) ----------
def gen_k3():
    names = ['s1', 's2', 's3', 's4'] + ['t%d' % k for k in range(1, 11)] + ['a1', 'b1', 'a2', 'b2', 'a3', 'b3', 'a4', 'b4']
    ix = {x: i for i, x in enumerate(names)}
    m25, m11, m13, m7 = {}, {}, {}, {}
    c5 = R.sample(range(5), 5)
    d5 = R.sample(range(5), 5)
    for k in range(1, 5):
        m25['s%d' % k] = c5[0] + 5 * d5[k]
    for k in range(1, 11):
        m25['t%d' % k] = c5[0] + 5 * d5[0]
    for r in range(1, 5):
        dd = R.randrange(5)
        m25['a%d' % r] = m25['b%d' % r] = c5[r] + 5 * dd
    r11 = R.sample(range(11), 11)
    for k in range(1, 5):
        m11['s%d' % k] = r11[0]
    for k in range(1, 11):
        m11['t%d' % k] = r11[k]
    for r in range(1, 5):
        m11['a%d' % r] = m11['b%d' % r] = R.randrange(11)
    r13 = R.sample(range(13), 13)
    r7 = R.sample(range(7), 7)
    c0 = r7[0]
    tpl = R.choice(['20', '20', '31', '20x', '30'])
    for k in range(1, 11):
        m13['t%d' % k] = r13[k]
        m7['t%d' % k] = c0
    if tpl in ('20', '20x'):
        # Y = s1..s4, a1, a2 (six signs u); triples {b1, a3, b3}, {b2, a4, b4}
        Y = ['s1', 's2', 's3', 's4', 'a1', 'a2']
        for j, x in enumerate(Y):
            m13[x] = r13[0]
            m7[x] = r7[1 + j]
        for (x, y, z), cl in ((('b1', 'a3', 'b3'), r13[11]), (('b2', 'a4', 'b4'), r13[12])):
            for w in (x, y, z):
                m13[w] = cl
            m7[x] = c0
            m7[y] = m7[z] = R.randrange(7)
        if tpl == '20x':
            # the two free pairs in ONE class with b1, b2 elsewhere: other placements
            m13['b2'] = r13[11]
    elif tpl == '31':
        # Y = s1..s4 and one element of every pair; the partners of three pairs are a triple
        Y = ['s1', 's2', 's3', 's4', 'a4', 'a1', 'a2', 'a3']
        for j, x in enumerate(['s1', 's2', 's3', 's4', 'a4']):
            m13[x] = r13[0]
            m7[x] = r7[1 + j]
        for x in ('a1', 'a2', 'a3'):
            m13[x] = r13[0]
            m7[x] = r7[6]
        for x in ('b1', 'b2', 'b3'):
            m13[x] = r13[11]
            m7[x] = c0
        m13['b4'] = r13[12]
        m7['b4'] = c0
    else:
        # (3,0)-like: Y = s1..s4, a1, a2, a3 and one sign -u (t10): seven u and one -u, sum 6u
        Y = ['s1', 's2', 's3', 's4', 'a1', 'a2', 'a3', 't10']
        for j, x in enumerate(['s1', 's2', 's3', 's4', 'a1', 'a2']):
            m13[x] = r13[0]
            m7[x] = r7[1 + j]
        m13['a3'] = r13[0]
        m7['a3'] = r7[6] if R.random() < 0.5 else r7[1]
        m13['t10'] = r13[0]
        m7['t10'] = m7['a3']
        for j, x in enumerate(('b1', 'b2', 'b3')):
            m13[x] = r13[10 + j]
            m7[x] = c0
        m13['a4'] = m13['b4'] = m13['t1']
        m7['a4'] = m7['b4'] = R.randrange(7)
    res = {25: [m25[x] for x in names], 11: [m11[x] for x in names], 13: [m13[x] for x in names], 7: [m7[x] for x in names]}
    u = R.random()
    if u < 0.35:
        q = R.choice(list(res))
        res[q][R.randrange(22)] = R.randrange(q)
    if u < 0.1:
        q = R.choice(list(res))
        res[q][R.randrange(22)] = R.randrange(q)
    return crt(res)


def gen_k1():
    """kind 17 placed under (14,2,2,2,2): the six of 17 inside the class of fourteen; sometimes 25, 11, 13 beside"""
    els = R.sample(range(22), 22)
    six, eightD, pairs = els[:6], els[6:14], els[14:]
    r17 = R.sample(range(17), 17)
    r7 = R.sample(range(7), 7)
    m17, m7, m5 = [0] * 22, [0] * 22, [0] * 22
    c5 = R.sample(range(5), 5)
    for j, e in enumerate(six):
        m17[e] = r17[0]
        m7[e] = r7[1 + j]
        m5[e] = c5[0]
    for j, e in enumerate(eightD + pairs):
        m17[e] = r17[1 + j]
        m7[e] = r7[0]
    for e in eightD:
        m5[e] = c5[0]
    for j, e in enumerate(pairs):
        m5[e] = c5[1 + j // 2]
    res = {17: m17, 7: m7}
    if R.random() < 0.5:
        dig = {}
        style = R.randrange(3)
        out = []
        for e in range(22):
            if m5[e] == c5[0]:
                d = R.choice([0, 0, 0, 1, 2, 3, 4]) if style == 0 else (0 if e in six else 1 + (e % 4)) if style == 1 else R.randrange(5)
            else:
                d = dig.setdefault(m5[e], R.randrange(5)) if R.random() < 0.9 else R.randrange(5)
            out.append(m5[e] + 5 * d)
        res[25] = out
    else:
        res[5] = m5
    u = R.random()
    if u < 0.3:
        vals = R.sample(range(11), R.choice([1, 2, 11]))
        res[11] = [R.choice(vals) for _ in range(22)]
    elif u < 0.5:
        vals = R.sample(range(13), R.choice([1, 2, 13]))
        res[13] = [R.choice(vals) for _ in range(22)]
    if R.random() < 0.3:
        q = R.choice(list(res))
        res[q][R.randrange(22)] = R.randrange(q)
    return crt(res)


SEEDS = [([1078, 3500, 4004, 4851, 4851, 5075, 6650, 7777, 7777, 8225, 8360, 8503, 9800, 14795, 15225, 16800, 17655, 18375, 19950, 20229, 21525, 24090], 25025),
         ([5551, 67977, 71435, 95480, 129220, 130403, 168630, 173355, 187005, 192829, 200655, 201025, 238425, 268576, 271502, 274428, 275825, 277354, 313040, 313225, 350625, 388025], 425425)]
for l in open('t14-plain.out'):
    mm = re.match(r'type (.) : A = \[(.*?)\] on Z_(\d+) ', l)
    if mm:
        SEEDS.append(([int(x) for x in mm.group(2).split(',')], int(mm.group(3))))


def step(A, n):
    A = list(A)
    i = R.randrange(22)
    p = R.choice(U.primes_of(n))
    q = p ** U.vp(n, p)
    m = n // q
    r = R.randrange(q)
    A[i] = (A[i] + (r - A[i] % q) * m * pow(m, -1, q)) % n
    return A


def lift25(A, n):
    """5 -> 25 with second digits: the class of fourteen structured, the classes of two together"""
    assert n % 5 == 0 and n % 25 != 0
    m = n // 5
    big = max(range(5), key=lambda c: sum(1 for a in A if a % 5 == c))
    opts = [(10, 1, 1, 1, 1), (6, 1, 1, 1, 1, 4), (8, 1, 1, 1, 1, 2), (6, 3, 3, 1, 1), (6, 5, 1, 1, 1), (4, 4, 2, 2, 2), (6, 2, 2, 2, 2), (14,)]
    sz = R.choice(opts)
    digs = []
    rs = R.sample(range(5), 5)
    for j, s in enumerate(sz[:5]):
        digs += [rs[j]] * s
    R.shuffle(digs)
    lift = {c: R.randrange(5) for c in range(5)}
    out = []
    k = 0
    for a in A:
        if a % 5 == big and k < len(digs):
            d = digs[k]
            k += 1
        else:
            d = lift[a % 5]
        r25 = a % 5 + 5 * d
        out.append((r25 * m * pow(m, -1, 25) + (a % m) * 25 * pow(25, -1, m)) % (25 * m))
    return out, 25 * m


t0 = time.time()
tot = Counter()
kinds = Counter()
forms5 = Counter()
ex = {}
nfail = 0
maxExc14 = 0
maxT2 = 0
maxM = 0


def record(A, n, r):
    global nfail, maxExc14, maxT2, maxM
    tot['multisets'] += 1
    tot['with the list (14,2,2,2,2)'] += r['is14']
    maxM = max(maxM, r['maxM'])
    if r['is14']:
        tot['(14,2,2,2,2) with Exc not empty'] += r['Exc'] > 0
        tot['(14,2,2,2,2) with |Exc| = 8'] += r['Exc'] == 8
        maxExc14 = max(maxExc14, r['Exc'])
        maxT2 = max(maxT2, r['T2'])
        for k, v in r['kinds'].items():
            kinds[k] += v
            tot['(14,2,2,2,2) with the kind ' + str(k)] += 1
            ex.setdefault(k, (n, A))
        for k, v in r['forms5'].items():
            forms5[k] += v
        tot['(14,2,2,2,2) with a least divisor of three primes'] += r['three'] > 0
    if r['fails']:
        nfail += 1
        print('FAIL', A, n, r['fails'][:5], flush=True)
    if r['maxM'] >= 3:
        print('THREE MINIMAL DIVISORS', A, n, flush=True)


while time.time() - t0 < secs:
    if mode == 'k3':
        A, n = gen_k3()
        record(A, n, analyse(A, n))
    elif mode == 'k1':
        A, n = gen_k1()
        if len(U.divisors_gt1(n)) > 56:
            continue
        record(A, n, analyse(A, n))
    elif mode == 'seeds':
        A, n = R.choice(SEEDS)
        if n % 25 and R.random() < 0.6:
            A, n = lift25(A, n)
        for _ in range(R.choice([0, 1, 1, 2])):
            A = step(A, n)
        record(A, n, analyse(A, n))
    else:
        # climb: from a multiset of the third kind (mine or the referee's), keep a change if |Exc| does not fall
        if R.random() < 0.5:
            A, n = SEEDS[0]
        else:
            A, n = gen_k3()
        r = analyse(A, n)
        record(A, n, r)
        for _ in range(25):
            if time.time() - t0 > secs:
                break
            B = step(A, n)
            r2 = analyse(B, n)
            record(B, n, r2)
            if r2['is14'] and r2['Exc'] >= r['Exc']:
                A, r = B, r2
print('fam14', mode, 'seed', seed, ': %d s' % (time.time() - t0))
for k, v in sorted(tot.items()):
    print('  ', k, ':', int(v))
print('   under (14,2,2,2,2): largest |Exc|:', maxExc14, "; largest number of signings bad at some 5^i e'' and not at 5^i:", maxT2, '; largest number of minimal divisors (all multisets):', maxM)
print('   kinds of signings of Exc under (14,2,2,2,2), signings summed:', {str(k): v for k, v in kinds.items()})
print('   members of M divisible by 5 of signings bad at no power of 5, under (14,2,2,2,2) (primes, |sum|, level): signings:', {str(k): v for k, v in sorted(forms5.items(), key=str)})
for k, v in ex.items():
    print('   example of the kind', k, ': on Z_%d' % v[0], v[1])
print('   multisets with a failed clause:', nfail)
