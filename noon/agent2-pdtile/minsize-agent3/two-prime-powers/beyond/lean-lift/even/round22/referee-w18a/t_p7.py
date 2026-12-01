"""Proposition 7 (b): |M*| for the three triples of vectors, two ways; (d), (f): the enumerations, from the proof's sentences."""
import itertools, math
import numpy as np
import rf

# ---- (b), way 1: from the criterion of the proof (three class slices equal at a root of order 5^i):
# the signing is in M* iff for the pairs (a,c): sigma(K_a n c_t) - sigma(K_c n c_t) is the same for the five t,
# the total sum is not 0 and the three class sums are not all equal.  Only the fifteen numbers enter.
def mstar(vecs):
    # for each class, the list of (tuple of five sums, number of signings)
    def table(k):
        out = {}
        opts = [[(2 * j - r, math.comb(r, j)) for j in range(r + 1)] for r in k]
        for combo in itertools.product(*opts):
            key = tuple(c[0] for c in combo)
            w = 1
            for c in combo:
                w *= c[1]
            out[key] = out.get(key, 0) + w
        return out
    T = [table(k) for k in vecs]
    cnt = 0
    for s1, w1 in T[0].items():
        for s2, w2 in T[1].items():
            d12 = {s1[t] - s2[t] for t in range(5)}
            if len(d12) != 1:
                continue
            for s3, w3 in T[2].items():
                d13 = {s1[t] - s3[t] for t in range(5)}
                if len(d13) != 1:
                    continue
                a, b, c = sum(s1), sum(s2), sum(s3)
                if a + b + c == 0 or (a == b == c):
                    continue
                cnt += w1 * w2 * w3
    return cnt

triples = [((2, 1, 1, 1, 1),) * 3, ((3, 0, 1, 1, 1), (1, 2, 1, 1, 1), (1, 2, 1, 1, 1)), ((2, 2, 0, 1, 1), (2, 0, 2, 1, 1), (0, 2, 2, 1, 1))]
for vecs in triples:
    sizes = tuple(sorted((sum(v[t] for v in vecs) for t in range(5)), reverse=True))
    # ---- way 2: the multiset of Z_15 with these numbers, counted from the definition
    C = []
    for c in range(3):
        for t in range(5):
            C += [rf.crt([c, t], [3, 5])] * vecs[c][t]
    r = rf.analyse(C, 15)
    # n_c of the three unions
    j1, classes = rf.split3(C, 15)
    ns = []
    for c in range(3):
        U = [C[k] for cc in range(3) if cc != c for k in classes[cc]]
        idx, sums, _ = rf.nprime(U, 15)
        ns.append(len(idx))
    # every placement of the five residues (permutations) gives the same multiset up to a unit and translation: count a few
    vals = set()
    for perm in itertools.permutations(range(5)):
        C2 = []
        for c in range(3):
            for t in range(5):
                C2 += [rf.crt([c, perm[t]], [3, 5])] * vecs[c][t]
        if perm[0] == 0 and perm[1] in (1, 2):
            vals.add(rf.analyse(C2, 15)['Sp'])
    print('vectors', vecs, 'sizes modulo 5', sizes, ": |M*| by the criterion", mstar(vecs), "; on Z_15 from the definition: |S'| =", r['Sp'], '; s_C =', r['s'], '; n =', ns, '; other placements give', sorted(vals))

