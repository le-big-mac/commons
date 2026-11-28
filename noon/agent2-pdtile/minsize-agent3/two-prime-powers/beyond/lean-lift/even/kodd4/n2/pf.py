# (PF): for a set F of odd primes and a graph G on F, signs constant on the components of G and
# uniform otherwise:  sum over the 2^c sign vectors of #{different sums over odd edgeless T}  <=  2^(c-1) * #subsetsums(F).
# usage: pf.py n pmax [mode]   (all graphs on all n-subsets of the odd primes up to pmax)
import sys
from itertools import combinations
from nlib import comps_of, popcount

def primes_upto(m):
    return [p for p in range(3, m + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]

def run(n, pmax):
    P = primes_upto(pmax)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    odd_masks = [m for m in range(1, 1 << n) if popcount(m) % 2 == 1]
    # per graph: adjacency, components, edgeless odd sets (independent of the primes)
    graphs = []
    for g in range(1 << len(pairs)):
        adj = [0] * n
        for k, (i, j) in enumerate(pairs):
            if g >> k & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
        comps = comps_of((1 << n) - 1, adj, n)
        ind = []
        for m in odd_masks:
            ok = True
            mm = m
            while mm:
                v = (mm & -mm).bit_length() - 1
                mm &= mm - 1
                if adj[v] & m:
                    ok = False
                    break
            if ok:
                ind.append(m)
        has_odd = any(popcount(c) % 2 == 1 for c in comps)
        graphs.append((g, comps, ind, has_odd))
    tot = fails = eq = 0
    tot_even = fails_even = eq_even = 0
    worst = None       # smallest slack/2^(c-1)/#S among all-even graphs with an edge
    for F in combinations(P, n):
        psum = [0] * (1 << n)
        for m in range(1, 1 << n):
            low = (m & -m).bit_length() - 1
            psum[m] = psum[m & (m - 1)] + F[low]
        nS = len(set(psum))
        for g, comps, ind, has_odd in graphs:
            c = len(comps)
            parts = [[psum[m & comp] for comp in comps] for m in ind]
            lhs = 0
            for em in range(1 << (c - 1)):      # sign of the last component fixed (+): global flip symmetry
                sg = [1 if em >> j & 1 else -1 for j in range(c - 1)] + [1]
                lhs += len({sum(s * x for s, x in zip(sg, pt)) for pt in parts})
            lhs *= 2
            rhs = (1 << (c - 1)) * nS
            tot += 1
            if lhs > rhs:
                fails += 1
                if fails <= 5:
                    print("FAIL", F, bin(g), lhs, rhs)
            elif lhs == rhs:
                eq += 1
            if not has_odd:
                tot_even += 1
                if lhs > rhs:
                    fails_even += 1
                elif lhs == rhs:
                    eq_even += 1
                r = (rhs - lhs) / rhs
                if n > 2 and (worst is None or r < worst[0]):
                    worst = (r, F, [tuple(F[i] for i in range(n) if cmp >> i & 1) for cmp in comps], bin(g), lhs, rhs)
    print(f"n={n} primes<= {pmax}: sets {len(list(combinations(P, n)))}, graphs per set {len(graphs)}, cases {tot}, failures {fails}, equalities {eq}")
    print(f"   all components even: cases {tot_even}, failures {fails_even}, equalities {eq_even}, smallest relative slack {worst}")

if __name__ == "__main__":
    run(int(sys.argv[1]), int(sys.argv[2]))
