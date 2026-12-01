# Referee's test of Fact E20+, Lemma U20 (a), (b), (c), Lemma V20 (and T20's Remark R1 (i), (iii), R16a's Lemma N20h) on
# multisets of twenty elements on moduli prime to 3.  usage: test20.py MODE SECONDS SEED
import sys, time, random
import numpy as np
from rc_lib import *

H20 = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2)]
N20H = dict(zip(H20, [2178, 2048, 1928, 1920, 1808]))
V20 = [(5, 4, 4, 4, 3), (6, 4, 4, 3, 3)]
VK = {(5, 4, 4, 4, 3): 10, (6, 4, 4, 3, 3): 12}

viol = []
stats = {'n': 0, 'maxN': 0, 'maxExc': 0, 'maxE': 0, 'excsets': 0, 'excpairs': {}, 'byH': {}, 'byV': {}, 'kinds': {},
         'maxN_not44444': 0, 'maxN_other': 0, 'u20a_cases': 0, 'e20_cases': 0, 'constExc': 0}

def check20(A, n, rng, tag):
    m = len(A)
    assert m == 20 and n % 3 != 0
    fac = factorize(n)
    divs = divisors(n)
    mask = bad_masks(A, divs, rng)
    sel = np.flatnonzero(((mask & np.uint64(1)) == 0) & (mask != 0))
    msel = mask[sel]
    vals, counts = np.unique(msel, return_counts=True)
    live = {p: live_levels(A, p, a) for p, a in fac.items()}
    Np = 2 * len(sel)
    exc = 0
    E = 0
    notE = 0
    excvals = []
    fs = first_split(A, 5, fac[5]) if 5 in fac else None
    full5 = fs is not None and len(fs[1]) == 5
    forms = set()
    if 7 in live and live[7]:
        l1 = live[7][0]
        forms.add(7 ** l1)
        for a in live.get(11, []):
            forms.add(11 ** a * 7 ** l1)
        for c in live.get(13, []):
            forms.add(13 ** c * 7 ** l1)
    def V(msg):
        viol.append((tag, n, list(A), msg))
        print('VIOLATION', tag, n, list(A), msg, flush=True)
    for v, c in zip(vals, counts):
        v = int(v)
        D = [divs[k] for k in range(1, len(divs)) if (v >> k) & 1]
        M = minimal(D)
        for e in M:
            if not toplive(A, e, fac):
                V('F2: minimal divisor %d without live top levels' % e)
        D15 = [d for d in D if d % 5]
        if D15:
            E += 2 * c
            stats['e20_cases'] += 1
            least = min(D15)
            if any(d % least for d in D15):
                V('E20+: no least divisor prime to 15: %s' % D15)
            if least not in forms:
                V('E20+: least divisor %d not of the three forms %s (live %s)' % (least, sorted(forms), live))
            kind = maxprime(least)
            stats['kinds'][kind] = stats['kinds'].get(kind, 0) + 1
        else:
            notE += 2 * c
        pw5 = [d for d in D if set(factorize(d)) == {5}]
        if pw5:
            k5 = min(pw5)
            if len(M) > 1:
                stats['u20a_cases'] += 1
            for e in M:
                if e != k5 and maxprime(e) < 11:
                    V('U20(a): second minimal divisor %d beside %d' % (e, k5))
        if all(maxprime(e) <= 7 for e in M) and len(M) != 1:
            V('U20(b): minimal divisors %s' % M)
        if len(M) >= 2:
            exc += 2 * c
            excvals.append(v)
            key = tuple(sorted(M))
            stats['excpairs'][key] = stats['excpairs'].get(key, 0) + 1
            if not any(maxprime(e) in (11, 13, 17) for e in M):
                V('U20(b): Exc signing with minimal divisors %s' % M)
        if full5 and fs[1] in H20:
            if not D15 and 5 ** fs[0] not in D:
                V('N20h: signing neither in Pure_i nor in E: %s' % D)
    if exc > 120:
        V('U20(b): |Exc| = %d' % exc)
    if E > 128:
        V('E20: |E| = %d' % E)
    if Np > 2178:
        V('N20: |N\'| = %d' % Np)
    isH = full5 and fs[1] in H20
    if isH:
        s = fs[1]
        if Np > N20H[s]:
            V('N20h: |N\'| = %d for %s' % (Np, s))
        if s != (4, 4, 4, 4, 4) and exc:
            V('U20(c): |Exc| = %d under %s' % (exc, s))
        if s == (4, 4, 4, 4, 4) and exc:
            eidx = sel[np.isin(msel, np.array(excvals, dtype=np.uint64))]
            if not (len(eidx) == 1 and int(eidx[0]) == (1 << (m - 1)) - 1):
                V('U20(c): Exc under (4,4,4,4,4) is not the two constant signings: %s' % list(eidx[:5]))
            else:
                stats['constExc'] += 1
        b = stats['byH'].setdefault(s, [0, 0, 0])
        b[0] += 1
        b[1] = max(b[1], Np)
        b[2] = max(b[2], exc)
    if not (isH and fs[1] == (4, 4, 4, 4, 4)):
        stats['maxN_not44444'] = max(stats['maxN_not44444'], Np)
        if Np > 2048:
            V('R1(i): |N\'| = %d without (4,4,4,4,4)' % Np)
    if not (isH and fs[1] in H20[:2]):
        stats['maxN_other'] = max(stats['maxN_other'], Np)
        if Np > 1928:
            V('R1(iii): |N\'| = %d without (4,4,4,4,4), (6,4,4,4,2)' % Np)
    if full5 and fs[1] in V20:
        s = fs[1]
        if Np > 140:
            V('V20: |N\'| = %d for %s' % (Np, s))
        if Np > 128:
            print('NOTE V-list with |N\'| = %d above 128' % Np, n, list(A), flush=True)
        if notE:
            stats['v_ki'] = stats.get('v_ki', 0) + 1
            stats['v_ki_maxN'] = max(stats.get('v_ki_maxN', 0), Np)
            stats['v_ki_maxE'] = max(stats.get('v_ki_maxE', 0), E)
        if notE > VK[s]:
            V('V20: %d signings of N\' outside E for %s (proof: at most %d)' % (notE, s, VK[s]))
        b = stats['byV'].setdefault(s, [0, 0, 0])
        b[0] += 1
        b[1] = max(b[1], Np)
        b[2] = max(b[2], notE)
    stats['n'] += 1
    stats['maxN'] = max(stats['maxN'], Np)
    stats['maxE'] = max(stats['maxE'], E)
    if exc:
        stats['excsets'] += 1
    stats['maxExc'] = max(stats['maxExc'], exc)
    return Np, exc, E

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

