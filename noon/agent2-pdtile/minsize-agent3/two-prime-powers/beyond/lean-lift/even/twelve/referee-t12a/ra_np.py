# N' (signings bad at some divisor prime to 3, signs not adding up to 0) counted from the definition.
# usage: ra_np.py m mode args...     m = 10 (Lemma N of N1: at most 2) or 12 (Lemma N12: at most 8, and its parts)
#   prime p            all multisets of m elements containing 0 on Z_p
#   z25 part parts secs    all multisets on Z_25 up to affine maps (canonical class sizes; two classes rotated to normal form)
#   z35 part parts secs    all multisets on Z_35 up to affine maps (canonical margins of the 5 x 7 table)
#   rand seed secs     tree-shaped random multisets on moduli prime to 3, and neighbours of those with N' nonempty
import sys, time, random, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t12a')
import numpy as np
from rlib import *
from ra_common import *

m = int(sys.argv[1]); mode = sys.argv[2]
LIMIT = 2 if m == 10 else 8
t0 = time.time()
stats = dict(multisets=0, nonempty=0, fails=0)
hist = {}
kinds = {}
failures = []

def np_count(B, n):
    """N' from the definition on a modulus prime to 3: bad at some d > 1 (all d | n), not sum 0."""
    S = signs(len(B))
    F0 = S.sum(axis=1) == 0
    N = np.zeros(len(S), dtype=bool)
    masks = {1: F0}
    for d in divisors(n):
        if d > 1:
            masks[d] = bad_at(B, d)
            N |= masks[d]
    return N & ~F0, masks, F0

def handle(B, n):
    Np, masks, F0 = np_count(B, n)
    c = int(Np.sum())
    stats['multisets'] += 1
    hist[c] = hist.get(c, 0) + 1
    if c:
        stats['nonempty'] += 1
        key = (tuple(x[1:] for x in live_levels(B, n, 5)), tuple(x[1:] for x in live_levels(B, n, 7)))
        k = kinds.setdefault(key, [0, 0])
        k[0] += 1
        k[1] = max(k[1], c)
    bad = []
    if c > LIMIT:
        bad.append("N' has %d > %d" % (c, LIMIT))
    if m == 10 and c:
        # one signing with its negative
        idx = np.nonzero(Np)[0]
        if not (len(idx) == 2 and idx[0] + idx[1] == len(Np) - 1):
            bad.append("N' is not one signing with its negative")
    if m == 12:
        r = dict(F0=F0, Np=Np, masks=masks)
        f, info = check_N12(B, n, r)
        bad += f
    if bad:
        stats['fails'] += 1
        if len(failures) < 20:
            failures.append((n, list(B), bad))
        print('FAILURE', n, list(B), bad, flush=True)
    return c

def comps(total, k):
    if k == 1:
        yield (total,)
        return
    for x in range(total, -1, -1):
        for rest in comps(total - x, k - 1):
            yield (x,) + rest

def canon_margins(total, p):
    out = []
    for c in comps(total, p):
        best = max(tuple(c[(u * a + t) % p] for a in range(p)) for u in range(1, p) for t in range(p))
        if c == best:
            out.append(c)
    return out

def bounded(total, cap):
    """tuples x with 0 <= x_j <= cap_j and sum = total"""
    if len(cap) == 1:
        if total <= cap[0]:
            yield (total,)
        return
    rest_cap = sum(cap[1:])
    for x in range(min(total, cap[0]), max(0, total - rest_cap) - 1, -1):
        for rest in bounded(total - x, cap[1:]):
            yield (x,) + rest

def tables(R, C):
    def rec(a, cap):
        if a == len(R) - 1:
            yield (tuple(cap),)
            return
        for row in bounded(R[a], cap):
            newcap = tuple(c - x for c, x in zip(cap, row))
            for rest in rec(a + 1, newcap):
                yield (row,) + rest
    return rec(0, tuple(C))

complete = True
if mode == 'prime':
    p = int(sys.argv[3])
    for rest in itertools.combinations_with_replacement(range(p), m - 1):
        handle((0,) + rest, p)
    desc = 'ALL multisets of %d elements containing 0 on Z_%d' % (m, p)
elif mode == 'z25':
    part, parts, secs = int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
    margins = canon_margins(m, 5)
    done = 0
    rotmax = {}
    def is_normal(c):
        return c == max(tuple(c[(a + t) % 5] for a in range(5)) for t in range(5))
    vecs = {s: list(comps(s, 5)) for s in range(m + 1)}
    nvecs = {s: [c for c in vecs[s] if is_normal(c)] for s in range(m + 1)}
    for mi, R in enumerate(margins):
        if mi % parts != part:
            continue
        if time.time() - t0 > secs:
            complete = False
            break
        nonempty = [a for a in range(5) if R[a] > 0]
        norm = set(nonempty[:2])
        lists = [(nvecs[R[a]] if a in norm else vecs[R[a]]) for a in range(5)]
        for combo in itertools.product(*lists):
            B = []
            for a in range(5):
                for y in range(5):
                    B += [a + 5 * y] * combo[a][y]
            handle(B, 25)
        done += 1
    desc = 'multisets of %d elements on Z_25 up to affine maps, part %d of %d: %d canonical lists of class sizes done%s' % (
        m, part, parts, done, '' if complete else ' (STOPPED BY TIME, NOT COMPLETE)')
