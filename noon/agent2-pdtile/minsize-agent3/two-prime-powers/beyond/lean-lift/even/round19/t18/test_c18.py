"""T18: test of Lemma C18 (eighteen elements at divisors prime to 3) on built and random multisets on moduli prime to 3.
Exact (lib18.bad_at, all signings: the half with first sign +, doubled).  For each multiset B on Z_n, 3 not dividing n:
  NP   = signings outside "sum 0" bad at some divisor of n               (this is N'(B) for the modulus n)
  P5   = signings outside "sum 0" bad at some power of 5 (by level)
  X7   = signings outside "sum 0" bad at some d with largest prime 7 and at no divisor that is a power of 5
  X11  = ... bad at some d with largest prime 11 and at no divisor with primes among 5, 7;   X13 likewise
By (F2) X7 lies in N_7 outside F_0, X11 in N_11, X13 in N_13.  ASSERTED: P5 <= 512 (and <= 452 when two levels of 5
have signings); X7 <= 254; X11 <= 26; X13 <= 8; NP <= 544 (Lemma N18); for the signings outside sum 0 bad at some
divisor prime to 5: at most 32 at powers of 7, 6 with largest prime 11, 2 with 13, 32 together; for the five structures
of Lemma N18: NP <= P5 + 32 (484 for (10,2,2,2,2)) and one counting level only (except (10,2,2,2,2)).  Also asserted: when exactly
one level i of 5 has signings and all its full groups have sizes of one parity, the number of signings of that level
is at most the first tool's number for the structure of that level.
usage: test_c18.py SEED SECONDS"""
import sys, time, random
import numpy as np
import lib18, tables18
from collections import Counter
seed, SECS = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
A = lib18.signs(18); SUM = A.sum(axis=1, dtype=np.int64)
def largest_prime(d):
    p = 1
    for q in (5, 7, 11, 13, 17):
        if d % q == 0: p = q
    return p
def structure5(B, i):
    """the full groups (sorted sizes) at level i of 5 and R"""
    groups = {}
    for b in B: groups.setdefault(b % 5 ** (i - 1), []).append(b % 5 ** i)
    full = []; R = 0
    for g in groups.values():
        c = Counter(g)
        if len(c) == 5: full.append(tuple(sorted(c.values(), reverse=True)))
        else: R += len(g)
    return tuple(sorted(full)), R