# all triples of vectors with every union (4,2,2,2,2) in some order: are there others?
found = set()
perms = set(itertools.permutations((4, 2, 2, 2, 2)))
for P1 in perms:
    for P2 in perms:
        for P3 in perms:
            k1 = [(P2[t] + P3[t] - P1[t]) for t in range(5)]
            k2 = [(P1[t] + P3[t] - P2[t]) for t in range(5)]
            k3 = [(P1[t] + P2[t] - P3[t]) for t in range(5)]
            if all(x >= 0 and x % 2 == 0 for x in k1 + k2 + k3):
                ks = sorted([tuple(x // 2 for x in k) for k in (k1, k2, k3)])
                # canonical under permutations of the five places
                best = min(tuple(sorted(tuple(k[p] for p in pp) for k in ks)) for pp in itertools.permutations(range(5)))
                found.add(best)
print('triples of vectors with three unions (4,2,2,2,2), up to the order of classes and places:', len(found))
for f in sorted(found):
    print('   ', f, 'sizes', tuple(sorted((sum(v[t] for v in f) for t in range(5)), reverse=True)), '|M*| =', mstar(f))

# ---- (d): F = q1 r2 + min(q3,r3) + p1 r3 + min(p2,r2) + p2 q3 + min(p1,q1); pairs (p1,p2),(q1,q3),(r2,r3) with sum <= 4
def F(p1, p2, q1, q3, r2, r3):
    return q1 * r2 + min(q3, r3) + p1 * r3 + min(p2, r2) + p2 * q3 + min(p1, q1)
pairs4 = [(a, b) for a in range(5) for b in range(5) if a + b <= 4]
best_all = best_not444 = best_gen = best_special0 = -1
arg_gen = None
best_special = -1
# also with the sizes that Lemma N12 allows: |M_c| in {0,2,3,4}
best_gen_sizes = -1
for (p1, p2) in pairs4:
    for (q1, q3) in pairs4:
        for (r2, r3) in pairs4:
            f = F(p1, p2, q1, q3, r2, r3)
            best_all = max(best_all, f)
            if p1 + p2 == 4 and q1 + q3 == 4 and r2 + r3 == 4:
                continue
            best_not444 = max(best_not444, f)
            special = (q1 == 4 and r2 == 4) or (p1 == 4 and r3 == 4) or (p2 == 4 and q3 == 4)
            if special:
                best_special = max(best_special, f)
                # the third set empty
                if (q1 == 4 and r2 == 4 and p1 + p2 == 0) or (p1 == 4 and r3 == 4 and q1 + q3 == 0) or (p2 == 4 and q3 == 4 and r2 + r3 == 0):
                    best_special0 = max(best_special0, f)
            else:
                if f > best_gen:
                    best_gen, arg_gen = f, (p1, p2, q1, q3, r2, r3)
                if all(s in (0, 2, 3, 4) for s in (p1 + p2, q1 + q3, r2 + r3)):
                    best_gen_sizes = max(best_gen_sizes, f)
print('(d): largest F, no condition:', best_all, '; three sums not all 4:', best_not444, '; and not the special case:', best_gen, 'at', arg_gen,
      '; the same with the sums in {0,2,3,4}:', best_gen_sizes, '; special case:', best_special, '; special case with the third set empty:', best_special0)

# ---- (e): largest q1 r2 + min(q3, r3)
print('(e): largest q1*r2 + min(q3,r3) with sums <= 4:', max(q1 * r2 + min(q3, r3) for (q1, q3) in pairs4 for (r2, r3) in pairs4))

# ---- (f): for each c the largest of the three numbers; pairs with sum <= 3
def term(xa, y, xb, yp):
    return max(xa * xb + min(y, yp), xb * (y >= 1) + xa * (yp >= 1), 2 * (y >= 1 and yp >= 1))
pairs3 = [(a, b) for a in range(4) for b in range(4) if a + b <= 3]
bestG, args = -1, []
for (p1, p2) in pairs3:        # M'_3 in K_1, K_2
    for (q1, q3) in pairs3:    # M'_2 in K_1, K_3
        for (r2, r3) in pairs3:  # M'_1 in K_2, K_3
            # c = 3: a, b = 1, 2: x_a = |M'_2 n K_1| = q1, y = |M'_2 n K_3| = q3, x_b = |M'_1 n K_2| = r2, y' = |M'_1 n K_3| = r3
            g = term(q1, q3, r2, r3)
            # c = 2: a, b = 1, 3: x_a = |M'_3 n K_1| = p1, y = |M'_3 n K_2| = p2, x_b = |M'_1 n K_3| = r3, y' = |M'_1 n K_2| = r2
            g += term(p1, p2, r3, r2)
            # c = 1: a, b = 2, 3: x_a = |M'_3 n K_2| = p2, y = |M'_3 n K_1| = p1, x_b = |M'_2 n K_3| = q3, y' = |M'_2 n K_1| = q1
            g += term(p2, p1, q3, q1)
            if g > bestG:
                bestG, args = g, [(p1, p2, q1, q3, r2, r3)]
            elif g == bestG:
                args.append((p1, p2, q1, q3, r2, r3))
print('(f): largest G:', bestG, 'at', len(args), 'points:', args, '; so 6 + 2G =', 6 + 2 * bestG)
