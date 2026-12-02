# Referee's test of Statement U (i), (ii), (iii) of R888 on multisets of sixteen elements, by an exact counter of its own
# (refcyc.py).  N'(A) = the signings outside "sum 0" that are bad at some divisor e > 1 of the modulus (moduli prime to 3).
# usage: ck_n16.py SECONDS SEED
import sys, time, itertools
import numpy as np
import refcyc as rc

T_END = time.time() + float(sys.argv[1]); SEED = int(sys.argv[2])
rng = np.random.default_rng(SEED)
t0 = time.time()
LARGE = {(4, 4, 4, 2, 2): 128, (6, 4, 2, 2, 2): 120, (8, 2, 2, 2, 2): 112}
SUM0 = (rc.SUM8[:, None] + rc.SUM8[None, :]) == 0
H1 = np.repeat(np.arange(256), 256).reshape(256, 256)

def large_of(R, primes):
    # (list, level) if A is one full group at a level of 5 with a large list, else None
    j = [p for p, a in primes].index(5) if 5 in [p for p, a in primes] else None
    if j is None:
        return None
    a = primes[j][1]
    r = R[:, j]
    for i in range(1, a + 1):
        low = set(int(x) % 5 ** (i - 1) for x in r)
        if len(low) > 1:
            return None                       # not in one class modulo 5^(i-1): no later level can be one full group of all
        cl = {}
        for x in r:
            cl[int(x) % 5 ** i] = cl.get(int(x) % 5 ** i, 0) + 1
        if len(cl) == 5:
            L = tuple(sorted(cl.values(), reverse=True))
            return (L, i) if L in LARGE else None
        if len(cl) > 1:
            return None
    return None

stats = dict(n=0, large=0, notlarge=0)
hist = {}
best_nl = (-1, None, None)
best_all = (-1, None, None)
viol = []

def count(R, primes, kind=''):
    global best_nl, best_all
    bad_any = np.zeros((256, 256), dtype=bool)
    per5 = {}
    j5 = [p for p, a in primes].index(5) if 5 in [p for p, a in primes] else None
    for ks in rc.divisors(primes):
        b = rc.bad16(R, primes, ks)
        bad_any |= b
        if j5 is not None and all(k == 0 for t, k in enumerate(ks) if t != j5):
            per5[ks[j5]] = b
    Np = bad_any & ~SUM0
    n = int(Np.sum())
    stats['n'] += 1
    lg = large_of(R, primes)
    # (H) and (iii): closed under negation; at most half with a given part on the first eight, on the last eight
    assert n == int(Np[::-1, ::-1].sum()) and (Np == Np[::-1, ::-1]).all()
    if n:
        assert int(Np.sum(axis=1).max()) * 2 <= n and int(Np.sum(axis=0).max()) * 2 <= n
    if n > 136:
        viol.append(('more than 136', n, R.tolist(), primes))
    if lg is not None:
        stats['large'] += 1
        L, i = lg
        # (ii): N_5 = bad at 5^i outside sum 0 = five equal class sums 2u; 128, 120, 112; inside N'; at most 8 others
        N5 = per5[i] & ~SUM0
        cls = sorted(set(int(x) % 5 ** i for x in R[:, j5]))
        ind = np.array([[1 if int(R[e, j5]) % 5 ** i == c else 0 for c in cls] for e in range(16)], dtype=np.int64)
        cs = (rc.S8 @ ind[:8])[:, None, :] + (rc.S8 @ ind[8:])[None, :, :]
        eq = (cs == cs[:, :, :1]).all(axis=2) & (np.abs(cs[:, :, 0]) == 2)
        eq0 = (cs == cs[:, :, :1]).all(axis=2) & (cs[:, :, 0] != 0)
        if not ((N5 == eq).all() and (eq == eq0).all() and int(N5.sum()) == LARGE[L] and not (N5 & ~Np).any() and n - int(N5.sum()) <= 8):
            viol.append(('clause (ii)', n, int(N5.sum()), R.tolist(), primes))
        if n > best_all[0]:
            best_all = (n, R.copy(), primes)
    else:
        stats['notlarge'] += 1
        hist[n] = hist.get(n, 0) + 1
        if n > 96:
            viol.append(('NOT LARGE AND MORE THAN 96', n, R.tolist(), primes))
        if n > best_nl[0]:
            best_nl = (n, R.copy(), primes, kind)
    return n, lg

# ---------- cross-check of the counter against floating point from the definition, on small moduli
def float_count(elems, n):
    # all divisors e > 1 of n, complex floating point, from the definition
    idx = np.arange(65536)
    SG = 1 - 2 * ((idx[:, None] >> np.arange(16)) & 1)
    bad = np.zeros(65536, dtype=bool)
    for e in range(2, n + 1):
        if n % e == 0:
            z = np.exp(2j * np.pi * (np.array(elems) % e) / e)
            bad |= np.abs(SG @ z) < 1e-7
    return int((bad & (SG.sum(axis=1) != 0)).sum())

