# Twelve elements: Theorem A's rows (above all (8,2,2)) and Lemma N12 against exact counts; a search for more than 1078.
# usage: ra_row.py built seed secs      multisets with 3-split (8,2,2) built to make II, III, N' large (several kinds) and perturbed
#        ra_row.py climb seed secs      annealing on the number of bad signings (any 3-split), from built and from random starts
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t12a')
import numpy as np
from rlib import *
from ra_common import *

mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
t0 = time.time()

def np10(A, n):
    """N' of a ten-element multiset from the definition (divisors prime to 3 of n)."""
    S = signs(len(A))
    F0 = S.sum(axis=1) == 0
    N = np.zeros(len(S), dtype=bool)
    for d in divisors(n):
        if d % 3 and d > 1:
            N |= bad_at(A, d)
    return int((N & ~F0).sum())

def rand_digits(k, p, levels):
    return tree_residues(rng, k, p, levels) if levels > 0 else [0] * k

def three_coords(a):
    j0 = rng.randint(1, a)
    u = rng.randrange(3 ** (j0 - 1))
    hi = a - j0
    res = []
    # class of eight
    if hi >= 1 and rng.random() < 0.65:
        first = [0, 0, 0, 0, 1, 1, 2, 2]
        rng.shuffle(first)
        if hi >= 2 and rng.random() < 0.5:
            more = rand_digits(8, 3, hi - 1)
        else:
            more = [0] * 8
        h8 = [f + 3 * x for f, x in zip(first, more)]
    else:
        h8 = rand_digits(8, 3, hi)
    dig = [0, 1, 2]
    rng.shuffle(dig)
    for h in h8:
        res.append(u + 3 ** (j0 - 1) * dig[0] + 3 ** j0 * h)
    for t in (1, 2):
        if hi == 0 or rng.random() < 0.75:
            h = rng.randrange(3 ** hi)
            hs = [h, h]
        else:
            hs = [rng.randrange(3 ** hi), rng.randrange(3 ** hi)]
        for h in hs:
            res.append(u + 3 ** (j0 - 1) * dig[t] + 3 ** j0 * h)
    return res

def lift(digs, p, b, i):
    """residues mod p^b with common prefix below level i, the given digits at level i, random tree above"""
    u = rng.randrange(p ** (i - 1))
    hi = b - i
    if hi > 0 and rng.random() < 0.5:
        hs = rand_digits(len(digs), p, hi)
    else:
        hs = [0] * len(digs)
    return [u + p ** (i - 1) * d + p ** i * h for d, h in zip(digs, hs)]

def build(n):
    """coordinates (lists of 12 residues) for the primes of n; elements 0..7 the class of eight, 8,9 = P, 10,11 = P'."""
    pps = dict(factor_pp(n))
    a, b, c = pps.get(3, 0), pps.get(5, 0), pps.get(7, 0)
    co = {3: three_coords(a)}
    kinds = ['k1', 'rand']
    if b >= 2:
        kinds.append('k2')
    if b >= 1 and c >= 1:
        kinds += ['k3a', 'k3b']
    kind = rng.choice(kinds)
    if b:
        perm = list(range(5)); rng.shuffle(perm)
        if kind == 'k1':
            d5 = [perm[1], perm[1], perm[2], perm[2], perm[3], perm[3], perm[4], perm[4], perm[0], perm[0], perm[0], perm[0]]
            order = list(range(8)); rng.shuffle(order)
            d5 = [d5[order[t]] for t in range(8)] + d5[8:]
            co[5] = lift(d5, 5, b, rng.randint(1, b))
        elif kind == 'k2':
            i = rng.randint(2, b)
            u = rng.randrange(5 ** (i - 2))
            ga, gb = rng.sample(range(5), 2)
            if rng.random() < 0.5:
                g = [ga] * 4 + [gb] * 4 + [ga, gb] + rng.choice([[ga, gb], [gb, ga]])
                d = [perm[0], perm[1], perm[2], perm[3]] * 2 + [perm[4]] * 4
            else:
                g = [ga] * 5 + [gb] * 3 + [gb] * 4
                d = perm[:] + perm[:3] + [perm[3], perm[4]] + rng.choice([[perm[3], perm[4]], [perm[4], perm[3]]])
            order = list(range(8)); rng.shuffle(order)
            g = [g[order[t]] for t in range(8)] + g[8:]
            d = [d[order[t]] for t in range(8)] + d[8:]
            hs = rand_digits(12, 5, b - i) if (b > i and rng.random() < 0.5) else [0] * 12
            co[5] = [u + 5 ** (i - 2) * gg + 5 ** (i - 1) * dd + 5 ** i * h for gg, dd, h in zip(g, d, hs)]
        elif kind in ('k3a', 'k3b'):
            p7 = list(range(7)); rng.shuffle(p7)
            if kind == 'k3a':
                # T = four of the eight; singles: four of the eight, P, P'
                d7 = [p7[0]] * 4 + [p7[1], p7[2], p7[3], p7[4]] + [p7[5], p7[6]] + rng.choice([[p7[5], p7[6]], [p7[6], p7[5]]])
                d5 = [perm[1], perm[2], perm[3], perm[4]] + [perm[0]] * 8
            else:
                # T = two of the eight and P (or P'); six singles in the eight
                d7 = [p7[0]] * 2 + [p7[1], p7[2], p7[3], p7[4], p7[5], p7[6]] + [p7[0]] * 4
                x = [perm[3], perm[4]]
                d5 = [perm[1], perm[2]] + [perm[0]] * 6 + x + rng.choice([x, x[::-1]])
            order = list(range(8)); rng.shuffle(order)
            d7 = [d7[order[t]] for t in range(8)] + d7[8:]
            d5 = [d5[order[t]] for t in range(8)] + d5[8:]
            co[5] = lift(d5, 5, b, rng.randint(1, b))
            co[7] = lift(d7, 7, c, rng.randint(1, c))
        else:
            co[5] = rand_digits(12, 5, b)
    if c and 7 not in co:
        co[7] = rand_digits(12, 7, c) if rng.random() < 0.5 else [rng.randrange(7 ** c)] * 12
    return kind, co

