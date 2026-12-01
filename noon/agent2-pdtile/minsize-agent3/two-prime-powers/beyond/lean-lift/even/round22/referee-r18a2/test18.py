# Referee's test of Lemma I22 (with the parts of Proposition 1 that it uses) on multisets of twenty-two elements with
# first split (18,2,2).  usage: test18.py MODE SECONDS SEED
import sys, time, random
import numpy as np
from rc_lib import *

viol = []
st = {'n': 0, 'maxS': 0, 'maxS_notboth': 0, 'maxS_6442': 0, 'with_doubles': 0, 'max_doubles': 0, 'maxSminusNA': -10 ** 9,
      'max_out0': 0, 'equalityI22a': 0, 'S_eq_NA_plus_Exc_with_Exc': 0, 'maxExcA': 0, 'both44444': 0, 'maxS_both44444': 0,
      'best': None}

def split3(B, n):
    a3 = factorize(n).get(3, 0)
    for j in range(1, a3 + 1):
        cl = {}
        for t, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(t)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=len, reverse=True)
    return None

def nprime20(A, m3, rng):
    divs = divisors(m3)
    mask = bad_masks(A, divs, rng)
    inN = ((mask & np.uint64(1)) == 0) & (mask != 0)
    vals = np.unique(mask[inN])
    excvals = []
    for v in vals:
        v = int(v)
        D = [divs[k] for k in range(1, len(divs)) if (v >> k) & 1]
        if len(minimal(D)) >= 2:
            excvals.append(v)
    inExc = inN & np.isin(mask, np.array(excvals, dtype=np.uint64)) if excvals else np.zeros(len(mask), dtype=bool)
    a5 = factorize(m3).get(5, 0)
    fs = first_split(A, 5, a5) if a5 else None
    s5 = fs[1] if fs is not None and len(fs[1]) == 5 else None
    return inN, inExc, s5

