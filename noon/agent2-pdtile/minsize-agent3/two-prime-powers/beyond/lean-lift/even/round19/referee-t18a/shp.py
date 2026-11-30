# The hand enumeration of Lemma N18 (b), case k > i, as a statement about one class c of six, eight or ten elements:
# if a signing of c is bad at 5^k*e'' with k a live level of 5 for c and e'' > 1 prime to 15, then c has ten elements and its
# level k is two full groups (1^5) (five equal signs in each), one full group (2^5) (five equal pair sums) or one full group
# (6,1,1,1,1) (one sign on the four single elements, the other on the six).
# EXHAUSTIVE for e'' = 7 (and 11 for six and eight elements): every assignment of residues modulo e'' up to renaming the residues.
# Exact counts from the definition (rc.py).   Usage: shp.py SECONDS
import sys, time, itertools, random
import numpy as np
from rc import bad_at, signs

def parts_atmost(total, k, largest=None):
    if largest is None: largest = total
    if total == 0: yield (); return
    if k == 0: return
    for first in range(min(largest, total), 0, -1):
        for rest in parts_atmost(total-first, k-1, first): yield (first,)+rest

def trees2(m):
    sub = {r: list(parts_atmost(r, 5)) for r in range(1, m+1)}
    for top in parts_atmost(m, 5):
        groups = [(r, len(list(g))) for r, g in itertools.groupby(top)]
        choices = [list(itertools.combinations_with_replacement(sub[r], c)) for r, c in groups]
        for ch in itertools.product(*choices): yield tuple(sp for c in ch for sp in c)

def rgs(r, q):
    # all assignments of residues to r elements up to renaming: restricted growth strings with at most q values
    def rec(pre, mx):
        if len(pre) == r: yield pre; return
        for v in range(min(mx+1, q-1)+1): yield from rec(pre+(v,), max(mx, v))
    yield from rec((0,), 0)

limit = float(sys.argv[1]); t0 = time.time()
CRT = {q: {(a, b): next(x for x in range(25*q) if x % 25 == a and x % q == b) for a in range(25) for b in range(q)} for q in (7, 11)}
# Part 1: six and eight elements
for r in (6, 8):
    for q in (7, 11):
        nt = 0; nm = 0
        for tree in trees2(r):
            live = [k for k in (1, 2) if (k == 1 and len(tree) == 5) or (k == 2 and any(len(sp) == 5 for sp in tree))]
            if not live: continue
            nt += 1
            r25 = [a+5*b for a, sp in enumerate(tree) for b, cnt in enumerate(sp) for _ in range(cnt)]
            for pat in rgs(r, q):
                B = [CRT[q][(x, y)] for x, y in zip(r25, pat)]
                for k in live:
                    assert not bad_at(B, 5**k*q).any(), (r, q, tree, pat, k)
                nm += 1
        print('%d elements, e\'\' = %d: %d 5-trees of two levels with a live level, %d multisets (every residue pattern modulo %d): no signing bad at 5^k*%d for a live level k (asserted)' % (r, q, nt, nm, q, q))
print('seconds so far', round(time.time()-t0)); sys.stdout.flush()
# Part 2: ten elements, one full group at level 1 of 5, every residue pattern modulo 7 (Z_35)
S, zero = signs(10)
C35 = {(a, b): next(x for x in range(35) if x % 5 == a and x % 7 == b) for a in range(5) for b in range(7)}
pats = list(rgs(10, 7)); print('residue patterns modulo 7 for ten elements:', len(pats))
for struct in [p for p in parts_atmost(10, 5) if len(p) == 5]:
    r5 = [a for a, cnt in enumerate(struct) for _ in range(cnt)]
    withs = 0; nsign = {}
    for pat in pats:
        B = [C35[(x, y)] for x, y in zip(r5, pat)]
        bd = bad_at(B, 35)
        if bd.any():
            withs += 1
            assert struct in ((6, 1, 1, 1, 1), (2, 2, 2, 2, 2)), (struct, pat)
            rows = S[bd]
            if struct == (6, 1, 1, 1, 1):
                assert (np.abs(rows[:, :6].sum(axis=1)) == 6).all() and (np.abs(rows[:, 6:].sum(axis=1)) == 4).all() and (rows[:, 0] != rows[:, 6]).all(), (struct, pat)
            else:
                ps = np.stack([rows[:, 2*j]+rows[:, 2*j+1] for j in range(5)], axis=1)
                assert (ps == ps[:, :1]).all(), (struct, pat)
            k = 2*int(bd.sum()); nsign[k] = nsign.get(k, 0)+1
    print('ten elements as one full group', struct, ': residue patterns with a signing bad at 35:', withs, 'of', len(pats), '; numbers of such signings:', sorted(nsign.items()))
    sys.stdout.flush()
print('seconds so far', round(time.time()-t0)); sys.stdout.flush()
# Part 3: ten elements, level 1 not full, level 2 live: all trees, random residue patterns modulo 7 (Z_175) until the time is over
rng = random.Random(7)
T = [t for t in trees2(10) if 1 < len(t) < 5 and any(len(sp) == 5 for sp in t)]
ok_shapes = {}
n3 = 0; found = {}
while time.time()-t0 < limit:
    tree = rng.choice(T)
    r25 = [a+5*b for a, sp in enumerate(tree) for b, cnt in enumerate(sp) for _ in range(cnt)]
    grp = [a for a, sp in enumerate(tree) for b, cnt in enumerate(sp) for _ in range(cnt)]
    c = rng.random()
    if c < 0.4: pat = [rng.randrange(7) for _ in range(10)]
    elif c < 0.7: pat = [rng.choice([0, 0, 0, 1, 2]) for _ in range(10)]
    else:
        # constant on the classes modulo 5, or on the subclasses
        key = grp if rng.random() < 0.5 else r25
        m = {}; pat = [m.setdefault(x, rng.randrange(7)) for x in key]
    B = [CRT[7][(x, y)] for x, y in zip(r25, pat)]
    bd = bad_at(B, 175); n3 += 1
    if bd.any():
        # the full groups at level 2 must be: exactly two groups (1^5) and nothing else
        assert sorted(tree) == [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1)], (tree, pat)
        rows = S[bd]
        assert (np.abs(rows[:, :5].sum(axis=1)) == 5).all() and (np.abs(rows[:, 5:].sum(axis=1)) == 5).all(), (tree, pat)
        found[tree] = found.get(tree, 0)+1
print('ten elements, more than one class modulo 5, level 1 not full, level 2 live: %d trees; %d random residue patterns modulo 7 in all; a signing bad at 175 only for two groups (1^5), five equal signs in each (asserted); met: %s' % (len(T), n3, found))
print('seconds', round(time.time()-t0))
