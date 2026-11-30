# Referee's tests of Lemma S8, Lemma P86 and Lemma 13s against exact counts (rflib: every signing, every divisor, integers).
# usage: lemtest.py s8 SEED SECONDS | lemtest.py p86 SEED SECONDS | lemtest.py s13 SEED SECONDS
import sys, time, random, math, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16c')
import rflib as L
import numpy as np
from collections import Counter

def crt(res, mods):
    n = math.prod(mods); x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n

def ppowers(n):
    out = []; p = 3
    while n > 1:
        if n % p == 0:
            q = 1
            while n % p == 0:
                n //= p; q *= p
            out.append(q)
        p += 2
    return out

def rand_multiset(rng, n, m):
    kind = rng.random()
    if kind < 0.35:
        pool = [rng.randrange(n) for _ in range(rng.randint(2, 6))]
        B = [rng.choice(pool) for _ in range(m)]
    elif kind < 0.8:
        pp = ppowers(n)
        pools = [rng.sample(range(q), min(q, rng.randint(1, 5))) for q in pp]
        B = []
        while len(B) < m:
            x = crt([rng.choice(pl) for pl in pools], pp)
            B.append(x)
            if rng.random() < 0.4 and len(B) < m:
                B.append(x)
    else:
        B = [rng.randrange(n) for _ in range(m)]
    return B

def with_zero(n, m):
    # all multisets of m elements of Z_n that contain 0 (every multiset is a translate of one of them)
    for rest in itertools.combinations_with_replacement(range(n), m - 1):
        yield (0,) + rest

def info(B, n):
    # full signings; returns sizes, j, sum array, dict d -> mask
    A = L.analyse(list(B), n, half=False)
    return A

S8CLAIM = {  # split: (max |O|, max M, max |O|+M)
 (8,): (0, 0, 0), (7, 1): (0, 0, 0), (6, 2): (4, 40, 44), (5, 3): (8, 6, 14), (4, 4): (0, 10 ** 9, 10 ** 9), (6, 1, 1): (8, 8, 8),
 (5, 2, 1): (0, 0, 0), (4, 3, 1): (6, 0, 6), (4, 2, 2): (8, 24, 32), (3, 3, 2): (6, 4, 10)}

def s8_one(B, n, best, fails):
    A = info(B, n); S = A['S']; sums = S.sum(axis=1)
    out = sums != 0
    O = A['ANY'] & out
    j8 = A['j0']
    high = np.zeros(len(S), dtype=bool); lowmask = np.zeros(len(S), dtype=bool)
    for d, mk in A['bm'].items():
        if j8 is not None and L.v3(d) >= j8: high |= mk
        else: lowmask |= mk
    M = int((high & ~out).sum()); o = int(O.sum())
    sp = A['sizes']; c = S8CLAIM[sp]; bad = []
    if o > 8: bad.append('|O| = %d > 8' % o)
    if (O & lowmask).any(): bad.append('a signing of O bad at a d with v_3(d) < j_8')
    if o > c[0]: bad.append('|O| = %d > %d' % (o, c[0]))
    if M > c[1]: bad.append('M = %d > %d' % (M, c[1]))
    if o + M > c[2]: bad.append('|O| + M = %d > %d' % (o + M, c[2]))
    if o and 2 * M + 22 * o > 224: bad.append('2M + 22|O| = %d' % (2 * M + 22 * o))
    # (7,1) and (5,2,1), (8): the proof says nothing at all is bad at d with 3^(j_8) | d
    b = best.setdefault(sp, dict(n=0, O=0, M=0, OM=0, v=0, vB=None))
    b['n'] += 1; b['O'] = max(b['O'], o); b['M'] = max(b['M'], M); b['OM'] = max(b['OM'], o + M)
    if o and 2 * M + 22 * o > b['v']:
        b['v'] = 2 * M + 22 * o; b['vB'] = (n, sorted(B))
    if bad:
        fails.append((sp, n, sorted(B), bad)); print('FAILURE S8', sp, 'Z_%d' % n, sorted(B), bad, flush=True)