NAMED = [
    ('R16a Remark U20', 455, [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104]),
    ('R16a Remark E20prime', 1001, [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]),
    ('U20 Z455 b', 455, [105, 285, 25, 35, 91, 301, 371, 441, 154, 224, 434, 84, 428, 168, 233, 413, 272, 112, 402, 147]),
    ('U20 Z5005 a', 5005, [629, 1716, 1574, 884, 143, 3639, 4164, 1980, 4234, 4899, 3149, 3254, 4374, 4914, 2659, 572, 2589, 489, 4134, 3429]),
    ('U20 Z5005 b', 5005, [4340, 2695, 4718, 4991, 4585, 3010, 3717, 1820, 3145, 3695, 2859, 4655, 3325, 1715, 3255, 3535, 340, 1750, 3750, 2430]),
    ('U20 Z5005 c', 5005, [1189, 143, 2694, 2204, 2939, 715, 3861, 1679, 3432, 4794, 4689, 4584, 3674, 2904, 3184, 4004, 2574, 4444, 3674, 4164]),
    ('U20 Z5005 d', 5005, [3500, 1330, 2573, 2205, 3145, 3860, 2485, 3145, 4165, 2310, 3920, 2065, 285, 2001, 3325, 142, 2275, 1429, 4725, 3290]),
]
AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]

def perturb(A, n, rnd, k):
    qs = coords(n)
    A = list(A)
    for _ in range(k):
        j = rnd.randrange(len(A))
        res = [A[j] % q for q in qs]
        t = rnd.randrange(len(qs))
        mode = rnd.random()
        if mode < 0.5:
            res[t] = rnd.randrange(qs[t])
        else:  # copy this coordinate from another element
            res[t] = A[rnd.randrange(len(A))] % qs[t]
        A[j] = crt(res, qs)
    return A