elif mode == 'z35':
    part, parts, secs = int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
    RM = canon_margins(m, 5)
    CM = canon_margins(m, 7)
    if len(sys.argv) > 6 and sys.argv[6] == 'full7':
        CM = [C for C in CM if min(C) >= 1]   # only multisets with all seven classes modulo 7 occupied
    val = [[crt([a, b], [5, 7]) for b in range(7)] for a in range(5)]
    pairs = [(R, C) for R in RM for C in CM]
    done = 0
    skip = int(sys.argv[7]) if len(sys.argv) > 7 else 0   # pairs of this part already done by an earlier run
    seen = 0
    for pi, (R, C) in enumerate(pairs):
        if pi % parts != part:
            continue
        seen += 1
        if seen <= skip:
            continue
        if time.time() - t0 > secs:
            complete = False
            break
        for T in tables(R, C):
            B = []
            for a in range(5):
                for b in range(7):
                    if T[a][b]:
                        B += [val[a][b]] * T[a][b]
            handle(B, 35)
        done += 1
    if len(sys.argv) > 6 and sys.argv[6] == 'full7':
        print('RESTRICTED to multisets with all seven classes modulo 7 occupied')
    desc = 'multisets of %d elements on Z_35 up to affine maps, part %d of %d (the first %d pairs of this part skipped): %d of %d pairs of canonical margins done%s' % (
        m, part, parts, skip, done, len([1 for i in range(len(pairs)) if i % parts == part]), '' if complete else ' (STOPPED BY TIME, NOT COMPLETE)')
elif mode == 'z35count':
    from functools import lru_cache
    RM = canon_margins(m, 5)
    CM = canon_margins(m, 7)
    if len(sys.argv) > 3 and sys.argv[3] == 'full7':
        CM = [C for C in CM if min(C) >= 1]
    @lru_cache(maxsize=None)
    def cnt(Rrest, cap):
        if len(Rrest) == 1:
            return 1
        tot = 0
        for row in bounded(Rrest[0], cap):
            tot += cnt(Rrest[1:], tuple(sorted(c - x for c, x in zip(cap, row))))
        return tot
    total = 0
    per = []
    for R in RM:
        for C in CM:
            c = cnt(tuple(R), tuple(sorted(C)))
            total += c
            per.append(c)
    print('canonical row margins', len(RM), 'canonical column margins', len(CM), 'pairs', len(per), 'tables in all', total, 'largest for one pair', max(per))
    sys.exit(0)
elif mode == 'rand':
    seed, secs = int(sys.argv[3]), float(sys.argv[4])
    rng = random.Random(seed)
    moduli = [25, 35, 125, 175, 245, 49, 55, 77, 385, 875, 1225, 275, 65, 91, 625]
    bymod = {}
    nb = 0
    while time.time() - t0 < secs:
        n = rng.choice(moduli)
        B = tree_multiset(rng, m, n)
        c = handle(B, n)
        bymod[n] = bymod.get(n, 0) + 1
        if c:
            # neighbours: one element moved
            for _ in range(60):
                B2 = list(B)
                i = rng.randrange(m)
                if rng.random() < 0.5:
                    B2[i] = rng.randrange(n)
                else:
                    pps = factor_pp(n)
                    p, a = rng.choice(pps)
                    q = p ** rng.randint(1, a)
                    j = rng.randrange(m)
                    # give element i the residue of element j modulo q, or shift it by n/q-type step
                    if rng.random() < 0.5:
                        B2[i] = (B2[i] + (n // q) * rng.randrange(1, q)) % n
                    else:
                        B2[i] = (B2[i] + rng.randrange(1, p) * (q // p) * pow(n // p ** a, -1, p ** a) * (n // p ** a)) % n
                handle(sorted(B2), n)
                nb += 1
    desc = 'tree-shaped random multisets of %d elements, seed %d, by modulus %r, and %d neighbours of those with N\' nonempty' % (
        m, seed, dict(sorted(bymod.items())), nb)

print('==', desc)
print('  multisets', stats['multisets'], ' with N\' nonempty', stats['nonempty'], ' sizes of N\' met:', dict(sorted(hist.items())))
print('  structures met with N\' nonempty ((sizes of full groups, outside) at the live levels of 5 ; of 7): multisets, largest N\'')
for k, v in sorted(kinds.items(), key=lambda kv: -kv[1][0])[:40]:
    print('   ', k, v)
print('  FAILURES:', stats['fails'], failures[:5])
print('seconds: %d' % (time.time() - t0))
