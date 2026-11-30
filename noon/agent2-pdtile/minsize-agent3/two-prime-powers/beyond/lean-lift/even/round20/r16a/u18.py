"""R16a: test of Lemma U18 (the least divisor) on multisets A of m = eighteen elements on moduli prime to 3 (exact, lib18.bad_at).
For every signing eta outside F0 (first sign +) with D(eta) = {d | n, d > 1 : eta bad at d} not empty:
 COUNTED, not asserted (so that every failure is seen): whether one member of D(eta) divides all the others; the failures
 are printed with the multiset, its classes at each prime power, the signing's sum and D(eta).
 ASSERTED: |N'| <= 544 (T18's Lemma N18).
builders: 'blocks' (random partitions into blocks at each prime, as R14a's u16.py) and 'tmpl' (one full group with single
elements at a prime q in 7, 11, 13, 17 or 5, the other subclasses T with residues at other primes that give T + b0 bad
signings there; heavy structures of 5; two levels; then one or two residues redrawn in a third of the cases).
usage: u18.py SEED SECONDS [blocks|tmpl] [m]"""
import sys, time, random
import numpy as np
from collections import Counter
import lib18
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); MODE = sys.argv[3] if len(sys.argv) > 3 else 'blocks'
M = int(sys.argv[4]) if len(sys.argv) > 4 else 18
AM = lib18.signs(M); SUM = AM.sum(axis=1, dtype=np.int64)
MODS = [5005, 385, 1925, 455, 715, 175, 35, 55, 65, 77, 91, 245, 875, 2275, 3575, 2695, 1225, 5, 25, 125, 7, 49, 85, 119, 595, 187, 221, 1001, 605, 539, 847, 325, 845]
def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        m = n // q; x += r * m * pow(m, -1, q)
    return x % n
HV20 = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (4, 4, 4, 4, 2, 2), (4, 4, 4, 2, 2, 4),
        (4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2), (14, 1, 1, 1, 1, 1, 1), (12, 3, 1, 1, 1, 1, 1), (9, 6, 1, 1, 1, 1, 1), (11, 1, 1, 1, 1, 5), (9, 3, 1, 1, 1, 5), (7, 5, 1, 1, 1, 5), (14, 2, 2, 2), (10, 10)]
