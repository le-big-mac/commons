"""R1066: Lemma III1066 on EVERY triple of multisets X (ten elements), Y, Z (six each) of Z_(3^D), D = 3 or 4.
On a power of 3 a signing is bad at 3^v exactly if, in every class modulo 3^(v-1), the three sums over its subclasses
modulo 3^v are equal ((F1) for the prime 3 with x = 1); so the sets of bad signings depend only on the tree of the
multiset (which elements are congruent modulo which power), and every multiset of Z_(3^D) is, up to that, a rooted
tree of depth D with at most three children at a node and multiplicities at the leaves.  For each tree the program
forms the sets Bad_v (v = 1..D) by that rule (its own code; not the counter exactn.py), and for each non-empty set S
of levels the numbers a_S = |intersection of Bad_v, v in S| and a0_S (those of sum 0).  With e = 1 the triples of
the lemma are those bad at one common 3^v and not all three of sum 0:
   T = sum over S of (-1)^(|S|+1) (a_S b_S c_S - a0_S b0_S c0_S).
Prints the number of trees, of different count vectors, the largest T, and the largest T by the 3-split of X;
ASSERTS T <= 16992 for every triple.   usage: exh81.py D"""
import sys, itertools, time
import numpy as np
D = int(sys.argv[1]); t0 = time.time()
def trees(depth, m, memo={}):
    """canonical trees with m elements: depth 0: the integer m; else a sorted tuple of 1 to 3 subtrees"""
    if (depth, m) in memo: return memo[(depth, m)]
    if depth == 0: out = [m]
    else:
        out = set()
        for k in (1, 2, 3):
            for parts in itertools.combinations_with_replacement(range(1, m + 1), k):
                if sum(parts) != m: continue
                for ch in itertools.product(*[trees(depth - 1, p) for p in parts]):
                    out.add(tuple(sorted(ch, key=repr)))
        out = sorted(out, key=repr)
    memo[(depth, m)] = out; return out
def residues(tree, depth, base=0, step=1):
    if depth == 0: return [base] * tree
    out = []
    for k, ch in enumerate(tree): out += residues(ch, depth - 1, base + k * step, step * 3)
    return out
SUBS = [S for r in range(1, D + 1) for S in itertools.combinations(range(1, D + 1), r)]
SGN = np.array([(-1) ** (len(S) + 1) for S in SUBS], dtype=np.int64)
def vector(B):
    m = len(B); ar = np.arange(1 << m)
    signs = (1 - 2 * ((ar[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int16)
    s0 = signs.sum(axis=1) == 0
    bad = {}
    for v in range(1, D + 1):
        oh = np.zeros((m, 3 ** v), dtype=np.int16)
        for i, b in enumerate(B): oh[i, b % 3 ** v] = 1
        S = (signs @ oh).reshape(1 << m, 3, 3 ** (v - 1))
        bad[v] = ((S[:, 0, :] == S[:, 1, :]) & (S[:, 1, :] == S[:, 2, :])).all(axis=1)
    a = []; a0 = []
    for Sub in SUBS:
        x = bad[Sub[0]].copy()
        for v in Sub[1:]: x &= bad[v]
        a.append(int(x.sum())); a0.append(int((x & s0).sum()))
    sp = None
    for v in range(1, D + 1):
        cl = {}
        for b in B: cl[b % 3 ** v] = cl.get(b % 3 ** v, 0) + 1
        if len(cl) > 1: sp = tuple(sorted(cl.values(), reverse=True)); break
    return tuple(a), tuple(a0), sp or (m,)
vx = {}
TX = trees(D, 10)
for t in TX:
    a, a0, sp = vector(residues(t, D))
    vx.setdefault((a, a0), [set(), t])[0].add(sp)      # after the first referee's change 3: a count vector is filed under EVERY 3-split that has it
vy = {}
TY = trees(D, 6)
for t in TY:
    a, a0, sp = vector(residues(t, D)); vy.setdefault((a, a0), (sp, t))
print('Z_%d: %d trees of ten elements with %d different count vectors; %d trees of six elements with %d different count vectors (%.0f s)' % (3 ** D, len(TX), len(vx), len(TY), len(vy), time.time() - t0), flush=True)
KY = list(vy); BA = np.array([k[0] for k in KY], dtype=np.int64); B0 = np.array([k[1] for k in KY], dtype=np.int64)
# pair tables over (Y, Z): P[S] = b_S c_S, P0[S] = b0_S c0_S
P = BA[:, None, :] * BA[None, :, :]; P0 = B0[:, None, :] * B0[None, :, :]
best = 0; bysplit = {}; arg = None; n = 0
for (a, a0), (sps, t) in vx.items():
    T = (P * (np.array(a, dtype=np.int64) * SGN)[None, None, :]).sum(axis=2) - (P0 * (np.array(a0, dtype=np.int64) * SGN)[None, None, :]).sum(axis=2)
    mx = int(T.max()); n += T.size
    assert mx <= 16992, (t, mx)
    for sp in sps:
        if mx > bysplit.get(sp, -1): bysplit[sp] = mx
    if mx > best:
        best = mx; iy, iz = np.unravel_index(int(T.argmax()), T.shape); arg = (residues(t, D), residues(vy[KY[iy]][1], D), residues(vy[KY[iz]][1], D))
print('%d triples of count vectors; ASSERTED for every one: T <= 16992; the largest T is %d, at X %s, Y %s, Z %s' % (n, best, arg[0], arg[1], arg[2]))
print('largest T by the 3-split of X (a count vector filed under every 3-split that has it): ' + '; '.join('%s: %d' % kv for kv in sorted(bysplit.items(), key=lambda kv: -kv[1])))
print('%.0f s' % (time.time() - t0))