MENU = {
    5: [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (5, 4, 4, 4, 3), (6, 4, 4, 3, 3),
        (10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (16, 1, 1, 1, 1), (20,), (10, 10), (14, 6)],
    7: [(4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2), (14, 1, 1, 1, 1, 1, 1), (20,), (14, 6), (12, 8),
        (10, 10), (13, 7), (8, 6, 6), (4, 4, 4, 4, 2, 2)],
    11: [(10,) + (1,) * 10, (6, 5) + (1,) * 9, (8, 3) + (1,) * 9, (6, 3, 3) + (1,) * 8, (20,), (2,) * 10, (9,) + (1,) * 11],
    13: [(8,) + (1,) * 12, (6, 3) + (1,) * 11, (20,), (7,) + (1,) * 13, (14, 6)],
}

def deal(n, rnd):
    """twenty elements: for each prime power coordinate a size list from the menu; blocks of two elements move together
    with probability 1/2 (aligned), the order of the classes is shuffled or kept."""
    qs = coords(n)
    m = 20
    cols = []
    for q in qs:
        p = min(factorize(q))
        sizes = list(rnd.choice([o for o in MENU[p] if len(o) <= p and sum(o) == m]))
        if rnd.random() < 0.15:  # a random size list
            k = rnd.randint(2, min(p, 8))
            cuts = sorted(rnd.sample(range(1, m), k - 1))
            sizes = [b - a for a, b in zip([0] + cuts, cuts + [m])]
        resid = rnd.sample(range(p), len(sizes))
        col = []
        for s, r in zip(sizes, resid):
            col += [r] * s
        if q > p:  # second level: refine one class (or all) by a second size list
            col2 = []
            start = 0
            for s, r in zip(sizes, resid):
                opts = [o for o in MENU[p] if sum(o) == s and len(o) <= p]
                if s >= p and rnd.random() < 0.7:
                    # split the class of s elements into p or fewer subclasses
                    if opts and rnd.random() < 0.8:
                        sub = list(rnd.choice(opts))
                    else:
                        k = rnd.randint(2, p)
                        if s > k:
                            cuts = sorted(rnd.sample(range(1, s), k - 1))
                            sub = [b - a for a, b in zip([0] + cuts, cuts + [s])]
                        else:
                            sub = [s]
                    rr = rnd.sample(range(p), len(sub))
                    for ss, t in zip(sub, rr):
                        col2 += [r + p * t] * ss
                else:
                    col2 += [r + p * rnd.randrange(p)] * s
            col = col2
        style = rnd.random()
        if style < 0.35:
            pass  # keep the block order
        elif style < 0.7:  # shuffle pairs
            pairs = [col[2 * i:2 * i + 2] for i in range(m // 2)]
            # re-pair: sort so that equal residues are paired, then shuffle the pairs
            rnd.shuffle(pairs)
            col = [x for pr in pairs for x in pr]
        else:
            rnd.shuffle(col)
        cols.append(col)
    return [crt([cols[t][j] for t in range(len(qs))], qs) for j in range(m)]

def main():
    mode, secs, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
    rnd = random.Random(seed)
    rng = np.random.default_rng(seed)
    t0 = time.time()
    if mode == 'named':
        for name, n, A in NAMED:
            Np, exc, E = check20(A, n, rng, name)
            print('%-22s Z_%d: |N\'| = %d, |Exc| = %d, |E| = %d' % (name, n, Np, exc, E), flush=True)
        # A_X of R16a with two more elements
        while time.time() - t0 < secs:
            A = AX + [rnd.randrange(5005), rnd.randrange(5005)]
            if rnd.random() < 0.5:
                A = perturb(AX + [AX[rnd.randrange(18)], AX[rnd.randrange(18)]], 5005, rnd, 2)
            check20(A, 5005, rng, 'AX+2')
    elif mode == 'perturb':
        while time.time() - t0 < secs:
            name, n, A = rnd.choice(NAMED)
            k = rnd.choice([1, 1, 2, 2, 3])
            check20(perturb(A, n, rnd, k), n, rng, name + ' perturbed %d' % k)
    elif mode == 'vbuild':
        while time.time() - t0 < secs:
            n = rnd.choice([35, 35, 385, 455, 245])
            qs = coords(n)
            r5 = rnd.sample(range(5), 5)
            x = rnd.randrange(7)
            if rnd.random() < 0.5:
                blocks = [(r5[0], [0, 1, 2]), (r5[1], [3, 4, 5, 6]), (r5[2], [3, 4, 5, 6]), (r5[3], [3, 4, 5, 6]), (r5[4], [0, 1, 2, x, x])]
            else:
                blocks = [(r5[0], [0, 1, 2]), (r5[1], [0, 1, 2]), (r5[2], [3, 4, 5, 6]), (r5[3], [3, 4, 5, 6]), (r5[4], [3, 4, 5, 6, x, x])]
            A = []
            for c5, l7 in blocks:
                for c7 in l7:
                    res = []
                    for q in qs:
                        if q == 5:
                            res.append(c5)
                        elif q == 7:
                            res.append(c7)
                        elif q == 49:
                            res.append(c7 + 7 * 3)
                        else:
                            res.append(rnd.choice([0, 0, 0, rnd.randrange(q)]))
                    A.append(crt(res, qs))
            k = rnd.choice([0, 0, 1, 1, 2])
            if k:
                A = perturb(A, n, rnd, k)
            check20(A, n, rng, 'vbuild')
    elif mode == 'deal':
        mods = [5005, 455, 385, 1001, 2275, 1925, 1225, 175, 875, 245, 2695, 3185, 35, 6125, 8575, 25025 // 5 * 5]
        while time.time() - t0 < secs:
            n = rnd.choice(mods)
            check20(deal(n, rnd), n, rng, 'deal')
    print('mode', mode, 'seed', seed, 'seconds %.0f' % (time.time() - t0))
    for k, v in stats.items():
        print('  ', k, v)
    print('violations:', len(viol))
    print('done')

main()