def check18(B, n, rng, tag):
    def V(msg):
        viol.append((tag, n, list(B), msg))
        print('VIOLATION', tag, n, list(B), msg, flush=True)
    sp = split3(B, n)
    if sp is None or [len(c) for c in sp[1]] != [18, 2, 2]:
        return None
    j0, cls = sp
    order = cls[0] + cls[1] + cls[2]
    B = [B[t] for t in order]          # C first (18), then P, then P'
    C, P, Pp = B[:18], B[18:20], B[20:]
    a3 = factorize(n)[3]
    m3 = n // 3 ** a3
    divs = divisors(n)
    mask = bad_masks(B, divs, rng)
    def bits(cond):
        return np.uint64(sum(1 << k for k, d in enumerate(divs) if cond(d)))
    def v3(d):
        k = 0
        while d % 3 == 0:
            d //= 3
            k += 1
        return k
    be = bits(lambda d: d > 1 and d % 3 != 0)
    b2 = bits(lambda d: v3(d) == j0)
    notF0 = (mask & np.uint64(1)) == 0
    out0 = 2 * int((notF0 & (mask != 0)).sum())
    Np = notF0 & ((mask & be) != 0)
    II = np.flatnonzero(notF0 & ((mask & b2) != 0))
    sgn = ((II[:, None] >> np.arange(21)) & 1) * 2 - 1
    sC = 1 + sgn[:, :17].sum(axis=1)
    sP = sgn[:, 17:19].sum(axis=1)
    sPp = sgn[:, 19:21].sum(axis=1)
    isT = (sC == sP) & (sP == sPp)
    Sp_ = II[~isT]
    if not np.all(sP[~isT] == sPp[~isT]):
        V('Proposition 1: a signing of S\' with different sums on the two pairs')
    if np.any(sC[~isT] == sP[~isT]):
        V('Proposition 1: tau = sigma(C) in S\'')
    tau = sP[~isT]
    low = Sp_ & ((1 << 17) - 1)
    iA = low | ((~(Sp_ >> 17) & 3) << 17)
    iA2 = low | ((~(Sp_ >> 19) & 3) << 17)
    A = [x % m3 for x in C + P]
    A2 = [x % m3 for x in C + Pp]
    inNA, inExcA, s5A = nprime20(A, m3, rng)
    inNA2, inExcA2, s5A2 = nprime20(A2, m3, rng)
    if not np.all(inNA[iA]):
        V('Proposition 1: eta(eps) not in N\'(A) for some eps in S\'')
    if not np.all(inNA2[iA2]):
        V('Proposition 1: eta\'(eps) not in N\'(A\') for some eps in S\'')
    inS = ~Np[Sp_]
    nS = 2 * int(inS.sum())
    res = {}
    for name, idx, inN_, inExc_ in (('A', iA[inS], inNA, inExcA), ('A2', iA2[inS], inNA2, inExcA2)):
        u, cnt = np.unique(idx, return_counts=True)
        if len(cnt) and cnt.max() > 2:
            V('I22 (a): eta is %d-to-one on S (%s)' % (cnt.max(), name))
        dbl = u[cnt >= 2]
        if len(dbl) and not np.all(inExc_[dbl]):
            V('I22 (a): two signings of S with one eta outside Exc (%s)' % name)
        if len(dbl):
            td = tau[inS][np.isin(idx, dbl)]
            if np.any(td != 0):
                V('I22 (a): a double with tau != 0 (%s)' % name)
        nN = 2 * int(inN_.sum())
        nE = 2 * int(inExc_.sum())
        if nS > nN + nE:
            V('I22 (a): |S| = %d > |N\'| + |Exc| = %d + %d (%s)' % (nS, nN, nE, name))
        res[name] = (nN, nE, 2 * len(dbl))
    both = s5A == (4, 4, 4, 4, 4) and s5A2 == (4, 4, 4, 4, 4)
    if nS > 2180:
        V('I22 (b): |S| = %d' % nS)
    if nS > 2178:
        print('NOTE |S| = %d above 2178' % nS, tag, n, B, flush=True)
    if not both and nS > 2168:
        V('I22 (b): |S| = %d, not both (4,4,4,4,4)' % nS)
    if (s5A == (6, 4, 4, 4, 2) or s5A2 == (6, 4, 4, 4, 2)) and nS > 2048:
        V('I22 (b): |S| = %d under (6,4,4,4,2)' % nS)
    if out0 > 131498:
        print('RECORD BEATEN: %d bad signings outside sum 0' % out0, n, B, flush=True)
        V('more than 131498')
    st['n'] += 1
    if nS > st['maxS']:
        st['maxS'] = nS
        st['best'] = (n, list(B), nS, res, s5A, s5A2, out0)
    if both:
        st['both44444'] += 1
        st['maxS_both44444'] = max(st['maxS_both44444'], nS)
    else:
        st['maxS_notboth'] = max(st['maxS_notboth'], nS)
    if s5A == (6, 4, 4, 4, 2) or s5A2 == (6, 4, 4, 4, 2):
        st['maxS_6442'] = max(st['maxS_6442'], nS)
    d = max(res['A'][2], res['A2'][2])
    if d:
        st['with_doubles'] += 1
        st['max_doubles'] = max(st['max_doubles'], d)
        if st['with_doubles'] <= 4:
            print('DOUBLE', tag, n, list(B), 'S', nS, res, s5A, s5A2, 'out0', out0, flush=True)
    st['maxSminusNA'] = max(st['maxSminusNA'], nS - min(res['A'][0], res['A2'][0]))
    st['maxExcA'] = max(st['maxExcA'], res['A'][1], res['A2'][1])
    for nm in ('A', 'A2'):
        if nS == res[nm][0] + res[nm][1]:
            st['equalityI22a'] += 1
            if res[nm][1]:
                st['S_eq_NA_plus_Exc_with_Exc'] += 1
    st['max_out0'] = max(st['max_out0'], out0)
    return nS, res, s5A, s5A2, out0

def crt(res, qs):
    n = 1
    for q in qs:
        n *= q
    x = 0
    for r, q in zip(res, qs):
        N = n // q
        x += r * N * pow(N, -1, q)
    return x % n

def coords(n):
    return [p ** a for p, a in sorted(factorize(n).items())]