def rand_sizes(m):
    if m == 20 and rng.random() < 0.6: return list(rng.choice(HV20))
    k = rng.choice([1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 9, 11, 13]); k = min(k, m)
    parts = [1] * k
    for _ in range(m - k): parts[rng.randrange(k)] += 1
    if rng.random() < 0.5: parts = [2 * (x // 2) for x in parts]; parts = [x for x in parts if x]; parts[0] += m - sum(parts)
    return parts
def build(n):
    pq = lib18.ppfac(n); res = []; blocks0 = None; base = list(range(M))
    for p, q in pq:
        if blocks0 is None or rng.random() < 0.5:
            sz = rand_sizes(M); perm = base[:]; rng.shuffle(perm); blocks = []; k = 0
            for s in sz: blocks.append(perm[k:k + s]); k += s
            blocks0 = blocks
        else: blocks = blocks0
        r = [0] * M; free = list(range(p)); rng.shuffle(free)
        for bi, bl in enumerate(blocks):
            how = rng.random()
            if how < 0.45 or len(bl) == 1:
                d1 = free[bi % p]
                for b in bl: r[b] = d1
            elif how < 0.8:
                st = rng.randrange(p)
                for t, b in enumerate(bl): r[b] = (st + t) % p
            else:
                st = rng.randrange(p)
                for t, b in enumerate(bl): r[b] = (st + t // 2) % p
            if q > p:
                how2 = rng.random()
                for t, b in enumerate(bl):
                    d2 = 0 if how2 < 0.4 else (t % p if how2 < 0.8 else (t // 2) % p)
                    r[b] = (r[b] + p * d2) % q
        if rng.random() < 0.3:
            for _ in range(rng.randrange(1, 3)): r[rng.randrange(M)] = rng.randrange(q)
        res.append(r)
    qs = [q for p, q in pq]
    return [crt([res[i][b] for i in range(len(qs))], qs) for b in range(M)]
def odd_parts(m, p):
    parts = [1] * p; left = (m - p) // 2
    for _ in range(left): parts[rng.randrange(p)] += 2
    return parts
def res_for(T, p):
    """residues modulo p for the elements of T such that T + {b0} (b0 has residue 0) has bad signings at p outside the plain ones:
    odd number m >= p: one full group of p odd sizes; otherwise classes of even size; now and then anything"""
    m = len(T) + 1; r = {}; T = T[:]; rng.shuffle(T); u = rng.random()
    if m % 2 == 1 and m >= p and u < 0.85:
        parts = odd_parts(m, p); k = 0
        for c, s in enumerate(parts):
            take = s - 1 if c == 0 else s
            for b in T[k:k + take]: r[b] = c
            k += take
    elif m % 2 == 0 and m >= 2 * p and u < 0.4:
        parts = [2] * p
        for _ in range((m - 2 * p) // 2): parts[rng.randrange(p)] += 2
        k = 0
        for c, s in enumerate(parts):
            take = s - 1 if c == 0 else s
            for b in T[k:k + take]: r[b] = c
            k += take
    elif u < 0.9:
        r[T[0]] = 0; k = 1
        while k < len(T):
            c = rng.randrange(p)
            for b in T[k:k + 2]: r[b] = c
            k += 2
    else:
        for b in T: r[b] = rng.randrange(p)
    return r
def tmpl():
    q = rng.choice([7, 7, 7, 11, 11, 11, 13, 13, 17, 5, 5])
    others = [p for p in (5, 7, 11, 13) if p != q]
    ps = rng.sample(others, rng.choice([1, 1, 2, 2, 3]))
    idx = list(range(M)); rng.shuffle(idx)
    two = q in (5, 7, 11) and rng.random() < 0.25          # the group at level 2, some elements outside it
    R = rng.choice([2, 4, 5, 6, 7]) if two else 0
    if M - R < q: R = 0; two = False
    inside = idx[:M - R]; outside = idx[M - R:]
    nsing = rng.randrange(1, q) if M - R > q else q
    nsing = max(nsing, 2 * q - (M - R)) if True else nsing   # the other subclasses have at least two elements
    nsing = min(nsing, q)
    big = q - nsing; sizes = [1] * nsing
    if big > 0:
        left = M - R - nsing; bs = [2] * big; left -= 2 * big
        if left < 0: return None
        for _ in range(left): bs[rng.randrange(big)] += 1
        sizes = bs + sizes
    elif M - R != q: return None
    rq = [0] * M; k = 0; Ts = []
    for c, s in enumerate(sizes):
        for b in inside[k:k + s]: rq[b] = c if not two else q * c
        if s > 1: Ts.append(inside[k:k + s])
        k += s
    b0 = inside[k - 1]
    if two:
        how = rng.random()
        for t, b in enumerate(outside): rq[b] = (1 if how < 0.6 else 1 + t // 3) + q * rng.randrange(q) * (rng.random() < 0.3)
    if outside: Ts.append(outside + [])       # the outside elements: a multiset of their own at the other primes
    res = {(q * q if two else q): rq}
    for p in ps:
        rp = [0] * M
        for T in Ts:
            if T is Ts[-1] and outside:
                rr = res_for(T[1:], p) if len(T) > 1 else {}; rp[T[0]] = 0
                sh = rng.randrange(p)
                for b, c in rr.items(): rp[b] = c
                for b in T: rp[b] = (rp[b] + sh) % p
            else:
                for b, c in res_for(T, p).items(): rp[b] = c
        if p == 5 and rng.random() < 0.15:      # a second level of 5
            res[25] = [rp[b] + 5 * rng.randrange(5) for b in range(M)]
        else: res[p] = rp
    qs = sorted(res)
    for q_ in qs:
        if rng.random() < 0.3:
            for _ in range(rng.randrange(1, 3)): res[q_][rng.randrange(M)] = rng.randrange(q_)
    n = 1
    for q_ in qs: n *= q_
    return n, [crt([res[q_][b] for q_ in qs], qs) for b in range(M)]
def plan_pure(idx, sg, p, zero=None):
    """residues modulo p for the elements idx with signs sg (dict) such that the signing is bad at p: p classes with equal
    sums (or, for sum 0, classes of sum 0); zero: an element that must get the residue 0.  None if impossible."""
    t = sum(sg[b] for b in idx)
    if t % p: return None
    c = t // p; pos = [b for b in idx if sg[b] > 0]; neg = [b for b in idx if sg[b] < 0]; rng.shuffle(pos); rng.shuffle(neg)
    r = {}
    if c < 0: pos, neg = neg, pos
    k = 0
    for cl in range(p):
        for b in pos[k:k + abs(c)]: r[b] = cl
        k += abs(c)
    rest = pos[k:]
    if len(rest) != len(neg): return None
    how = rng.random(); cls = list(range(p)) if c != 0 or how < 0.5 else list(range(rng.randrange(1, p)))
    for a, b in zip(rest, neg):
        cl = rng.choice(cls) if how < 0.8 else cls[0]; r[a] = cl; r[b] = cl
    if zero is not None:
        sh = r[zero]
        for b in r: r[b] = (r[b] - sh) % p
    else:
        sh = rng.randrange(p)
        for b in r: r[b] = (r[b] + sh) % p
    return r
def plan_two(idx, sg, q, p):
    """one full group at q with single elements of one sign v; every other subclass T has (sg|T, -v) bad at p on T + b0.
    returns (residues modulo q, residues modulo p) or None"""
    for _ in range(30):
        v = rng.choice([1, -1]); same = [b for b in idx if sg[b] == v]; opp = [b for b in idx if sg[b] != v]
        rng.shuffle(same); rng.shuffle(opp)
        nsing = rng.randrange(max(1, 2 * q - len(idx)), q + 1) if 2 * q - len(idx) <= q else None
        if nsing is None or nsing > len(same): continue
        sing = same[:nsing]; same = same[nsing:]; Ts = []; ok = True
        for _t in range(q - nsing):
            kind = rng.choice(['v', 'v', 'v-p', 'v+p'])
            k = rng.choice([0, 0, 1, 1, 2])
            if kind == 'v': a, b = k + 2, k + 1
            elif kind == 'v-p': a, b = k, p - 1 + k
            else: a, b = p + 1 + k, k
            if a > len(same) or b > len(opp): ok = False; break
            Ts.append(same[:a] + opp[:b]); same = same[a:]; opp = opp[b:]
        if not ok: continue
        if same or opp:
            if not Ts: continue
            # the rest in pairs of opposite signs into the last subclass
            if len(same) != len(opp): continue
            Ts[-1] += same + opp
        rq = {}; rp = {}
        for t, b in enumerate(sing): rq[b] = t; rp[b] = 0
        b0 = sing[0]; good = True
        for t, T in enumerate(Ts):
            for b in T: rq[b] = nsing + t
            sg2 = dict(sg); sg2[b0] = -v
            r = plan_pure(T + [b0], sg2, p, zero=b0)
            if r is None: good = False; break
            for b in T: rp[b] = r[b]
        if good: return rq, rp
    return None
def planned(force=None):
    """a signing first (its sum not 0), then two or three plans on different primes that make it bad there"""
    idx = list(range(M)); t = rng.choice([2, 4, 6, 6, 8, 10, 12, 14, 16, 18, 6, 18, 4, 8] + ([20, 20, 14, 4, 18, 6] if M == 20 else []))
    if t > M: return None
    npos = (M + t) // 2; sgl = [1] * npos + [-1] * (M - npos); rng.shuffle(sgl); sg = dict(zip(idx, sgl))
    plans = rng.choice([[(11, 5), (13, 7)], [(11, 7), (13, 5)], [(5,), (11, 7)], [(5,), (13, 7)], [(7,), (11, 5)], [(7,), (13, 5)], [(7, 5), (11, 13)], [(7, 5), (13, 11)],
                        [(11, 5), (7,)], [(13, 5), (11, 7)], [(7, 5), (11, 5)], [(7, 5), (13, 5)], [(11, 5), (13, 5)], [(11, 7), (13, 7)], [(5,), (7,)], [(7, 5), (11, 7)],
                        [(11, 5), (13, 7), (5,)], [(11, 13), (7, 5)], [(13, 11), (5,)], [(5, 7), (11, 13)], [(5, 7), (13,)], [(5, 11), (7, 13)], [(5, 13), (7, 11)]])
    if force is not None: plans = force
    res = {}
    for pl in plans:
        if len(pl) == 1:
            if pl[0] in res: return None
            r = plan_pure(idx, sg, pl[0])
            if r is None: return None
            res[pl[0]] = [r[b] for b in idx]
        else:
            q, p = pl
            if q in res: return None
            r = plan_two(idx, sg, q, p)
            if r is None: return None
            res[q] = [r[0][b] for b in idx]
            if p in res:
                # a prime used twice: keep the first residues where the second plan agrees up to a shift; otherwise give up
                return None
            res[p] = [r[1][b] for b in idx]
    qs = sorted(res)
    if rng.random() < 0.15:
        q_ = rng.choice(qs); res[q_][rng.randrange(M)] = rng.randrange(q_)
    n = 1
    for q_ in qs: n *= q_
    return n, [crt([res[q_][b] for q_ in qs], qs) for b in range(M)]
def describe(A, n): return {q: tuple(sorted(Counter(b % q for b in A).values(), reverse=True)) for p, q in lib18.ppfac(n)}
MODS15 = [7, 49, 77, 91, 143, 1001, 119, 133, 539, 637, 847, 1183, 187, 209, 221, 247, 343, 7 * 17, 7 * 19, 11 * 17, 7 * 11 * 17]
def build15(n):
    """M elements on a modulus prime to 15: at 7 one of the structures with many signings (even sizes, or two odd groups), at the
    other primes one full group with single elements whose other subclasses are bad at 7 with a single element, or blocks"""
    pq = lib18.ppfac(n); res = []; idx = list(range(M)); rng.shuffle(idx)
    for p, q in pq:
        r = [0] * M
        if p == 7:
            u = rng.random()
            if u < 0.5:
                parts = [2] * 7
                for _ in range((M - 14) // 2): parts[rng.randrange(7)] += 2
                if rng.random() < 0.3 and parts[0] > 2: parts[0] -= 2; parts.append(2)
            elif u < 0.8:
                a = rng.choice([7, 9, 11, 13]); pa = odd_parts(a, 7); pb = odd_parts(M - a, 7) if M - a >= 7 else [M - a]; parts = pa + pb
            else: parts = rand_sizes(M)
            k = 0; perm = idx[:] if rng.random() < 0.6 else rng.sample(idx, M)
            for c, sz in enumerate(parts):
                for b in perm[k:k + sz]: r[b] = (c % 7) + (7 * (c // 7) if q > 7 else 0) if c < 7 or q > 7 else rng.randrange(7)
                k += sz
            if q > 7 and rng.random() < 0.5:
                for b in range(M): r[b] = (r[b] + 7 * rng.randrange(7)) % q if rng.random() < 0.3 else r[b]
        else:
            nsing = rng.randrange(max(1, 2 * p - M), p + 1) if 2 * p - M <= p else p
            big = p - nsing; left = M - nsing; sizes = []
            if big:
                sizes = [2] * big; left -= 2 * big
                if left < 0: sizes = []; nsing = min(p, M)
                else:
                    for _ in range(left): sizes[rng.randrange(big)] += 1
            k = 0
            for c, sz in enumerate(sizes):
                for b in idx[k:k + sz]: r[b] = c
                k += sz
            for t, b in enumerate(idx[k:k + nsing]): r[b] = len(sizes) + t
            for b in idx[k + nsing:]: r[b] = rng.randrange(p)
        if rng.random() < 0.25: r[rng.randrange(M)] = rng.randrange(q)
        res.append(r)
    qs = [q for p, q in pq]
    return [crt([res[i][b] for i in range(len(qs))], qs) for b in range(M)]
H20B = {(4, 4, 4, 4, 4): 2178, (6, 4, 4, 4, 2): 2048, (6, 6, 4, 2, 2): 1928, (8, 4, 4, 2, 2): 1920, (8, 6, 2, 2, 2): 1808}; n20 = Counter(); n20c = Counter(); n20best = [None]
e15kinds = Counter(); exk = Counter()
nE = 0; nI = 0; nheavy = 0; maxExc = 0; maxNwithExc = 0; e15vals = Counter(); bigs = Counter(); sums20 = Counter()
t0 = time.time(); cnt = 0; maxN = 0; multi = 0; kinds = Counter(); fails = 0; failkinds = Counter(); shown = 0; nsign = 0; sums = Counter()
while time.time() - t0 < secs:
    if MODE == 'tmpl':
        t = tmpl()
        if t is None: continue
        n, A = t
        if n > 100000: continue
    elif MODE == 'plan':
        t = planned()
        if t is None: continue
        n, A = t
    elif MODE == 'e15': n = rng.choice(MODS15); A = build(n) if rng.random() < 0.5 else build15(n)
    elif MODE == 'e15plan':
        t = planned(rng.choice([[(11, 7)], [(11, 7)], [(13, 7)], [(13, 7)], [(17, 7)], [(19, 7)], [(7,)], [(13, 11)], [(11, 7), (13,)], [(13, 7), (11,)], [(7,), (11, 13)], [(11, 13), (7,)]]))
        if t is None: continue
        n, A = t
    else: n = rng.choice(MODS); A = build(n)
    divs = [d for d in lib18.divisors(n) if d > 1]
    bad = {d: lib18.bad_at(A, d, AM) for d in divs}
    F0 = SUM == 0
    anyb = np.zeros(len(AM), dtype=bool)
    for d in divs: anyb |= bad[d]
    idx = np.nonzero(anyb & ~F0)[0]; cnt += 1
    npr = 2 * len(idx); maxN = max(maxN, npr)
    if M == 18: assert npr <= 544, (A, n, npr)
    if MODE in ('e15', 'e15plan'):
        assert all(d % 5 for d in divs)
        assert npr <= (128 if M == 20 else 32 if M == 18 else 8), ('Fact E', M, A, n, npr); e15vals[npr] += 1
        if M == 20:
            # the kinds: a signing bad at a pure power of 7 (kind 7), or at none (then of kind 11 or 13): the two do not occur together, and the second has at most 28
            p7 = [d for d in divs if set(p for p, q in lib18.ppfac(d)) == {7}]
            k7 = sum(1 for s in idx if any(bad[d][s] for d in p7)); ko = len(idx) - k7
            assert not (k7 and ko), ('Fact E20: the kinds exclude', A, n, 2 * k7, 2 * ko); assert 2 * ko <= 26, ('Fact E20: kinds 11, 13', A, n, 2 * ko)
            # after the first referee's report: the kinds one by one (at most 20 of kind 11, at most 6 of kind 13) and the sums by kind
            k11 = k13 = 0
            for s in idx:
                D_ = [d for d in divs if bad[d][s]]; mn = [d for d in D_ if not any(d % x == 0 for x in D_ if x != d)]
                big = set(max(p for p, q in lib18.ppfac(d)) for d in mn); sm_ = abs(int(SUM[s]))
                assert len(big) == 1 and big <= {7, 11, 13}, ('Fact E20: one kind', A, n, int(s), D_)
                kd = big.pop(); assert sm_ in {7: (14,), 11: (4, 18), 13: (6, 20)}[kd], ('Fact E20 (iii): the sums', A, n, int(s), D_, sm_)
                k11 += (kd == 11); k13 += (kd == 13)
            assert 2 * k11 <= 20 and 2 * k13 <= 6, ('Fact E20: kinds 11 and 13 one by one', A, n, 2 * k11, 2 * k13)
            exk['largest number of kind 11 (at most 20)'] = max(exk['largest number of kind 11 (at most 20)'], 2 * k11); exk['largest number of kind 13 (at most 6)'] = max(exk['largest number of kind 13 (at most 6)'], 2 * k13)
            if k11 and k13: exk['multisets with both kinds 11 and 13'] += 1
            exk['multisets with signings of kind 7'] += (k7 > 0); exk['multisets with signings of kind 11 or 13'] += (ko > 0); exk['largest number of kind 11 or 13'] = max(exk['largest number of kind 11 or 13'], 2 * ko)
        if MODE == 'e15plan' and npr: e15kinds[(tuple(sorted(describe(A, n).items())), npr)] += 1
        if npr >= (112 if M == 20 else 30): bigs[(npr, tuple(sorted(describe(A, n).items())))] += 1
        if M == 20:
            for s in idx: sums20[(tuple(sorted(set(p for d in divs if bad[d][s] for p, q in lib18.ppfac(d)))), abs(int(SUM[s])))] += 1
            continue
    heavy4 = None; excA = 0
    if M == 20:
        h20 = None
        for i5 in (1, 2):
            if n % 5 ** i5 == 0 and len(set(b % 5 ** (i5 - 1) for b in A)) == 1:
                c5 = tuple(sorted(Counter(b % 5 ** i5 for b in A).values(), reverse=True))
                if c5 in H20B: h20 = c5
        if h20: assert npr <= H20B[h20], ('Lemma N20h', A, n, npr); n20[h20] = max(n20[h20], npr); n20c[h20] += 1
        else:
            assert npr <= 2106, ('Hypothesis H', A, n, npr, describe(A, n)); n20c['other'] += 1
            if npr > n20['other']: n20['other'] = npr; n20best[0] = (n, A, describe(A, n))
        continue
    for i5 in (1, 2):
        if n % 5 ** i5 == 0 and len(set(b % 5 ** (i5 - 1) for b in A)) == 1:
            c5 = tuple(sorted(Counter(b % 5 ** i5 for b in A).values(), reverse=True))
            if len(c5) == 5 and all(x % 2 == 0 and x <= 8 for x in c5): heavy4 = c5; nheavy += 1
    for s in idx:
        D = [d for d in divs if bad[d][s]]; nsign += 1
        least = [d for d in D if all(x % d == 0 for x in D)]
        mins = tuple(d for d in D if not any(d % x == 0 for x in D if x != d))
        if len(D) > 1: multi += 1
        sm = abs(int(SUM[s]))
        if M == 18:
            # Fact E18+: the divisors prime to 5 at which eta is bad: one divides all the others; the sum is 14, 4, 18 or 6
            D15 = [d for d in D if d % 5]
            if D15:
                assert sum(1 for d in D15 if all(x % d == 0 for x in D15)) == 1, ('Fact E18+ least', A, n, int(s), D)
                assert sm in (14, 4, 18, 6), ('Fact E18+ sum', A, n, int(s), D, sm); nE += 1
            # Lemma U18 (I): a pure power of 5 in D: it divides every member
            pw5 = [d for d in D if set(p for p, q in lib18.ppfac(d)) == {5}]
            if pw5: assert len(least) == 1 and least[0] == min(pw5) and sm == 10, ('U18 (I)', A, n, int(s), D); nI += 1
            # Lemma U18: no least divisor only if some minimal divisor has the prime 11 or 13
            if len(least) != 1:
                assert any(d % 11 == 0 or d % 13 == 0 for d in mins), ('U18', A, n, int(s), D); excA += 1
                assert heavy4 is None, ('U18h', A, n, int(s), D)
        if len(least) == 1:
            kinds[tuple(p for p, q in lib18.ppfac(least[0]))] += 1; sums[(tuple(p for p, q in lib18.ppfac(least[0])), sm)] += 1
        else:
            fails += 1; failkinds[(mins, sm)] += 1
            if shown < 6:
                shown += 1; print('NO LEAST DIVISOR:', n, A, describe(A, n), 'sum', int(SUM[s]), 'signs', AM[s].tolist(), 'D', D, 'minimal', mins, flush=True)
    if M == 18 and MODE not in ('e15', 'e15plan'):
        assert 2 * excA <= 34, ('Exc <= 34', A, n, 2 * excA); maxExc = max(maxExc, 2 * excA)
        if excA: maxNwithExc = max(maxNwithExc, npr)
if MODE in ('e15', 'e15plan'):
    print('seed %d mode e15 (builder %s): %d multisets of %d elements on moduli prime to 15, %.0f seconds; all assertions passed (Fact E: at most %d)' % (seed, MODE, cnt, M, time.time() - t0, 128 if M == 20 else 32))
    print('numbers of signings outside F0 bad at some d > 1 (value: multisets): %s' % sorted(e15vals.items()))
    print('the largest, with the classes: %s' % sorted(bigs.items(), reverse=True)[:8])
    print('primes of the bad divisors with the absolute sum (half counts): %s' % sorted(sums20.items()))
    print('the kinds (asserted: the kind 7 never with the kinds 11, 13 in one multiset; at most 20 of kind 11, 6 of kind 13; the sums 14 / 4, 18 / 6, 20 by kind): %s' % dict(exk))
    if MODE == 'e15plan': print('structures met with their numbers (classes at each prime; number; multisets): %s' % sorted(e15kinds.items(), key=lambda kv: -kv[1])[:40])
    sys.exit(0)
if M == 20:
    print('seed %d mode %s: %d multisets of twenty elements on moduli prime to 3, %.0f seconds; all assertions passed (Lemma N20h for the five lists; |N\'| <= 2106 for every other multiset: Hypothesis H)' % (seed, MODE, cnt, time.time() - t0))
    print('multisets by kind: %s' % sorted(n20c.items(), key=str)); print('largest |N\'| met by kind: %s' % sorted(n20.items(), key=str)); print('the multiset with the largest |N\'| outside the five lists: %s' % (n20best[0],))
    sys.exit(0)
print('assertions: Fact E18+ on %d signings (half count); U18 (I) on %d; multisets that are one full group of even sizes at most 8 at a level of 5: %d; largest |Exc| met: %d; largest |N\'| met with Exc not empty: %d' % (nE, nI, nheavy, maxExc, maxNwithExc))
print('seed %d mode %s: %d multisets of %d elements on moduli prime to 3, %.0f seconds' % (seed, MODE, cnt, M, time.time() - t0))
print('signings of N\' (half count): %d; with more than one bad divisor: %d; WITHOUT a least divisor: %d' % (nsign, multi, fails))
print('largest |N\'| met: %d' % maxN)
print('failures by their minimal divisors (half counts): %s' % sorted(failkinds.items()))
print('primes of the least divisor (half counts): %s' % sorted(kinds.items()))
print('primes of the least divisor with the absolute sum (half counts): %s' % sorted(sums.items()))