def to_multiset(co, n):
    ps = sorted(co)
    mods = [p ** vp(n, p) for p in ps]
    return [crt([co[p][e] for p in ps], mods) for e in range(len(co[ps[0]]))]

def perturb(co, n):
    co = {p: list(v) for p, v in co.items()}
    p = rng.choice(sorted(co))
    a = vp(n, p)
    i = rng.randrange(len(co[p]))
    r = rng.random()
    if r < 0.4:
        j = rng.randrange(len(co[p]))
        co[p][i] = co[p][j]
    elif r < 0.8:
        lev = rng.randrange(a)
        co[p][i] = (co[p][i] + rng.randrange(1, p) * p ** lev) % p ** a
    else:
        co[p][i] = rng.randrange(p ** a)
    return co

stats = {}
def bump(k, v=1):
    stats[k] = stats.get(k, 0) + v
best = {}
failures = []
splits = {}
tens = {}

def examine(B, n, kind=None):
    r = analyse(B, n)
    f1, info = check_row(B, n, r)
    f2, info2 = check_N12(B, n, r)
    fails = f1 + f2
    tot = info['tot']
    bump('multisets')
    sp = info['sizes']
    s = splits.setdefault(sp, [0, 0, 0, 0])
    s[0] += 1; s[1] = max(s[1], info['ii']); s[2] = max(s[2], info['iii']); s[3] = max(s[3], tot)
    if info2['np']:
        bump("N' nonempty")
    if info2['n7']:
        bump('N_7 nonempty')
    if sp == (8, 2, 2):
        bump('(8,2,2)')
        # the referee's sharper statement: with the 3-split (8,2,2), 1078 (154) holds exactly when
        # (2) at the first live level of 5 all of B is one group with classes P u P' and four pairs, and (3) III \ F0 has 32;
        # and under (2) alone the number beyond sum 0 is exactly 122 + |III \ F0|.
        c8_, p1_, p2_ = r['cls']
        l5_ = live_levels(B, n, 5)
        cond2 = False
        if l5_ and l5_[0][1] == ((4, 2, 2, 2, 2),) and l5_[0][2] == 0:
            q = 5 ** l5_[0][0]
            pp = sorted(B[i] % q for i in p1_ + p2_)
            cond2 = (pp[0] == pp[3])
        if cond2:
            bump('(8,2,2) with the structure (2) of the referee')
            if tot != 122 + info['iii']:
                fails.append('referee formula fails: %d is not 122 + %d' % (tot, info['iii']))
        # III \ F0 = (pairs opposite) x (bad signings of the eight, outside its F0, bad at a divisor modulo which
        # the two elements of P are congruent and the two of P' are congruent)
        A8 = [B[i] for i in c8_]
        S8 = signs(8)
        u8 = np.zeros(256, dtype=bool)
        for d in divisors(n):
            if (B[p1_[0]] - B[p1_[1]]) % d == 0 and (B[p2_[0]] - B[p2_[1]]) % d == 0:
                u8 |= bad_at(A8, d)
        c3 = int((u8 & (S8.sum(axis=1) != 0)).sum())
        if info['iii'] != 4 * c3:
            fails.append('referee description of III fails: %d is not 4 x %d' % (info['iii'], c3))
        if (tot == 154) != (cond2 and info['iii'] == 32):
            fails.append('referee iff fails: tot %d, structure %r, III %d' % (tot, cond2, info['iii']))
        if info['extra']:
            bump('(8,2,2) with the two extra signings of II')
        if tot == 154:
            bump('(8,2,2) with exactly 154')
        if mode == 'built' or info['extra']:
            c8, p1, p2 = r['cls']
            A1 = [B[i] for i in c8 + p1]
            A2 = [B[i] for i in c8 + p2]
            n1, n2 = np10(A1, n), np10(A2, n)
            bump('ten-element sub-multisets recounted', 2)
            for A, c in ((A1, n1), (A2, n2)):
                if c:
                    key = (tuple(x[1:] for x in live_levels(A, n, 5)), tuple(x[1:] for x in live_levels(A, n, 7)))
                    tens[key] = tens.get(key, 0) + 1
            if n1 > 2 or n2 > 2:
                fails.append("N' of a ten-element sub-multiset: %d, %d" % (n1, n2))
            if info['extra'] and not (n1 == 2 and n2 == 2):
                fails.append("extra signings without N' in both tens: %d, %d" % (n1, n2))
            if info['extra']:
                k = (kind, n1, n2)
                bump('extra by kind %r' % (k,))
    if tot + 924 > 1078:
        fails.append('MORE THAN 1078: %d' % (tot + 924))
    if fails:
        bump('FAILURES')
        if len(failures) < 30:
            failures.append((n, sorted(B), fails))
        print('FAILURE', n, sorted(B), fails, flush=True)
    return tot, info

