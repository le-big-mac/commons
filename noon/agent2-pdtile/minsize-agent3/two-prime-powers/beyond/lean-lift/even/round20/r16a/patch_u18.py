import re
s = open('u18.py').read()
# 1. the plan builder (signing first)
plan = r'''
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
def planned():
    """a signing first (its sum not 0), then two or three plans on different primes that make it bad there"""
    idx = list(range(M)); t = rng.choice([2, 4, 6, 6, 8, 10, 12, 14, 16, 18, 6, 18, 4, 8]) 
    if t > M: return None
    npos = (M + t) // 2; sgl = [1] * npos + [-1] * (M - npos); rng.shuffle(sgl); sg = dict(zip(idx, sgl))
    plans = rng.choice([[(11, 5), (13, 7)], [(11, 7), (13, 5)], [(5,), (11, 7)], [(5,), (13, 7)], [(7,), (11, 5)], [(7,), (13, 5)], [(7, 5), (11, 13)], [(7, 5), (13, 11)],
                        [(11, 5), (7,)], [(13, 5), (11, 7)], [(7, 5), (11, 5)], [(7, 5), (13, 5)], [(11, 5), (13, 5)], [(11, 7), (13, 7)], [(5,), (7,)], [(7, 5), (11, 7)],
                        [(11, 5), (13, 7), (5,)], [(11, 13), (7, 5)], [(13, 11), (5,)], [(5, 7), (11, 13)], [(5, 7), (13,)], [(5, 11), (7, 13)], [(5, 13), (7, 11)]])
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
def describe('''
s = s.replace("def describe(", plan[1:], 1)
# 2. the main loop: modes and assertions
old_loop_head = """    if MODE == 'tmpl':
        t = tmpl()
        if t is None: continue
        n, A = t
        if n > 100000: continue
    else: n = rng.choice(MODS); A = build(n)"""
new_loop_head = """    if MODE == 'tmpl':
        t = tmpl()
        if t is None: continue
        n, A = t
        if n > 100000: continue
    elif MODE == 'plan':
        t = planned()
        if t is None: continue
        n, A = t
    elif MODE == 'e15': n = rng.choice(MODS15); A = build(n) if rng.random() < 0.5 else build15(n)
    else: n = rng.choice(MODS); A = build(n)"""
assert s.count(old_loop_head) == 1; s = s.replace(old_loop_head, new_loop_head)
old_chk = """        if len(least) == 1:
            kinds[tuple(p for p, q in lib18.ppfac(least[0]))] += 1; sums[(tuple(p for p, q in lib18.ppfac(least[0])), abs(int(SUM[s])))] += 1
        else:
            fails += 1; failkinds[mins] += 1
            if shown < 12:
                shown += 1; print('NO LEAST DIVISOR:', n, A, describe(A, n), 'sum', int(SUM[s]), 'signs', AM[s].tolist(), 'D', D, 'minimal', mins, flush=True)"""
new_chk = """        sm = abs(int(SUM[s]))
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
                shown += 1; print('NO LEAST DIVISOR:', n, A, describe(A, n), 'sum', int(SUM[s]), 'signs', AM[s].tolist(), 'D', D, 'minimal', mins, flush=True)"""
assert s.count(old_chk) == 1; s = s.replace(old_chk, new_chk)
old_pre = """    if M == 18: assert npr <= 544, (A, n, npr)
    for s in idx:"""
new_pre = """    if M == 18: assert npr <= 544, (A, n, npr)
    if MODE == 'e15':
        assert all(d % 5 for d in divs)
        assert npr <= (128 if M == 20 else 32 if M == 18 else 8), ('Fact E', M, A, n, npr); e15vals[npr] += 1
        if npr >= (112 if M == 20 else 30): bigs[(npr, tuple(sorted(describe(A, n).items())))] += 1
        if M == 20:
            for s in idx: sums20[(tuple(sorted(set(p for d in divs if bad[d][s] for p, q in lib18.ppfac(d)))), abs(int(SUM[s])))] += 1
            continue
    heavy4 = None; excA = 0
    for i5 in (1, 2):
        if n % 5 ** i5 == 0 and len(set(b % 5 ** (i5 - 1) for b in A)) == 1:
            c5 = tuple(sorted(Counter(b % 5 ** i5 for b in A).values(), reverse=True))
            if len(c5) == 5 and all(x % 2 == 0 and x <= 8 for x in c5): heavy4 = c5; nheavy += 1
    for s in idx:"""
assert s.count(old_pre) == 1; s = s.replace(old_pre, new_pre)
old_end = """print('seed %d mode %s: %d multisets"""
new_end = """    if M == 18 and MODE != 'e15':
        assert 2 * excA <= 34, ('Exc <= 34', A, n, 2 * excA); maxExc = max(maxExc, 2 * excA)
        if excA: maxNwithExc = max(maxNwithExc, npr)
if MODE == 'e15':
    print('seed %d mode e15: %d multisets of %d elements on moduli prime to 15, %.0f seconds; all assertions passed (Fact E: at most %d)' % (seed, cnt, M, time.time() - t0, 128 if M == 20 else 32))
    print('numbers of signings outside F0 bad at some d > 1 (value: multisets): %s' % sorted(e15vals.items()))
    print('the largest, with the classes: %s' % sorted(bigs.items(), reverse=True)[:8])
    print('primes of the bad divisors with the absolute sum (half counts): %s' % sorted(sums20.items()))
    sys.exit(0)
print('assertions: Fact E18+ on %d signings (half count); U18 (I) on %d; multisets that are one full group of even sizes at most 8 at a level of 5: %d; largest |Exc| met: %d; largest |N\\'| met with Exc not empty: %d' % (nE, nI, nheavy, maxExc, maxNwithExc))
print('seed %d mode %s: %d multisets"""
assert s.count(old_end) == 1; s = s.replace(old_end, new_end)
old_init = "t0 = time.time(); cnt = 0; maxN = 0;"
new_init = """MODS15 = [7, 49, 77, 91, 143, 1001, 119, 133, 539, 637, 847, 1183, 187, 209, 221, 247, 343, 7 * 17, 7 * 19, 11 * 17, 7 * 11 * 17]
def build15(n):
    \"\"\"M elements on a modulus prime to 15: at 7 one of the structures with many signings (even sizes, or two odd groups), at the
    other primes one full group with single elements whose other subclasses are bad at 7 with a single element, or blocks\"\"\"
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
nE = 0; nI = 0; nheavy = 0; maxExc = 0; maxNwithExc = 0; e15vals = Counter(); bigs = Counter(); sums20 = Counter()
t0 = time.time(); cnt = 0; maxN = 0;"""
assert s.count(old_init) == 1; s = s.replace(old_init, new_init)
open('u18.py', 'w').write(s)