def mode_s8(seed, secs):
    rng = random.Random(seed); t0 = time.time(); best = {}; fails = []; kinds = Counter()
    for n in (9, 15):
        for B in with_zero(n, 8):
            s8_one(B, n, best, fails); kinds['all multisets of Z_%d that contain 0' % n] += 1
    print('exhaustive part done in %.0f s' % (time.time() - t0), flush=True)
    mods = [27, 27, 81, 45, 45, 135, 21, 63, 105, 315, 75, 225, 243, 189, 33, 99]
    while time.time() - t0 < secs:
        n = rng.choice(mods)
        B = rand_multiset(rng, n, 8)
        s8_one(B, n, best, fails); kinds['random or built, Z_%d' % n] += 1
    print('Lemma S8: %d multisets of eight elements in %.0f s; failures %d' % (sum(kinds.values()), time.time() - t0, len(fails)))
    for k in sorted(kinds): print('  ', k, kinds[k])
    for sp in sorted(best, reverse=True):
        b = best[sp]
        print('  split', sp, 'multisets', b['n'], '| largest |O|', b['O'], 'largest M', b['M'], 'largest |O|+M', b['OM'], 'largest 2M+22|O| with O not empty', b['v'], 'at', b['vB'], '| claimed (|O|, M, |O|+M) at most', S8CLAIM[sp])

def pattern(B, n):
    # Counter over (bitmask of divisors at which the signing is bad, sum is 0) ; all signings
    A = info(B, n); S = A['S']; sums = S.sum(axis=1)
    ds = sorted(A['bm'])
    code = np.zeros(len(S), dtype=np.int64)
    for i, d in enumerate(ds):
        code |= (A['bm'][d].astype(np.int64) << i)
    keep = code != 0
    c = Counter(zip(code[keep].tolist(), (sums[keep] == 0).tolist()))
    return tuple(sorted(c.items())), A['sizes'], A['j0']

def paircount(pc, pk):
    tot = 0
    for (m1, z1), c1 in pc:
        for (m2, z2), c2 in pk:
            if (m1 & m2) and not (z1 and z2):
                tot += c1 * c2
    return tot

def mode_p86(seed, secs):
    rng = random.Random(seed); t0 = time.time(); fails = []; overall = (0, None)
    plan = [(9, 'all'), (15, 'all'), (27, 'rand'), (45, 'rand'), (81, 'rand'), (135, 'rand'), (63, 'rand'), (105, 'rand'), (315, 'rand'), (243, 'rand'), (225, 'rand')]
    share = secs / len(plan)
    for n, how in plan:
        t1 = time.time(); PC = {}; PK = {}
        if how == 'all':
            for B in with_zero(n, 8):
                p, sp, j = pattern(B, n); PC.setdefault(p, (B, sp, j))
            for B in with_zero(n, 6):
                p, sp, j = pattern(B, n); PK.setdefault(p, (B, sp, j))
            nc = sum(1 for _ in with_zero(n, 8)); nk = sum(1 for _ in with_zero(n, 6))
        else:
            nc = nk = 0
            while time.time() - t1 < share * 0.6:
                B = rand_multiset(rng, n, 8); p, sp, j = pattern(B, n); PC.setdefault(p, (B, sp, j)); nc += 1
                B = rand_multiset(rng, n, 6); p, sp, j = pattern(B, n); PK.setdefault(p, (B, sp, j)); nk += 1
        # keep only patterns with a bad signing outside sum 0 on one side at least: pairs of two "sum 0 only" patterns count 0
        best = (0, None); npairs = 0; bysplit = {}
        PKl = list(PK.items()); PCl = list(PC.items())
        for pc, (BC, spc, jc) in PCl:
            for pk, (BK, spk, jk) in PKl:
                v = paircount(pc, pk); npairs += 1
                key = (spc, spk, 'j6<j8' if (jk or 99) < (jc or 99) else ('j6=j8' if (jk or 99) == (jc or 99) else 'j6>j8'))
                if v > bysplit.get(key, 0): bysplit[key] = v
                if v > best[0]: best = (v, (n, sorted(BC), sorted(BK)))
                if v > 224:
                    fails.append((n, sorted(BC), sorted(BK), v)); print('FAILURE P86', n, sorted(BC), sorted(BK), v, flush=True)
            if time.time() - t1 > share * 1.5: break
        if best[0] > overall[0]: overall = best
        print('Z_%d (%s): %d multisets of eight, %d of six; distinct patterns %d and %d; %d pairs of patterns; largest number of pairs of signings %d at %s' % (
            n, 'every multiset that contains 0' if how == 'all' else 'random or built', nc, nk, len(PC), len(PK), npairs, best[0], best[1]), flush=True)
        top = sorted(bysplit.items(), key=lambda kv: -kv[1])[:6]
        print('    largest by (split of the eight, split of the six, levels):', top, flush=True)
    print('Lemma P86: largest number of pairs met %d (the lemma has 224) at %s; failures %d; %.0f s' % (overall[0], overall[1], len(fails), time.time() - t0))