for primes in ([(5, 1), (7, 1)], [(5, 2), (7, 1)], [(5, 1), (7, 1), (11, 1)], [(5, 1), (7, 1), (13, 1)]):
    for trial in range(3):
        R = np.array([[int(rng.integers(0, min(p ** a, 4 if trial else p ** a))) for p, a in primes] for _ in range(16)], dtype=np.int64)
        n, el = rc.crt(R, primes)
        c, lg = count(R, primes, 'float-check')
        assert c == float_count(el, n), (c, float_count(el, n), el, n)
# the author's multiset with 70 on Z_455, and one with 136
el = [19, 69, 86, 149, 149, 212, 214, 294, 303, 344, 359, 359, 394, 394, 409, 450]
P455 = [(5, 1), (7, 1), (13, 1)]
c, lg = count(rc.residues(el, P455), P455, 'the text')
print('the text\'s multiset on Z_455: |N\'| =', c, 'large:', lg, '; by floating point:', float_count(el, 455))
assert c == 70 and lg is None
P35 = [(5, 1), (7, 1)]
R136 = np.array([[c5, c7] for c5, c7 in zip([0]*4 + [1]*4 + [2]*4 + [3]*2 + [4]*2, [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6])], dtype=np.int64)
c, lg = count(R136, P35, 'built')
print('(4,4,4,2,2) at 5 with (4,2^6) at 7 on Z_35: |N\'| =', c, 'large:', lg)
assert c == 136 and lg is not None
print('counter cross-checked against floating point on 12 drawn multisets [%.0f s]' % (time.time() - t0)); sys.stdout.flush()

# ---------- built multisets that are NOT large, made to have many signings in N'
P = [(5, 2), (7, 1), (11, 1), (13, 1)]
def build(r5, r7, r11=None, r13=None):
    r11 = r11 or [0] * 16; r13 = r13 or [0] * 16
    return np.array([[a, b, c, d] for a, b, c, d in zip(r5, r7, r11, r13)], dtype=np.int64)
built = []
# S6: (7,4,1^5) at 7 ; (12,1,1,1,1) at 5 : elements 0..4 single at 7, 5..11 the seven, 12..15 the four
r7 = [1, 2, 3, 4, 5] + [0] * 7 + [6] * 4
r5 = [0] * 12 + [1, 2, 3, 4]
built.append(('N_7x: (7,4,1^5) at 7, (12,1,1,1,1) at 5', build(r5, r7)))
#   with 13: the four in one class, twelve single ; with 11: six = the four and two of the twelve, ten single
r13 = list(range(1, 13)) + [0] * 4
built.append(('the same with (4,1^12) at 13', build(r5, r7, None, r13)))
for pair in ((0, 1), (5, 6), (0, 5)):
    r11 = [None] * 16
    for e in (12, 13, 14, 15) + pair:
        r11[e] = 0
    k = 1
    for e in range(16):
        if r11[e] is None:
            r11[e] = k; k += 1
    built.append((f'the same with (4,1^12) at 13 and (6,1^10) at 11, the six = the four and the elements {pair}', build(r5, r7, r11, r13)))
    built.append((f'(7,4,1^5) at 7, (12,1,1,1,1) at 5, (6,1^10) at 11 with the elements {pair}, no 13', build(r5, r7, r11)))
# S2: (10,1^6) at 7 ; (12,1,1,1,1) at 5
r7b = [1, 2, 3, 4, 5, 6] + [0] * 10
built.append(('N_7x: (10,1^6) at 7, (12,1,1,1,1) at 5', build(r5, r7b)))
built.append(('the same with (4,1^12) at 13', build(r5, r7b, None, r13)))
r11b = [0] * 6 + list(range(1, 11))
built.append(('the same with (6,1^10) at 11, the six = the single elements of 7', build(r5, r7b, r11b, r13)))
# S1: (10,1^6) at 7 ; (7,6,1,1,1) at 5
r5c = [0] * 6 + [1] * 7 + [2, 3, 4]
built.append(('N_7x: (10,1^6) at 7, (7,6,1,1,1) at 5', build(r5c, r7b)))
# S3: two full groups (7,1,1,1,1) and (1^5) at level 2 of 5 (N_5 = 70), with (4,2^6) at 7
r5d = [0] * 7 + [5, 10, 15, 20] + [1, 6, 11, 16, 21]
for trial in range(4):
    perm = list(range(16)) if trial == 0 else [int(x) for x in rng.permutation(16)]
    r7d = [0] * 16
    for s, c in enumerate([0] * 4 + [1] * 2 + [2] * 2 + [3] * 2 + [4] * 2 + [5] * 2 + [6] * 2):
        r7d[perm[s]] = c
    built.append((f'N_5 = 70: (7,1,1,1,1) and (1^5) at level 2 of 5, with (4,2^6) at 7 (placement {trial})', build(r5d, r7d)))
