# NUM-B: exact test of the rows of Lemma S23 on small moduli.  Counter of my own, from the definition:
# a signing eps is bad at d iff sum eps_b x^(b mod d) is 0 modulo the cyclotomic polynomial Phi_d (integer arithmetic);
# all signings with first sign + (2^22), by two halves of eleven signs matched through a dictionary; counts doubled.
# usage: nb_rows_test.py SEED SECONDS
import sys, time, random
import numpy as np

src = open('nb_table.py').read()
src = src[:src.rindex('main()')]
G = {}
exec(src, G)
NB = G['NB']
ROWS = {}
for sp in G['splits'](23):
    name, II, III = G['row'](sp)
    if name != 'single3':
        ROWS[sp] = (name, II, III, NB + II + III)


def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def polydiv(a, b):          # exact division, b monic
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for k in range(len(q) - 1, -1, -1):
        c = a[k + len(b) - 1]
        q[k] = c
        if c:
            for j, y in enumerate(b):
                a[k + j] -= c * y
    assert not any(a), 'division not exact'
    return q


CYC = {}


def cyclo(n):
    if n in CYC:
        return CYC[n]
    p = [-1] + [0] * (n - 1) + [1]
    for k in range(1, n):
        if n % k == 0:
            p = polydiv(p, cyclo(k))
    CYC[n] = p
    return p


POW = {}


def powers(d):
    """P[b] = x^b modulo Phi_d, b = 0..d-1, integer vectors of length phi(d)"""
    if d in POW:
        return POW[d]
    phi = cyclo(d)
    k = len(phi) - 1
    P = np.zeros((d, k), dtype=np.int64)
    v = [0] * k
    v[0] = 1
    if k == 1 and d == 1:
        P[0, 0] = 1
        POW[d] = P
        return P
    for b in range(d):
        P[b] = v
        w = [0] + v              # times x
        c = w[k]
        w = w[:k]
        if c:
            for j in range(k):
                w[j] -= c * phi[j]
        v = w
    POW[d] = P
    return P


SG = np.array([[1 if (i >> k) & 1 == 0 else -1 for k in range(11)] for i in range(2048)], dtype=np.int64)


def bad_at(B, d):
    """boolean 2048 x 2048: [h, l] true iff the signing (+ on B[0], pattern l on B[1..11], pattern h on B[12..22]) is bad at d"""
    P = powers(d)
    V = P[[b % d for b in B]]
    lo = SG @ V[1:12]
    hi = SG @ V[12:23] + V[0]
    out = np.zeros((2048, 2048), dtype=bool)
    dic = {}
    for l in range(2048):
        dic.setdefault(lo[l].tobytes(), []).append(l)
    nh = -hi
    for h in range(2048):
        ls = dic.get(nh[h].tobytes())
        if ls:
            out[h, ls] = True
    return out


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3
        k += 1
    return k


def first_split(B, n):
    j = 1
    while n % 3 ** j == 0:
        cls = {}
        for b in B:
            cls[b % 3 ** j] = cls.get(b % 3 ** j, 0) + 1
        if len(cls) > 1:
            return j, tuple(sorted(cls.values(), reverse=True))
        j += 1
    return None, (len(B),)


def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n


def gen(rng, sp, mods3, others):
    """a multiset with 3-split sp at level j0 (1 or 2), each class split again at the next level of 3 when the modulus has it;
    residues modulo the other prime powers skewed towards few classes"""
    p3 = mods3                       # power of 3 in the modulus
    k3 = v3(p3)
    j0 = rng.randint(1, max(1, k3 - 1)) if k3 >= 2 and rng.random() < 0.8 else rng.randint(1, k3)
    base = rng.randrange(3 ** (j0 - 1))
    digs = rng.sample(range(3), len(sp))
    B3 = []
    for size, dg in zip(sp, digs):
        r0 = base + dg * 3 ** (j0 - 1)
        rest = k3 - j0
        if rest == 0:
            B3 += [r0] * size
            continue
        mode = rng.random()
        hi_rand = [rng.randrange(3 ** (rest - 1)) for _ in range(3)] if rest >= 1 else [0, 0, 0]
        if mode < 0.25 or size < 3:
            t = rng.randrange(3 ** rest)
            B3 += [r0 + t * 3 ** j0] * size
        elif mode < 0.85:
            # three subclasses at level j0 + 1, of one parity when possible
            a = rng.randint(1, size - 2)
            b = rng.randint(1, size - a - 1)
            c = size - a - b
            if rng.random() < 0.8:
                for _ in range(50):
                    a = rng.randint(1, size - 2)
                    b = rng.randint(1, size - a - 1)
                    c = size - a - b
                    if a % 2 == b % 2 == c % 2:
                        break
            for cnt, t in zip((a, b, c), range(3)):
                B3 += [r0 + (t + 3 * hi_rand[t]) * 3 ** j0] * cnt
        else:
            for _ in range(size):
                B3.append(r0 + rng.randrange(3 ** rest) * 3 ** j0)
    Bo = []
    for q in others:
        style = rng.random()
        if q in (5, 7, 11) and style < 0.45:
            # directed: (a) all of B heavy at q with the q - 1 single elements inside one class of 3 (so that signings bad at
            # 3^j0 * q exist when the parities allow), or (b) every class of 3 heavy at q by itself (signings of II inside N)
            col = [0] * 23
            starts = []
            pos = 0
            for size in sp:
                starts.append((pos, size))
                pos += size
            if rng.random() < 0.6:
                cands = [st for st in starts if st[1] >= q - 1]
                if cands:
                    st, size = rng.choice(cands)
                    for k, i in enumerate(rng.sample(range(st, st + size), q - 1)):
                        col[i] = k + 1
                else:
                    for k, i in enumerate(rng.sample(range(23), q - 1)):
                        col[i] = k + 1
            else:
                for st, size in starts:
                    if size >= q:
                        for k, i in enumerate(rng.sample(range(st, st + size), q - 1)):
                            col[i] = k + 1
                    elif size >= 2 and rng.random() < 0.5:
                        col[st] = rng.randrange(q)
            if rng.random() < 0.3:
                i = rng.randrange(23)
                col[i] = rng.randrange(q)
        elif style < 0.3:
            col = [0] * 23
            for i in rng.sample(range(23), rng.randint(0, 8)):
                col[i] = rng.randrange(q)
        elif style < 0.6:          # per class of 3 skewed
            col = []
            for size in sp:
                home = rng.randrange(q)
                col += [home if rng.random() < 0.75 else rng.randrange(q) for _ in range(size)]
        elif style < 0.8:
            col = [rng.randrange(min(q, 3)) for _ in range(23)]
        else:
            col = [rng.randrange(q) for _ in range(23)]
        Bo.append(col)
    B = []
    for i in range(23):
        B.append(crt([B3[i]] + [col[i] for col in Bo], [p3] + list(others)))
    rng.shuffle(B)
    return B


