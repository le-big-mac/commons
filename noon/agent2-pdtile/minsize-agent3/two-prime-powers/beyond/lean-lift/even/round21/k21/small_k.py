"""Role K21, after the referee's report.  Remark A' (the referee's item 8): if the full group of 11 has at most
five single elements, every F_11(P; v, e) is empty and Z_11 is empty.
Part 1 (a table): (a) the largest |Z_11| by the number k of single elements, over the structures of zq21.structures
(pairwise disjoint: zq21.table; without "pairwise disjoint": zq21.loose); ASSERTED: 0 for k = 1..5.  (b) the parity
argument of the proof, for EVERY structure with k <= 5 (classes of one element outside the full group allowed:
zq21b.all_structures), every set P inside {3, 5, 7} and every way to put each S_p (p in P) inside one T-piece that has
room for it alone, or inside none: ASSERTED that some T-piece has the wrong parity (its number of elements is not
1 + the number of sets S_p inside it, modulo 2), so that the set F_11(P; v, e) is empty; and that the T-pieces have
at least 3r - 1 elements when every T-piece has the right parity (checked over ALL structures, any k).
Part 2 (exact counts): multisets of twenty-one elements in the setting M whose full group of 11 has 1 to 5 single
elements (every such structure of zq21.structures, at level 1 or 2; also with an outside class of one element);
ASSERTED: no signing is bad at a divisor whose largest prime is 11 with all levels live (the exact Z_11 is empty),
the predicted Z_11 is empty, and the exact set of bad signings equals the predicted set.
usage: small_k.py SEED SECONDS"""
import sys, time, random
from itertools import product, combinations
import numpy as np
import lib21, setm21, zq21, zq21b
# ---- part 1 (a)
tb = {}; lo = zq21.loose(11)
for t in zq21.table(11): tb[t[3]] = max(tb.get(t[3], 0), t[0])
byk_t = {}; byk_l = {}; nst = {}
for s, v in tb.items(): byk_t[s[0]] = max(byk_t.get(s[0], 0), v); nst[s[0]] = nst.get(s[0], 0) + 1
for s, (v, terms) in lo.items(): byk_l[s[0]] = max(byk_l.get(s[0], 0), v)
assert sorted(byk_t) == list(range(1, 12)) and all(byk_t[k] == 0 and byk_l[k] == 0 for k in range(1, 6))
assert [byk_t[k] for k in range(1, 12)] == [0, 0, 0, 0, 0, 486, 540, 684, 816, 994, 544]
print('the largest |Z_11| by the number of single elements 1..11 (structures without an outside class of one element: %s): pairwise disjoint: %s; without "pairwise disjoint" (loose): %s; ASSERTED: 0 for 1 to 5, and the list 0, 0, 0, 0, 0, 486, 540, 684, 816, 994, 544' % ([nst[k] for k in range(1, 12)], [byk_t[k] for k in range(1, 12)], [byk_l[k] for k in range(1, 12)]))
# ---- part 1 (b)
n_struct = 0; n_cases = 0; n_all = 0; least_gap = None
for group, outside in zq21b.all_structures(11):
    k = sum(1 for g in group if g == 1); Ts = [g for g in group if g >= 2]; r = len(Ts); n_all += 1
    for size in range(0, 4):
        for P in combinations((3, 5, 7), size):
            for pl in product([None] + list(range(r)), repeat=len(P)):
                if any(j is not None and p - 1 > Ts[j] for p, j in zip(P, pl)): continue
                nT = [sum(1 for j in pl if j == i) for i in range(r)]
                right = all((Ts[i] - 1 - nT[i]) % 2 == 0 for i in range(r))
                if right:
                    assert sum(Ts) >= 3 * r - 1, (group, outside, P, pl)
                    assert k >= 6, ('a structure with at most five single elements and every parity right', group, outside, P, pl)
                if k <= 5: n_cases += 1
    if k <= 5: n_struct += 1
print('the parity argument: structures of 11 (an outside class of one element allowed): %d, of them with at most five single elements: %d; for these, cases (structure, P, where the sets of P lie): %d, in every one some T-piece has the wrong parity (ASSERTED); over all structures: every parity right only with at least 3r - 1 elements in the T-pieces and at least six single elements (ASSERTED)' % (n_all, n_struct, n_cases))
# ---- part 2
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time()
small = [s for s in zq21.structures(11) if s[0] <= 5]
def is_live(B, p, e):
    for g in lib21.classes(B, p ** (e - 1)).values():
        if len({B[t] % p ** e for t in g}) == p: return True
    return False
N = lib21.nsign(21); n_ms = 0; byk = {}; n_nd = 0; n_u1 = 0; n_div = 0; seen = set()
while time.time() - t0 < SECS:
    k, Ts, Us = rng.choice(small)
    if Us and Us[-1] >= 3 and rng.random() < 0.15: Us = Us[:-1] + (Us[-1] - 1, 1)
    lv = 2 if (Us or rng.random() < 0.3) else 1
    exps = {3: rng.choice([1, 1, 2]), 5: rng.choice([1, 1, 2]), 7: rng.choice([1, 1, 2]), 11: 2 if lv == 2 else rng.choice([1, 1, 2]), 13: rng.choice([0, 1]), 17: rng.choice([0, 1]), 19: rng.choice([0, 1])}
    npc = len(Ts) + len(Us)
    want = tuple(rng.randrange(npc) if rng.random() < 0.7 else None for _ in range(3))
    B, n = setm21.build(rng, exps, disjoint=rng.random() < 0.7, plans={11: (lv, k, Ts, Us, want, False)})
    pr = setm21.predict(B, n); assert pr is not None
    L = pr['live']; assert 11 in L and len(L[11][1]) == k <= 5, (B, n)
    exact = np.zeros(N, bool); z11 = 0; divs = lib21.divisors(n); n_div += len(divs)
    for d in divs:
        ix = lib21.bad_at(B, d)
        if ix.size == 0: continue
        exact[ix] = True; fd = lib21.factor(d)
        if max(fd) == 11 and all(is_live(B, p, e) for p, e in fd.items()): z11 += ix.size
    assert z11 == 0, ('a signing in Z_11 with at most five single elements', B, n)
    assert not pr['Z'][11].any() and (exact == pr['all']).all(), (B, n)
    n_ms += 1; byk[k] = byk.get(k, 0) + 1; n_nd += not pr['disjoint']; n_u1 += any(len(u) == 1 for u in L[11][3])
    seen.add((k, tuple(sorted((len(t) for t in L[11][2]), reverse=True)), tuple(sorted((len(u) for u in L[11][3]), reverse=True))))
print('seed %s, %d s: multisets in the setting M with at most five single elements in the full group of 11: %d (by that number: %s; S_3, S_5, S_7 not pairwise disjoint: %d; with an outside class of one element: %d); divisors gone through: %d; of the %d structures of zq21.structures with at most five single elements %d were met, and %d further structures with an outside class of one element; in every one: the exact Z_11 is empty, the predicted Z_11 is empty, the exact set of bad signings = the predicted set (ASSERTED)' % (sys.argv[1], int(time.time() - t0), n_ms, sorted(byk.items()), n_nd, n_u1, n_div, len(small), len(seen & {(s[0], tuple(s[1]), tuple(s[2])) for s in small}), len(seen - {(s[0], tuple(s[1]), tuple(s[2])) for s in small})))