PAT5 = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2), (9, 1, 1, 1, 1, 5), (7, 3, 1, 1, 1, 5), (5, 5, 2, 2, 2, 2), (5, 5, 4, 2, 2), (13, 1, 1, 1, 1, 1)]
PAT7 = [(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (12, 1, 1, 1, 1, 1, 1), (9, 4, 1, 1, 1, 1, 1), (10, 3, 1, 1, 1, 1, 1), (7, 6, 1, 1, 1, 1, 1), (4, 2, 2, 2, 2, 2, 2, 2), (8, 5, 1, 1, 1, 1, 1), (7, 4, 3, 1, 1, 1, 1)]
PAT11 = [(8,) + (1,) * 10, (6, 3) + (1,) * 9, (5, 4) + (1,) * 9, (6, 2) + (1,) * 10, (7,) + (1,) * 11]
PAT13 = [(6,) + (1,) * 12, (4, 3) + (1,) * 11, (5,) + (1,) * 13, (4, 2) + (1,) * 12]
def residues(pat, p, pp):
    """18 residues modulo pp (a power of p): the first p parts in different classes modulo p (deeper digits random or
    equal), the later parts put into classes already used"""
    out = []; pat = list(pat); assert sum(pat) == 18
    deep = rng.random() < 0.5
    for k, size in enumerate(pat):
        c = k % p if k < p else rng.randrange(p)
        base = c + p * rng.randrange(pp // p)
        for _ in range(size):
            out.append((c + p * rng.randrange(pp // p)) % pp if (deep and pp > p and rng.random() < 0.6) else base)
    return out
def two_level5():
    """(10,2,2,2,2) modulo 5 with the class of ten being two groups (1^5) or one group (2^5) modulo 25"""
    out = []
    if rng.random() < 0.5: out += [0 + 5 * t for t in range(5)] * 2
    else: out += [0 + 5 * t for t in range(5)] + [0 + 5 * t for t in range(5)]
    for c in range(1, 5):
        x = c + 5 * rng.randrange(5); out += [x, x]
    return out
MIDLIST = [((4, 4, 4, 2, 2), (2,)), ((9, 1, 1, 1, 1), (1, 1, 1, 1, 1)), ((6, 4, 2, 2, 2), (2,)), ((8, 2, 2, 2, 2), (2,)), ((7, 3, 1, 1, 1), (1, 1, 1, 1, 1)),
           ((7, 1, 1, 1, 1), (3, 1, 1, 1, 1)), ((5, 5, 1, 1, 1), (1, 1, 1, 1, 1)), ((5, 1, 1, 1, 1), (5, 1, 1, 1, 1)), ((4, 4, 2, 2, 2), (4,)), ((4, 4, 2, 2, 2), (2, 2)),
           ((6, 2, 2, 2, 2), (4,)), ((5, 3, 3, 1, 1), (1, 1, 1, 1, 1)), ((5, 3, 1, 1, 1), (3, 1, 1, 1, 1)), ((5, 1, 1, 1, 1), (3, 3, 1, 1, 1)),
           ((3, 3, 3, 3, 1), (1, 1, 1, 1, 1)), ((3, 3, 3, 1, 1), (3, 1, 1, 1, 1)), ((3, 3, 1, 1, 1), (3, 3, 1, 1, 1)), ((4, 2, 2, 2, 2), (6,)), ((4, 2, 2, 2, 2), (4, 2)), ((4, 2, 2, 2, 2), (2, 2, 2))]
def two_group25():
    """18 residues modulo 25: two classes modulo 5 (two groups at level 2), each with the given subclass sizes"""
    ga, gb = rng.choice(MIDLIST); d0, d1 = rng.sample(range(5), 2); out = []
    for d, sizes in ((d0, ga), (d1, gb)):
        subs = rng.sample(range(5), len(sizes))
        for sub, sz in zip(subs, sizes): out += [d + 5 * sub] * sz
    assert len(out) == 18
    return out
def build():
    kind = rng.random()
    primes = [5] + [q for q in (7, 11, 13) if rng.random() < (0.7 if q == 7 else 0.3)]
    if kind < 0.1: primes = rng.choice([[5], [5, 7], [7], [7, 11], [5, 7, 11, 13], [5, 13]])
    pps = {p: (p * p if (p == 5 and rng.random() < 0.4) or (p == 7 and rng.random() < 0.15) else p) for p in primes}
    n = 1
    for p in primes: n *= pps[p]
    comps = []
    for p in primes:
        if rng.random() < 0.15: r = [rng.randrange(pps[p]) for _ in range(18)]
        elif p == 5 and pps[p] == 25 and rng.random() < 0.3: r = two_level5()
        elif p == 5 and pps[p] == 25 and rng.random() < 0.6: r = two_group25()
        else: r = residues(rng.choice({5: PAT5, 7: PAT7, 11: PAT11, 13: PAT13}[p]), p, pps[p])
        if rng.random() < 0.8: rng.shuffle(r)
        comps.append(r)
    B = []
    for k in range(18):
        x = 0
        for p, r in zip(primes, comps):
            q = pps[p]; u = (n // q) * pow(n // q, -1, q) % n; x = (x + u * r[k]) % n
        B.append(x)
    return B, n
midc = [0, 0]; low = [0]
TN = {(tuple(sorted(k[0])), k[1]): v for k, v in tables18.T5_18.items()}     # the first tool's numbers, the full groups in sorted order (as structure5 gives them)
t0 = time.time(); cnt = 0; mx = Counter(); two = 0; bykind = Counter(); attained = Counter(); big = Counter(); bigmax = Counter()
while time.time() - t0 < SECS:
    B, n = build(); cnt += 1
    bad = {d: lib18.bad_at(B, d, A) & (SUM != 0) for d in lib18.divisors(n) if d > 1}
    NPv = np.zeros(len(A), dtype=bool)
    for d in bad: NPv |= bad[d]
    lev = {}; P5 = np.zeros(len(A), dtype=bool)
    for d in bad:
        if largest_prime(d) == 5 and d % 7 and d % 11 and d % 13:
            i = len(str(d)) and round(np.log(d) / np.log(5)); assert 5 ** i == d
            lev[i] = 2 * int(bad[d].sum()); P5 |= bad[d]
    smooth7 = np.zeros(len(A), dtype=bool); smooth11 = np.zeros(len(A), dtype=bool); allb = np.zeros(len(A), dtype=bool)
    for d in bad:
        if largest_prime(d) <= 7: smooth7 |= bad[d]
        if largest_prime(d) <= 11: smooth11 |= bad[d]
        allb |= bad[d]
    X7 = smooth7 & ~P5; X11 = smooth11 & ~smooth7; X13 = allb & ~smooth11
    v = dict(NP=2 * int(NPv.sum()), P5=2 * int(P5.sum()), X7=2 * int(X7.sum()), X11=2 * int(X11.sum()), X13=2 * int(X13.sum()))
    assert v['P5'] <= 512 and v['X7'] <= 252 and v['X11'] <= 26 and v['X13'] <= 8 and v['NP'] <= 544, (B, n, v)     # 252: Remark C18' (254 as returned)
    assert not (163 <= v['P5'] <= 168) and not (141 <= v['P5'] <= 159), (B, n, v)                                          # Remark N18' (i)
    # Lemma N18 (a): signings outside sum 0 bad at some divisor prime to 5 (hence prime to 15)
    p7 = np.zeros(len(A), dtype=bool); a711 = p7.copy(); aall = p7.copy()
    for d in bad:
        if d % 5: 
            aall |= bad[d]
            if largest_prime(d) == 7: p7 |= bad[d]
            if largest_prime(d) <= 11: a711 |= bad[d]
    v['A7'] = 2 * int(p7.sum()); v['A11'] = 2 * int((a711 & ~p7).sum()); v['A13'] = 2 * int((aall & ~a711).sum()); v['A'] = 2 * int(aall.sum())
    assert v['A7'] <= 32 and v['A11'] <= 6 and v['A13'] <= 2 and v['A'] <= 32, (B, n, v)
    counting = [i for i, c in lev.items() if c > 0]
    if len(counting) >= 2:
        two += 1; assert v['P5'] <= 452, (B, n, v, lev)
        i = min(counting); assert structure5(B, i) == (((10, 2, 2, 2, 2),), 0), (B, n, lev)
    if counting:
        i = min(counting); st = structure5(B, i)
        if st in tables18.BIG:        # Lemma N18, the five structures
            g = st[0][0]; big[g] += 1
            if g == (10, 2, 2, 2, 2): assert v['NP'] <= 484, (B, n, v)
            else: assert v['NP'] <= v['P5'] + 32 and len(counting) == 1, (B, n, v)
            bigmax[g] = max(bigmax[g], v['NP'])
    if len(counting) == 1:
        i = counting[0]; st = structure5(B, i)
        if all(len({r % 2 for r in g}) == 1 for g in st[0]) and st[0]:
            tool = TN.get(st); assert tool is not None and lev[i] <= tool, (B, n, st, lev)
            if lev[i] == tool: attained[st] += 1
    assert v['NP'] <= v['P5'] + 288, (B, n, v)                         # Lemma N18 (c)
    if 140 < v['P5'] <= 256: assert v['NP'] <= v['P5'] + 32, (B, n, v); midc[0] += 1; midc[1] = max(midc[1], v['NP']); low[0] += v['P5'] <= 168   # Lemma N18 (d) and Remark N18' (ii)
    if v['P5'] <= 140: assert v['NP'] <= 428, (B, n, v)
    if v['NP'] > 512: assert structure5(B, min(counting)) == (((4, 4, 4, 4, 2),), 0), (B, n, v)                          # Remark N18' (iii)
    for k in v: mx[k] = max(mx[k], v[k])
    bykind[n] += 1
print('seed %d: %d multisets of eighteen elements on moduli prime to 3, %.0f seconds; all assertions passed' % (seed, cnt, time.time() - t0))
print('largest values met: ' + ', '.join('%s %d' % (k, mx[k]) for k in ('NP', 'P5', 'X7', 'X11', 'X13', 'A', 'A7', 'A11', 'A13')) + '  (asserted bounds: 544, 512, 252, 26, 8, 32, 32, 6, 2)')
print('multisets whose lowest counting level of 5 is one of the five structures, with the largest NP met: ' + '; '.join('%s: %d multisets, largest %d' % (g, big[g], bigmax[g]) for g in sorted(big, reverse=True)))
print('Lemma N18 (c), (d) and Remark N18\': asserted NP <= P5 + 288 for every multiset, P5 never in 141..159 or 163..168, and NP <= P5 + 32 for the %d multisets with 140 < P5 <= 256 (largest NP met among them: %d; %d of them with P5 <= 168)' % (midc[0], midc[1], low[0]))
print('multisets with two levels of 5 that have signings outside sum 0: %d' % two)
print('structures of one counting level of 5 whose tool number was met exactly: ' + '; '.join('%s: %d' % kv for kv in sorted(attained.items(), key=str)[:14]))
print('moduli: ' + ', '.join('%d: %d' % kv for kv in sorted(bykind.items())))