if mode == 'built':
    moduli = [15, 45, 75, 105, 135, 225, 315, 525, 675, 945, 1575, 405]
    bymod = {}
    while time.time() - t0 < secs:
        n = rng.choice(moduli)
        kind, co = build(n)
        if rng.random() < 0.35:
            co = perturb(co, n)
            kind = kind + '+1'
            if rng.random() < 0.3:
                co = perturb(co, n)
                kind = kind + '+1'
        B = to_multiset(co, n)
        bymod[n] = bymod.get(n, 0) + 1
        bump('kind ' + kind)
        examine(B, n, kind)
    desc = 'built multisets (3-split (8,2,2) unless a perturbation changed it), seed %d, by modulus %r' % (seed, dict(sorted(bymod.items())))
else:
    moduli = [45, 135, 225, 315, 105, 75, 63, 189, 675, 525, 405, 27, 81, 15, 945]
    top = 0
    topB = None
    restarts = 0
    while time.time() - t0 < secs:
        n = rng.choice(moduli)
        restarts += 1
        if rng.random() < 0.5:
            kind, co = build(n)
        else:
            pps = factor_pp(n)
            co = {p: tree_residues(rng, 12, p, a) for p, a in pps}
        cur, _ = examine(to_multiset(co, n), n)
        stale = 0
        while stale < 150 and time.time() - t0 < secs:
            co2 = perturb(co, n)
            if rng.random() < 0.2:
                co2 = perturb(co2, n)
            val, _ = examine(to_multiset(co2, n), n)
            if val > cur or (val == cur and rng.random() < 0.5) or (val >= cur - 4 and rng.random() < 0.03):
                if val > cur:
                    stale = 0
                else:
                    stale += 1
                co, cur = co2, val
            else:
                stale += 1
            if val > top:
                top, topB = val, (n, sorted(to_multiset(co2, n)))
        bump('climbs ending at %d beyond sum 0' % cur)
    desc = 'annealing on the number of bad signings, seed %d, %d starts; largest number beyond sum 0 met: %d at %r' % (seed, restarts, top, topB)

print('==', desc)
for k in sorted(stats):
    print('  %-60s %d' % (k, stats[k]))
print('  by 3-split: multisets, largest II\\F0, largest III\\F0, largest Bad\\F0 (allowed)')
for sp in sorted(splits, key=lambda s: (len(s), [-x for x in s])):
    s = splits[sp]
    print('   %-12r %8d  %4d (%3d)  %4d (%3d)  %4d (%3d)' % (sp, s[0], s[1], ROW_II[sp], s[2], ROW_III[sp], s[3], ROW[sp]))
if tens:
    print("  ten-element sub-multisets C_8 u P, C_8 u P' with N' nonempty, by structure (live levels of 5 ; of 7): count")
    for k, v in sorted(tens.items(), key=lambda kv: -kv[1])[:12]:
        print('   ', k, v)
print('  FAILURES:', stats.get('FAILURES', 0), failures[:5])
print('seconds: %d' % (time.time() - t0))