# S4: E_5: (5,5,2,2,2) with the fives full at level 2, with (4,2^6) at 7
r5e = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4]
built.append(('E_5: (5,5,2,2,2) at 5, the fives full modulo 25', build(r5e, [0] * 16)))
built.append(('the same with (4,2^6) at 7', build(r5e, [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6])))
built.append(('the same with (4,2^6) at 7, the four among the pairs of 5', build(r5e, [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 0, 0, 0, 0, 6, 6])))
# S5: ((4,4,2,2,2); 2) at level 2
r5f = [0] * 4 + [5] * 4 + [10] * 2 + [15] * 2 + [20] * 2 + [1, 1]
built.append(('((4,4,2,2,2); 2) at level 2 of 5, with (4,2^6) at 7', build(r5f, [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6])))
# near the large lists (one element moved out of a large list)
for name, r5g in (('(4,4,4,3,1)', [0]*4 + [1]*4 + [2]*4 + [3]*3 + [4]), ('(5,4,3,2,2)', [0]*5 + [1]*4 + [2]*3 + [3]*2 + [4]*2),
                  ('(6,4,3,2,1)', [0]*6 + [1]*4 + [2]*3 + [3]*2 + [4]), ('(8,3,2,2,1)', [0]*8 + [1]*3 + [2]*2 + [3]*2 + [4]),
                  ('(7,3,2,2,2)', [0]*7 + [1]*3 + [2]*2 + [3]*2 + [4]*2), ('(5,5,2,2,2)', [0]*5 + [1]*5 + [2]*2 + [3]*2 + [4]*2)):
    built.append((f'{name} at 5 with (4,2^6) at 7', build(r5g, [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6])))
print('built multisets (Z_25025 = 25*7*11*13, by residues):')
seeds = []
for name, R in built:
    c, lg = count(R, P, 'built')
    modb, elb = rc.crt(R, P)
    fc = float_count(elb, modb)
    assert fc == c, (name, c, fc)
    print(f'   |N\'| = {c:4d}  large: {lg}   {name}')
    if lg is None:
        seeds.append((c, R, name))
print('   [%.0f s]' % (time.time() - t0)); sys.stdout.flush()

