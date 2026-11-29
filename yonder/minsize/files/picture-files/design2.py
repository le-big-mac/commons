"""agent3, 29 November 2026.  A second counter for designs with single elements, for any set system, and a search.

Design on m elements: for each prime p of the design a set A_p of p - 1 of the m elements (p - 1 <= m - 1).  Rule
(see design.py, where it is checked against two exact counters): a signing is bad iff the signs add up to 0 or, for
some nonempty family F of primes with pairwise disjoint sets, each A_p (p in F) has one sign v_p and all signs add
up to t = sum of p * v_p.  Signings with different totals are different, so the count is a sum over t; for one t,
inclusion and exclusion over the few (F, v) with that total."""
import sys, random
from math import comb
from itertools import combinations, product
from fractions import Fraction as Fr
LIMIT = 3000000
def primes_upto(n): return [p for p in range(3, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
def families(design, m, maxsize=5):
    P = sorted(design); out = []
    def grow(F, used, start):
        for idx in range(start, len(P)):
            p = P[idx]
            if design[p] & used: continue
            F2 = F + [p]; u2 = used | design[p]
            if len(u2) > m: continue
            out.append(F2)
            if len(F2) < maxsize: grow(F2, u2, idx + 1)
    grow([], frozenset(), 0)
    return out
def bad_count(design, m, maxsize=5):
    by_t = {}
    for F in families(design, m, maxsize):
        if (len(F) - m) % 2: continue
        for v in product((1, -1), repeat=len(F)):
            if v[0] < 0: continue                      # by symmetry: count t and -t once (t is never 0 below unless noted)
            t = sum(p * s for p, s in zip(F, v))
            cons = {}
            for p, s in zip(F, v):
                for e in design[p]: cons[e] = s
            by_t.setdefault(t, []).append(cons)
    total = 0
    if m % 2 == 0: total += comb(m, m // 2)
    # collect constraints per signed total properly: mirror every constraint set
    full = {}
    for t, C in by_t.items():
        for cons in C:
            full.setdefault(t, []).append(cons)
            full.setdefault(-t, []).append({e: -s for e, s in cons.items()})
    for t, C in full.items():
        if t <= 0: continue                           # t and -t have the same count
        # remove duplicate constraint sets
        uniq = []; seen = set()
        for cons in C:
            key = tuple(sorted(cons.items()))
            if key not in seen: seen.add(key); uniq.append(cons)
        n = len(uniq); cnt = 0
        # inclusion and exclusion over the subsets of these constraint sets, by a depth-first walk that drops a
        # subset as soon as two of its members ask opposite signs of one element
        items = [sorted(c.items()) for c in uniq]
        stack = [(0, {}, 0, 0)]                      # next index, merged signs, their sum, number of members
        nodes = 0
        while stack:
            i, merged, msum, size = stack.pop()
            if i == n:
                if size:
                    k = m - len(merged); need = t - msum
                    if abs(need) <= k and (k + need) % 2 == 0:
                        cnt += (1 if size % 2 else -1) * comb(k, (k + need) // 2)
                continue
            nodes += 1
            if nodes > LIMIT: raise AssertionError('too many consistent subsets for one total')
            stack.append((i + 1, merged, msum, size))
            m2 = None; ok = True; add = 0
            for e, sg in items[i]:
                cur = merged.get(e)
                if cur is None:
                    if m2 is None: m2 = dict(merged)
                    m2[e] = sg; add += sg
                elif cur != sg: ok = False; break
            if ok: stack.append((i + 1, m2 if m2 is not None else merged, msum + add, size + 1))
        total += 2 * cnt
    return total
def describe(design):
    P = sorted(design); edges = [(p, q) for p, q in combinations(P, 2) if not (design[p] & design[q])]
    tri = [F for F in families(design, 10 ** 9, 3) if len(F) == 3]
    return 'apart: ' + ' '.join('%d-%d' % e for e in edges) + ' | triples: ' + ' '.join('(%s)' % ','.join(map(str, F)) for F in tri)
def seed_design(m, P, kind, rng):
    d = {}
    if kind[0] == 'core':      # the first k primes pairwise apart; the others nested, apart from 3 and 5 where they fit
        k = kind[1]; c = 0
        for p in P[:k]: d[p] = frozenset(range(c, c + p - 1)); c += p - 1
        if c > m - 1: return None
        for p in P[k:]:
            d[p] = frozenset(range(6, 6 + p - 1)) if 6 + p - 1 <= m else frozenset(range(m - p + 1, m))
    elif kind[0] == 'stair':   # the first k primes pairwise apart from the left; every other prime at the right end
        k = kind[1]; c = 0
        for p in P[:k]: d[p] = frozenset(range(c, c + p - 1)); c += p - 1
        if c > m - 1: return None
        for p in P[k:]: d[p] = frozenset(range(m - p + 1, m))
    elif kind[0] == 'shared':
        for p in P: d[p] = frozenset(range(p - 1))
    else:
        for p in P: d[p] = frozenset(rng.sample(range(m), p - 1))
    return d
def search(m, seeds, steps, rng, primes=None, quiet=False):
    P = primes or primes_upto(m); best = (-1, None)
    kinds = [('core', k) for k in range(2, 8)] + [('stair', k) for k in range(2, 8)] + [('shared',)] + [('random',)] * seeds
    for kind in kinds:
        d = seed_design(m, P, kind, rng)
        if d is None: continue
        try: cur = bad_count(d, m)
        except AssertionError: continue
        start = cur
        for step in range(steps):
            p = rng.choice(P)
            if p - 1 >= m - 1 and rng.random() < 0.7: continue
            out = rng.choice(sorted(d[p])); cand = [e for e in range(m) if e not in d[p]]
            if not cand: continue
            inn = rng.choice(cand); d2 = dict(d); d2[p] = (d[p] - {out}) | {inn}
            try: c2 = bad_count(d2, m)
            except AssertionError: continue
            if c2 >= cur: d, cur = d2, c2
        if cur > best[0]: best = (cur, d, kind)
        if not quiet: print('  m = %d seed %s: start %d end %d' % (m, kind, start, cur), flush=True)
    return best
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'check':
        # the second counter against the first (design.counts with share) on the designs of design.py and random ones
        from design import counts, share, D_shared, D_unshared
        rng = random.Random(5); bad = 0; n = 0
        for trial in range(300):
            m = rng.choice((9, 10, 11, 12, 13, 14, 15, 17)); P = [p for p in primes_upto(m) if rng.random() < 0.8] or [3]
            if rng.random() < 0.5: P = [p for p in P if p <= 11]
            d = {p: frozenset(rng.sample(range(m - 1), p - 1)) for p in P if p - 1 <= m - 1}
            s = m - 1; f = counts(d, s); a = share(f, s, m) * 2 ** m; b = bad_count(d, m); n += 1
            if a != b: bad += 1; print('DIFFERENT', m, d, a, b)
        print('random designs compared:', n, 'different:', bad)
    else:
        rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
        for m in map(int, sys.argv[2].split(',')):
            c, d, kind = search(m, seeds=int(sys.argv[4]) if len(sys.argv) > 4 else 6, steps=int(sys.argv[5]) if len(sys.argv) > 5 else 400, rng=rng)
            print('m = %d best %d of 2^%d = %s' % (m, c, m, Fr(c, 2 ** m)), '| from seed', kind, '|', describe(d), flush=True)
            print('   sets:', {p: sorted(d[p]) for p in sorted(d)}, flush=True)
