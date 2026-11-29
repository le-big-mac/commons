# The lists of structures in the proof of Lemma N12, made by program (twelve elements), and for comparison the
# lists in the proof of N1's Lemma N (ten elements).   usage: ra_struct.py m
import sys, itertools
from math import comb
m = int(sys.argv[1])

def partitions(n, maxpart=None, k=None):
    """partitions of n (weakly decreasing tuples), parts <= maxpart, exactly k parts if k is given"""
    if maxpart is None:
        maxpart = n
    if k == 0:
        if n == 0:
            yield ()
        return
    if n == 0:
        if k is None:
            yield ()
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p, None if k is None else k - 1):
            yield (p,) + rest

# ---- A. Largest prime 5: a signing is bad at 5^i iff every group at level i has five equal sums of signs ((F1), x = 1).
# All structures of a level: a multiset of groups, each a list of at most five subclass sizes; at least one group full.
# The number of signings with every group flat and the signs not adding up to 0 is computed exactly.
def group_shapes(s):
    return [p for p in partitions(s) if len(p) <= 5]

def group_counts(shape):
    """dict: common sum -> number of signings of the group with five equal sums"""
    sizes = list(shape) + [0] * (5 - len(shape))
    out = {}
    for s in range(-max(sizes), max(sizes) + 1):
        c = 1
        for r in sizes:
            if (r + s) % 2 or abs(s) > r:
                c = 0
                break
            c *= comb(r, (r + s) // 2)
        if c:
            out[s] = c
    return out

def structures(total):
    """multisets of group shapes with sizes adding up to total"""
    def rec(sizes):
        if not sizes:
            yield ()
            return
        for sh in group_shapes(sizes[0]):
            for rest in rec(sizes[1:]):
                yield (sh,) + rest
    seen = set()
    for gs in partitions(total):
        for st in rec(gs):
            key = tuple(sorted(st, reverse=True))
            if key not in seen:
                seen.add(key)
                yield key

print('A. largest prime 5, %d elements: structures of a level with at least one full group and a signing outside F_0 that is bad at 5^i' % m)
nstruct = 0
nlive = 0
found = []
for st in structures(m):
    nstruct += 1
    if not any(len(g) == 5 for g in st):
        continue
    nlive += 1
    # distribution of the total
    dist = {0: 1}
    for g in st:
        gc = group_counts(g)
        new = {}
        for t, c in dist.items():
            for s, c2 in gc.items():
                # for a group that is not full only s = 0 occurs (a subclass of size 0 has sum 0)
                assert len(g) == 5 or s == 0
                t2 = t + 5 * s
                new[t2] = new.get(t2, 0) + c * c2
        dist = new
    outside = sum(c for t, c in dist.items() if t != 0)
    if outside:
        found.append((outside, st))
print('   structures of %d elements: %d ; with a full group: %d ; with a signing outside F_0 bad at this level: %d' % (m, nstruct, nlive, len(found)))
for c, st in sorted(found, reverse=True):
    full = [g for g in st if len(g) == 5]
    rest = [g for g in st if len(g) < 5]
    print('   %3d signings: full groups %r ; groups that are not full %r' % (c, full, rest))

# ---- B. Largest prime q = 7 or 11: one full group G (two need 2q > m elements); the rules of the proof:
#  (r1) all single elements of G have one sign v;  (r2) a subclass of two beside a single element: impossible (8.3);
#  (r3) outside G all slices are 0: an outside subclass of one or of three elements is impossible ((G), (8.3));
#  (r4) if G has no single element the proof says nothing (cannot happen for 2q > m).
for q in (7, 11, 13):
    print('B. largest prime %d, %d elements: size lists of the full group, elements outside, and the partitions of the outside elements into subclasses that the rules leave' % (q, m))
    if q > m:
        print('   no full group possible')
        continue
    for s in range(q, m + 1):
        for sizes in partitions(s, k=q):
            R = m - s
            if 1 not in sizes:
                print('   %r ; %d  NO SINGLE ELEMENT: not covered by the rules' % (sizes, R))
                continue
            if 2 in sizes:
                print('   %r ; %d  dead: a subclass of two beside a single element' % (sizes, R))
                continue
            outs = [p for p in partitions(R)] if R else [()]
            alive = [p for p in outs if not any(x in (1, 3) for x in p)]
            if not alive:
                print('   %r ; %d  dead: every placing of the %d outside elements has a subclass of one or three' % (sizes, R, R))
            else:
                print('   %r ; %d  ALIVE with outside subclasses %r' % (sizes, R, alive))