def s13_counts(B, n):
    A = L.analyse(list(B), n, half=True); S = A['S']; sums = S.sum(axis=1)
    bad = A['ANY']
    b = 2 * int((bad & (np.abs(sums) == 3)).sum()); o = 2 * int((bad & (np.abs(sums) != 3)).sum())
    return b, o, A['sizes']

def mode_s13(seed, secs):
    rng = random.Random(seed); t0 = time.time(); fails = []; cnt = 0
    mods = [15, 45, 75, 105, 35, 175, 315, 225, 135, 525, 385, 165, 495, 25, 125, 55, 65, 195, 5005 // 13, 455]
    best = dict(o=(0, None), tot=(0, None), b2o=(0, None))
    def one(B, n):
        nonlocal cnt
        b, o, sp = s13_counts(B, n); cnt += 1
        if o > 626 or b + o > 1260 or b + 2 * o > 1886:
            fails.append((n, sorted(B), b, o)); print('FAILURE 13s', n, sorted(B), 'b', b, 'o', o, flush=True)
        if o > best['o'][0]: best['o'] = (o, (n, sorted(B), 'b', b, 'split', sp))
        if b + o > best['tot'][0]: best['tot'] = (b + o, (n, sorted(B), 'o', o, 'split', sp))
        if b + 2 * o > best['b2o'][0]: best['b2o'] = (b + 2 * o, (n, sorted(B), 'b', b, 'o', o, 'split', sp))
        return b, o
    while time.time() - t0 < secs:
        n = rng.choice(mods)
        B = rand_multiset(rng, n, 13)
        b, o = one(B, n); cur = o + (b + o) / 8.0; stall = 0
        pp = ppowers(n)
        while stall < 150 and time.time() - t0 < secs:
            B2 = list(B); i = rng.randrange(13)
            comp = [B2[i] % q for q in pp]; k = rng.randrange(len(pp))
            comp[k] = (B2[rng.randrange(13)] % pp[k]) if rng.random() < 0.5 else rng.randrange(pp[k])
            B2[i] = crt(comp, pp)
            b2, o2 = one(B2, n); v = o2 + (b2 + o2) / 8.0
            if v >= cur:
                stall = 0 if v > cur else stall + 1
                B, cur = B2, v
            else:
                stall += 1
    print('Lemma 13s: %d multisets of thirteen elements (starts random or built, then climbing on o + (b + o)/8) in %.0f s; failures %d' % (cnt, time.time() - t0, len(fails)))
    print('  largest o (bad, sum other than +-3; the lemma has 626):', best['o'])
    print('  largest number of bad signings (T13 has 1260):', best['tot'])
    print('  largest b + 2o (the lemma has 1886):', best['b2o'])

mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3])
{'s8': mode_s8, 'p86': mode_p86, 's13': mode_s13}[mode](seed, secs)
