"""Role T23: the twenty-one-element text's second table program zq21b.py, copied, with M = 23 for M = 21 (one line changed); its comment follows.
Role T21.  A second program for the numbers of Lemma Z21, written from scratch (it shares no line with zq21.py):
for q = 11, 13, 17, 19 and twenty-one elements, every structure of a level of q (k single elements and r larger
subclasses of the one full group, k + r = q; the elements outside it in classes of at least two) and every way to
put pairwise disjoint sets S_3, S_5, S_7 (2, 4, 6 elements) each into one piece or into none; the value is the
number of signings in the union of the admissible F_q(P; v, e), counted here not by binomial numbers but by
multiplying the generating polynomials of the sums of the pieces (a dict sum -> number of signings)."""
import itertools
M = 23
def sums_poly(nfree):
    """dict s -> number of signings of nfree free elements with sum s"""
    d = {0: 1}
    for _ in range(nfree):
        e = {}
        for s, c in d.items():
            e[s + 1] = e.get(s + 1, 0) + c; e[s - 1] = e.get(s - 1, 0) + c
        d = e
    return d
POLY = {f: sums_poly(f) for f in range(0, M + 1)}
def partitions_ge2(total, count=None):
    """all multisets of integers >= 2 with the given sum (and number of parts), as sorted tuples"""
    out = set()
    def rec(left, least, acc):
        if left == 0:
            if count is None or len(acc) == count: out.add(tuple(acc))
            return
        for part in range(least, left + 1):
            if left - part == 0 or left - part >= part: rec(left - part, part, acc + [part])
    rec(total, 2, [])
    return sorted(out)
def value(q, tsizes, usizes, where):
    """where: dict prime -> index of the piece (T-pieces first) or None; returns (total, by set of primes)"""
    pieces = [(s, True) for s in tsizes] + [(s, False) for s in usizes]
    placed = [p for p in (3, 5, 7) if where[p] is not None]
    res = {}
    for size in (0, 2):
        for P in itertools.combinations(placed, size):
            cnt = 0
            for v in (1, -1):
                for signs in itertools.product((1, -1), repeat=size):
                    prod = 1
                    for idx, (sz, isT) in enumerate(pieces):
                        inside = [(p, e) for p, e in zip(P, signs) if where[p] == idx]
                        free = sz - sum(p - 1 for p, e in inside)
                        need = (v if isT else 0) + sum(e * p for p, e in inside) - sum(e * (p - 1) for p, e in inside)
                        prod *= POLY[free].get(need, 0) if free >= 0 else 0
                    cnt += prod
            res[P] = cnt
    return sum(res.values()), res
for q in (11, 13, 17, 19):
    best = []; nstruct = 0; nplace = 0
    for k in range(1, q + 1):
        r = q - k
        for tsum in range(2 * r, M - k + 1):
            for ts in (partitions_ge2(tsum, r) if r else ([()] if tsum == 0 else [])):
                rest = M - k - tsum
                for us in (partitions_ge2(rest) if rest else [()]):
                    nstruct += 1; sizes = list(ts) + list(us)
                    for w in itertools.product([None] + list(range(len(sizes))), repeat=3):
                        where = dict(zip((3, 5, 7), w))
                        if any(sum(p - 1 for p in (3, 5, 7) if where[p] == i) > sizes[i] for i in range(len(sizes))): continue
                        nplace += 1; tot, res = value(q, ts, us, where)
                        best.append((tot, k, ts, us, tuple(sizes[i] if i is not None else None for i in w), tuple(sorted((P, c) for P, c in res.items() if c))))
    vals = sorted({b[0] for b in best}, reverse=True)
    print('q = %d: structures without an outside class of one element: %d; with placements: %d; the values from the top: %s' % (q, nstruct, nplace, vals[:5]))
    for v in vals[:2]:
        kinds = sorted({(b[1], b[2], b[3], tuple(sorted((p, s) for p, s in zip((3, 5, 7), b[4]) if s is not None)), b[5]) for b in best if b[0] == v})
        for kd in kinds: print('   %d: k = %d single elements, larger subclasses %s, outside classes %s; sets placed (prime, size of its piece): %s; sizes by P: %s' % ((v,) + kd))