def main():
    seed = int(sys.argv[1])
    secs = float(sys.argv[2])
    rng = random.Random(seed)
    MODS = [(9, ()), (9, (5,)), (9, (7,)), (9, (5, 7)), (27, (5,)), (27, ()), (3, (5, 7)), (9, (25,)), (27, (7,)), (3, (5, 7, 11)), (9, (11,)), (9, (5, 11))]
    t0 = time.time()
    rows = sorted(ROWS)
    cnt = 0
    met = {}
    best = {}
    nIIIpos = 0
    nIIpos = 0
    fails = 0
    mism = 0
    while time.time() - t0 < secs:
        sp = rows[cnt % len(rows)] if rng.random() < 0.85 else rng.choice([(19, 3, 1), (17, 3, 3), (15, 5, 3), (13, 5, 5), (13, 7, 3), (21, 2), (19, 2, 2)])
        p3, others = rng.choice(MODS)
        n = p3
        for q in others:
            n *= q
        B = gen(rng, sp, p3, others)
        j0, got = first_split(B, n)
        cnt += 1
        if got not in ROWS:
            mism += 1
            continue
        name, cII, cIII, crow = ROWS[got]
        Nset = np.zeros((2048, 2048), dtype=bool)
        IIset = np.zeros((2048, 2048), dtype=bool)
        IIIset = np.zeros((2048, 2048), dtype=bool)
        for d in divisors(n):
            bd = bad_at(B, d)
            k = v3(d)
            if k == 0:
                Nset |= bd
            elif j0 is None or k < j0:
                # Lemma T: bad at e as well -- ASSERT it
                e = d // 3 ** k
                assert not (bd & ~bad_at(B, e)).any(), ('Lemma T first case fails', B, n, d)
                Nset |= bd
            elif k == j0:
                IIset |= bd
            else:
                IIIset |= bd
        nN = 2 * int(Nset.sum())
        nII = 2 * int(IIset.sum())
        nIIout = 2 * int((IIset & ~Nset).sum())
        nIII = 2 * int(IIIset.sum())
        tot = 2 * int((Nset | IIset | IIIset).sum())
        ok = nN <= NB and nIII <= cIII and tot <= crow
        if len(got) <= 2:
            ok = ok and nIIout == 0
        else:
            ok = ok and nII <= cII
        if not ok:
            fails += 1
            print('FAILURE', got, 'n', n, 'B', B, 'N', nN, 'II', nII, 'II outside N', nIIout, 'III', nIII, 'total', tot, 'row', ROWS[got], flush=True)
        met[got] = met.get(got, 0) + 1
        nIIIpos += nIII > 0
        nIIpos += nII > 0
        b = best.setdefault(got, [0, 0, 0, 0])
        b[0] = max(b[0], nN)
        b[1] = max(b[1], nII)
        b[2] = max(b[2], nIII)
        b[3] = max(b[3], tot)
    print('seed', seed, 'seconds', round(time.time() - t0), ': multisets of twenty-three elements counted exactly:', sum(met.values()),
          '; different rows met:', len(met), 'of', len(ROWS), '; with II not empty:', nIIpos, '; with III not empty:', nIIIpos,
          '; generated with a 3-split outside the rows (the main case), skipped:', mism, '; FAILURES:', fails)
    print('ASSERTED in each: |N| <= 237866; |III| <= column III; |II| <= column II (rows of three classes), II inside N (rows of at most two classes); '
          'count <= row; bad at 3^j e with j below the split level => bad at e')
    print('rows not met:', [r for r in rows if r not in met])
    q = sorted(((best[r][1] / ROWS[r][1], r, best[r][1], ROWS[r][1]) for r in best if ROWS[r][1]), reverse=True)[:6]
    print('largest II / column II:', [(round(a, 4), r, x, y) for a, r, x, y in q])
    q = sorted(((best[r][2] / ROWS[r][2], r, best[r][2], ROWS[r][2]) for r in best if ROWS[r][2]), reverse=True)[:6]
    print('largest III / column III:', [(round(a, 4), r, x, y) for a, r, x, y in q])
    q = sorted(((best[r][3] / ROWS[r][3], r, best[r][3], ROWS[r][3]) for r in best), reverse=True)[:6]
    print('largest count / row:', [(round(a, 4), r, x, y) for a, r, x, y in q])
    for r in rows:
        if r in best:
            print('  ', r, 'met', met[r], 'largest N, II, III, count:', best[r], 'row:', ROWS[r][1:])


main()