# ---------- drawn multisets from templates (Z_25*7*11, Z_25*7*13, Z_125*7, Z_5*49*11)
T5 = [[[4], [4], [4], [2], [2]], [[6], [4], [2], [2], [2]], [[8], [2], [2], [2], [2]],            # large
      [[4], [4], [4], [3], [1]], [[5], [4], [3], [2], [2]], [[7], [3], [2], [2], [2]], [[5], [5], [2], [2], [2]],
      [[12], [1], [1], [1], [1]], [[7], [6], [1], [1], [1]], [[7, 1, 1, 1, 1], [1, 1, 1, 1, 1]], [[4, 4, 2, 2, 2], [2]],
      [[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [2], [2], [2]], [[4, 4, 4, 2, 2]], [[5, 3, 1, 1, 1], [1, 1, 1, 1, 1]], [[6, 2, 2, 2, 2], [2]],
      [[4, 2, 2], [4], [2], [2]], [[2, 2, 2, 1, 1], [4], [2], [2]], [[10], [3], [1], [1], [1]], [[16]]]
T7 = [[10, 1, 1, 1, 1, 1, 1], [7, 4, 1, 1, 1, 1, 1], [8, 3, 1, 1, 1, 1, 1], [6, 5, 1, 1, 1, 1, 1], [5, 4, 3, 1, 1, 1, 1], [4, 4, 4, 1, 1, 1, 1],
      [4, 2, 2, 2, 2, 2, 2], [3, 3, 2, 2, 2, 2, 2], [6, 3, 3, 1, 1, 1, 1], [4, 3, 3, 3, 1, 1, 1], [16], [9, 7]]
T11 = [[6] + [1] * 10, [4, 3] + [1] * 9, [16], [16]]
T13 = [[4] + [1] * 12, [16], [16]]

def lay(sizes, perm):
    out = [0] * 16; s = 0
    for c, k in enumerate(sizes):
        for _ in range(k):
            out[perm[s]] = c; s += 1
    return out

def lay5(tpl, perm, a):
    out = [0] * 16; s = 0
    for c, subs in enumerate(tpl):
        for t, k in enumerate(subs):
            for _ in range(k):
                out[perm[s]] = (c + 5 * t) % (5 ** a); s += 1
    return out

def some_perm():
    u = rng.random()
    if u < 0.3:
        return list(range(16))
    if u < 0.45:
        return list(range(15, -1, -1))
    if u < 0.6:
        k = int(rng.integers(1, 16)); return [(x + k) % 16 for x in range(16)]
    return [int(x) for x in rng.permutation(16)]

MODS = [[(5, 2), (7, 1), (11, 1)], [(5, 2), (7, 1), (13, 1)], [(5, 3), (7, 1)], [(5, 1), (7, 2), (11, 1)], [(5, 2), (7, 1), (11, 1), (13, 1)]]
drawn = 0
t_draw = t0 + 0.35 * (T_END - t0)
while time.time() < t_draw:
    primes = MODS[int(rng.integers(0, len(MODS)))]
    cols = []
    for p, a in primes:
        perm = some_perm()
        if p == 5:
            col = lay5(T5[int(rng.integers(0, len(T5)))], perm, a)
            if a >= 2 and rng.random() < 0.3:      # third digits or other second digits on some elements
                for e in range(16):
                    if rng.random() < 0.2:
                        col[e] = (col[e] + 5 ** (a - 1) * int(rng.integers(0, 5))) % 5 ** a
        elif p == 7:
            col = lay(T7[int(rng.integers(0, len(T7)))], perm)
            if a == 2 and rng.random() < 0.5:
                col = [(c + 7 * int(rng.integers(0, 7))) for c in col]
        elif p == 11:
            col = lay(T11[int(rng.integers(0, len(T11)))], perm)
        else:
            col = lay(T13[int(rng.integers(0, len(T13)))], perm)
        cols.append(col)
    R = np.array(cols, dtype=np.int64).T.copy()
    c, lg = count(R, primes, 'drawn')
    drawn += 1
    if lg is None and c >= 36:
        seeds.append((c, R if len(primes) == 4 else None, 'drawn') if len(primes) == 4 else (c, R, primes))
print(f'drawn from templates: {drawn} multisets   [{time.time()-t0:.0f} s]'); sys.stdout.flush()

# ---------- walks from the best that are not large: one element changes its residue at one prime; a move that makes it large is refused
def norm_seed(s):
    if len(s) == 3 and isinstance(s[2], list):
        return s[0], s[1], s[2]
    return s[0], s[1], P
cands = sorted((norm_seed(s) for s in seeds if s[1] is not None), key=lambda s: -s[0])
walks = 0; moves = 0
wi = 0
while time.time() < T_END and cands:
    if len(sys.argv) > 3 and sys.argv[3] == 'spread':
        # every start with at least 16 signings in N' has its turn, in a drawn order (not only the twelve largest)
        pool = [s for s in cands if s[0] >= 16]
        c0, R0, primes = pool[int(rng.integers(0, len(pool)))]
    else:
        c0, R0, primes = cands[wi % min(len(cands), 12)]
    wi += 1
    R = R0.copy(); cur = c0
    t_walk = time.time() + 25
    while time.time() < min(t_walk, T_END):
        Rn = R.copy()
        nch = 1 if rng.random() < 0.7 else 2
        for _ in range(nch):
            e = int(rng.integers(0, 16)); j = int(rng.integers(0, len(primes)))
            p, a = primes[j]
            u = rng.random()
            if u < 0.4:
                Rn[e, j] = int(rng.integers(0, p ** a))
            elif u < 0.8:
                Rn[e, j] = Rn[int(rng.integers(0, 16)), j]
            else:
                Rn[e, j] = (Rn[int(rng.integers(0, 16)), j] + p ** (a - 1) * int(rng.integers(0, p))) % p ** a
        c, lg = count(Rn, primes, 'walk')
        moves += 1
        if lg is None and c >= cur:
            R = Rn; cur = c
    walks += 1
print(f'walks: {walks}, {moves} counts in them   [{time.time()-t0:.0f} s]')

print('counted in all:', stats)
print('not large, by |N\'| (value, how many):', sorted(hist.items(), reverse=True)[:25])
n, R, primes, kind = best_nl
mod, el = rc.crt(R, primes)
print(f'largest |N\'| of a multiset that is not large: {n} ({kind}) on Z_{mod}: {sorted(el)}')
n2, R2, primes2 = best_all
if R2 is not None:
    mod2, el2 = rc.crt(R2, primes2)
    print(f'largest |N\'| of a large one: {n2} on Z_{mod2}: {sorted(el2)}')
print('violations:', viol if viol else 'none')
print('asserted on every multiset: N\' closed under negation; at most half of N\' with a given part on the first eight and on the last eight elements;')
print('recorded as violations (none means none): |N\'| > 136; a multiset that is not large with |N\'| > 96; for a large one: N_5 (bad at 5^i, sum not 0) is not exactly "five equal class sums +-2", or not 128/120/112, or not inside N\', or more than 8 others')
