"""agent3, 29 November 2026.  For each odd number of marks m of the picture's grid from 13 on: the largest share of
bad signings found among designs with single elements (design.py, design2.py), with the design.

m <= 33: every odd prime up to m; starting designs (staircases, the shared family, random ones) improved by moving
         one element of one set at a time, keeping every move that does not lower the exact count.
35 <= m <= 109: primes up to 31 only; staircases, improved in the same way for m <= 61 (fewer moves).
m >= 199: the ten primes up to 31 with pairwise disjoint sets (148 single elements), counted with design.counts.
Every number is an exact count by the rule of design.py.  Nothing here says that a value is the largest possible,
not even among designs."""
import sys, json, random, time
from fractions import Fraction as Fr
from design import counts, share, D_unshared, multiset
from design2 import primes_upto, bad_count, seed_design, families, describe
def climb(m, P, d, steps, rng):
    cur = bad_count(d, m, maxsize=9)
    for step in range(steps):
        p = rng.choice(P)
        out = rng.choice(sorted(d[p])); cand = [e for e in range(m) if e not in d[p]]
        if not cand: continue
        inn = rng.choice(cand); d2 = dict(d); d2[p] = (d[p] - {out}) | {inn}
        try: c2 = bad_count(d2, m, maxsize=9)
        except AssertionError: continue
        if c2 >= cur: d, cur = d2, c2
    return cur, d
def best_for(m, rng):
    if m <= 33: P = primes_upto(m); kinds = [('stair', k) for k in range(2, 8)] + [('core', k) for k in range(2, 8)] + [('shared',)] + [('random',)] * 6; steps = 800
    elif m <= 61: P = [p for p in primes_upto(m) if p <= 31]; kinds = [('stair', k) for k in range(3, 8)]; steps = 120
    else: P = [p for p in primes_upto(m) if p <= 31]; kinds = [('stair', k) for k in range(4, 8)]; steps = 0
    best = None
    for kind in kinds:
        d = seed_design(m, P, kind, rng)
        if d is None: continue
        try: c, d = climb(m, P, d, steps, rng)
        except AssertionError: continue
        if best is None or c > best[0]: best = (c, d, kind)
    return best, P
if __name__ == '__main__':
    grid = [int(x) for x in sys.argv[1].split(',')]; out = sys.argv[2]; rng = random.Random(20261129)
    res = []
    for m in grid:
        t0 = time.time()
        if m >= 149:
            P = [p for p in primes_upto(31)]
            if 'f10' not in globals():
                d10, s10 = D_unshared(P); f10 = counts(d10, s10)
            val = share(f10, s10, m); c = val * 2 ** m; assert c.denominator == 1; c = int(c)
            d, kind = d10, ('unshared',)
        else:
            (c, d, kind), P = best_for(m, rng)
        elems = max(max(v) for v in d.values()) + 1
        B, L = multiset(d, elems)
        row = dict(m=m, bad=str(c), share=str(Fr(c, 2 ** m)), scaled=float(Fr(c, 2 ** m)) * m ** 0.5, primes=P, start=list(kind),
                   sets={str(p): sorted(d[p]) for p in sorted(d)}, modulus=str(L), single_elements=[str(b) for b in B],
                   zeros=m - elems, apart=describe(d))
        res.append(row)
        print('m = %d: %s of 2^%d (scaled %.6f) from %s, %.0f s | %s' % (m, c, m, row['scaled'], kind, time.time() - t0, row['apart'][:150]), flush=True)
        json.dump(res, open(out, 'w'), indent=1)
