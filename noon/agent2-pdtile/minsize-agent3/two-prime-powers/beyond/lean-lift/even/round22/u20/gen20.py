"""U20: the builders of R16a's u18.py (copied from round20/r16a/u18.py, its lines 17 to 275, up to the main loop; only the head is
changed: the seed and the number of elements are set by init(seed, m) instead of the command line).  Not my code."""
import random
import numpy as np
from collections import Counter
import lib18
rng = random.Random(0); M = 20
def init(seed, m):
    global rng, M
    rng = random.Random(seed); M = m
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