NAMED20 = [
    (455, [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104]),
    (1001, [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]),
    (455, [105, 285, 25, 35, 91, 301, 371, 441, 154, 224, 434, 84, 428, 168, 233, 413, 272, 112, 402, 147]),
    (5005, [629, 1716, 1574, 884, 143, 3639, 4164, 1980, 4234, 4899, 3149, 3254, 4374, 4914, 2659, 572, 2589, 489, 4134, 3429]),
    (5005, [4340, 2695, 4718, 4991, 4585, 3010, 3717, 1820, 3145, 3695, 2859, 4655, 3325, 1715, 3255, 3535, 340, 1750, 3750, 2430]),
    (5005, [1189, 143, 2694, 2204, 2939, 715, 3861, 1679, 3432, 4794, 4689, 4584, 3674, 2904, 3184, 4004, 2574, 4444, 3674, 4164]),
    (5005, [3500, 1330, 2573, 2205, 3145, 3860, 2485, 3145, 4165, 2310, 3920, 2065, 285, 2001, 3325, 142, 2275, 1429, 4725, 3290]),
]
MENU = {5: [(4, 4, 4, 4, 4), (4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2)],
        7: [(4, 4, 4, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2)],
        11: [(2,) * 10, (4,) + (2,) * 8, (20,)], 13: [(20,), (2,) * 10]}

def deal20(m3, rnd):
    qs = coords(m3)
    cols = []
    for q in qs:
        sizes = list(rnd.choice(MENU[q]))
        resid = rnd.sample(range(q), len(sizes))
        col = []
        for s, r in zip(sizes, resid):
            col += [r] * s
        pairs = [col[2 * i:2 * i + 2] for i in range(10)]
        rnd.shuffle(pairs)
        cols.append([x for pr in pairs for x in pr])
    return [crt([cols[t][j] for t in range(len(qs))], qs) for j in range(20)]

def build(A, m3, rnd, mixmode):
    """B on Z_(3*m3): C = A less two elements in the class 0 modulo 3, P = these two in the class 1, P' in the class 2
    with every coordinate of (q, q') equal to that of (p1, p2) or of (p2, p1) (mixmode 'mix'), or all equal to (p1, p2)
    ('copy'), or random ('rand')."""
    qs = coords(m3)
    i, j = rnd.sample(range(20), 2)
    if rnd.random() < 0.3:
        i = 2 * rnd.randrange(10)
        j = i + 1
    p1, p2 = A[i], A[j]
    C = [A[t] for t in range(20) if t not in (i, j)]
    r1 = [p1 % q for q in qs]
    r2 = [p2 % q for q in qs]
    if mixmode == 'copy':
        q1, q2 = r1, r2
    elif mixmode == 'mix':
        sw = [rnd.random() < 0.5 for _ in qs]
        if m3 == 5005 and rnd.random() < 0.7:
            sw = rnd.choice([[False, True, False, True], [False, True, True, False]])
        if m3 == 455 and rnd.random() < 0.7:
            sw = [False, True, True]
        q1 = [b if s else a for a, b, s in zip(r1, r2, sw)]
        q2 = [a if s else b for a, b, s in zip(r1, r2, sw)]
    else:
        q1 = [rnd.randrange(q) for q in qs]
        q2 = [rnd.randrange(q) for q in qs]
    n = 3 * m3
    Q = [3] + qs
    B = [crt([0] + [c % q for q in qs], Q) for c in C] + [crt([1] + r1, Q), crt([1] + r2, Q)] + [crt([2] + q1, Q), crt([2] + q2, Q)]
    return B, n

def main():
    mode, secs, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
    rnd = random.Random(seed)
    rng = np.random.default_rng(seed)
    t0 = time.time()
    if mode == 'record':
        pairs = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
        B = sorted(pairs + pairs)
        r = check18(B, 93555, rng, 'record')
        print('the record on Z_93555: |S| = %d, (|N\'(A)|, |Exc(A)|, doubles) = %s, 5-lists of A, A\': %s, %s; bad outside sum 0: %d; in all %d'
              % (r[0], r[1], r[2], r[3], r[4], r[4] + 705432), flush=True)
        assert r[4] == 131498 and r[0] == 2048
    elif mode == 'named':
        while time.time() - t0 < secs:
            m3, A = rnd.choice(NAMED20)
            B, n = build(A, m3, rnd, rnd.choice(['mix', 'mix', 'mix', 'copy', 'rand']))
            check18(B, n, rng, 'named20+pairs')
    elif mode == 'deal':
        while time.time() - t0 < secs:
            m3 = rnd.choice([35, 35, 385, 455])
            A = deal20(m3, rnd)
            B, n = build(A, m3, rnd, rnd.choice(['mix', 'copy', 'copy', 'rand']))
            check18(B, n, rng, 'deal20+pairs')
    print('mode', mode, 'seed', seed, 'seconds %.0f' % (time.time() - t0))
    for k, v in st.items():
        print('  ', k, v)
    print('violations:', len(viol))
    print('done')

main()
