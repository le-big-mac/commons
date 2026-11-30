"""Role K21.  Test of Lemma K (K1) to (K4) and of Lemma K' (a), (b), (c) on sub-multisets: random multisets B of
twenty-one elements with the single structure at 3, 5, 7 (random levels; single elements pairwise disjoint or not;
random structures at 11 and 13), random sub-multisets A of 2 to 13 elements.
Lemma K': for every P inside {3, 5, 7} the exact set of the signings of A bad at D(P) (lib21, by slices) against the
set that the lemma predicts (the plan of the nineteen-element text's test_k19.py, read).
Lemma K (added here): for p in {3, 5, 7}, an exponent k from 1 to the exponent of p in the modulus, and a cofactor
d' prime to p (a divisor of the rest of the modulus; 11 and 13 included): the exact set of the signings of A bad at
p^k d' against: k < i_p: a subset of "bad at d'"; k > i_p: empty unless A misses S_p; k = i_p: "bad at d'" if A
misses S_p; if S_p lies in A and A meets T_p: empty unless S_p lies in one class modulo d', and then {one sign e on
S_p and (zeta | A in T_p, -e at b_0) bad at d'}; empty in the remaining cases (A cuts S_p, or A = S_p).
usage: test_k21.py SEED SECONDS"""
import sys, time, random
from itertools import product, combinations
import numpy as np
import lib21, setm21
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time()
def rows(mA, ix):
    """the signings (tuples of signs) with first sign + at the indices ix"""
    return {tuple([1] + [1 - 2 * ((int(i) >> j) & 1) for j in range(mA - 1)]) for i in ix}
def full(S): return S | {tuple(-x for x in s) for s in S}
nB = nA = npairs = nonempty = 0; bykind = {'P empty': 0, 'cut': 0, 'not disjoint': 0, 'formula': 0}
kk = {'K1': 0, 'K2': 0, 'K3 misses': 0, 'K3 inside': 0, 'K3 other': 0}; kne = dict.fromkeys(kk, 0)
while time.time() - t0 < SECS:
    exps = {3: rng.choice([1, 2, 3]), 5: rng.choice([1, 2]), 7: rng.choice([1, 2]), 11: rng.choice([0, 1, 1]), 13: rng.choice([0, 1])}
    B, n = setm21.build(rng, exps, disjoint=rng.random() < 0.6); nB += 1
    ss = {p: setm21.single_structure(B, n, p) for p in (3, 5, 7)}; assert all(s is not None for s in ss.values())
    Sp = {p: ss[p][1] for p in ss}; lev = {p: ss[p][0] for p in ss}
    for _ in range(10):
        size = rng.randint(2, 13); r = rng.random()
        if r < 0.3: idx = rng.sample(range(21), size)
        else:
            core = set()
            for p in (3, 5, 7):
                if rng.random() < 0.6: core |= Sp[p]
            rest = [t for t in range(21) if t not in core]; extra = rng.sample(rest, rng.randint(0, min(len(rest), max(0, 13 - len(core)))))
            idx = list(core) + extra
        if len(idx) < 2 or len(idx) > 14: continue
        idx = sorted(idx); A = [B[t] for t in idx]; pos = {t: j for j, t in enumerate(idx)}; nA += 1; mA = len(A); aset = set(idx)
        # ---- Lemma K'
        for k in range(0, 4):
            for P in combinations((3, 5, 7), k):
                d = 1
                for p in P: d *= p ** lev[p]
                exact = np.zeros(lib21.nsign(mA), bool); exact[lib21.bad_at(A, d)] = True
                Pp = [p for p in P if Sp[p] <= aset]
                pred = np.zeros(lib21.nsign(mA), bool)
                if any((Sp[p] & aset) and not Sp[p] <= aset for p in P): kind = 'cut'
                elif any(Sp[p] & Sp[q] for p in Pp for q in Pp if p < q): kind = 'not disjoint'
                else:
                    kind = 'formula' if Pp else 'P empty'
                    for es in product((1, -1), repeat=len(Pp)):
                        conds = [(sorted(pos[s] for s in Sp[p]), e * (p - 1)) for e, p in zip(es, Pp)] + [(list(range(mA)), sum(e * p for e, p in zip(es, Pp)))]
                        pred[setm21.conj(mA, conds)] = True
                assert (exact == pred).all(), ("Lemma K'", B, n, idx, P)
                npairs += 1; bykind[kind] += 1; nonempty += bool(exact.any())
        # ---- Lemma K
        for p in (3, 5, 7):
            rest = n // p ** exps[p]; dps = lib21.divisors(rest)
            for dp in rng.sample(dps, min(len(dps), 6)):
                badp = full(rows(mA, lib21.bad_at(A, dp)))
                for k in range(1, exps[p] + 1):
                    ex = full(rows(mA, lib21.bad_at(A, p ** k * dp)))
                    if k < lev[p]:
                        assert ex <= badp, ('(K1)', B, n, idx, p, k, dp); key = 'K1'
                    elif k > lev[p]:
                        assert not ex or not (Sp[p] & aset), ('(K2)', B, n, idx, p, k, dp); key = 'K2'
                    elif not (Sp[p] & aset):
                        assert ex == badp, ('(K3), (K4): A misses S_p', B, n, idx, p, dp); key = 'K3 misses'
                    elif Sp[p] <= aset and (aset - Sp[p]):
                        key = 'K3 inside'; pred = set()
                        if len({B[s] % dp for s in Sp[p]}) == 1:
                            b0 = sorted(Sp[p])[0]; inT = sorted(aset - Sp[p])
                            A2 = [B[b0]] + [B[t] for t in inT]
                            for z2 in full(rows(len(A2), lib21.bad_at(A2, dp))):
                                e = -z2[0]; z = [0] * mA
                                for s in Sp[p]: z[pos[s]] = e
                                for t, x in zip(inT, z2[1:]): z[pos[t]] = x
                                pred.add(tuple(z))
                        assert ex == pred, ('(K3), (K4): S_p inside A', B, n, idx, p, dp)
                    else:
                        assert not ex, ('(K3): A cuts S_p or A = S_p', B, n, idx, p, dp); key = 'K3 other'
                    kk[key] += 1; kne[key] += bool(ex)
print("seed %s, %d s: multisets B of twenty-one elements: %d; sub-multisets A: %d.  Lemma K': pairs (A, P): %d, the exact set = the predicted set in every one (ASSERTED); nonempty sets: %d; by kind of prediction: %s" % (sys.argv[1], int(time.time() - t0), nB, nA, npairs, nonempty, bykind))
print('   Lemma K: cases (A, p, k, cofactor) by clause, each ASSERTED: %s; of them with a nonempty exact set: %s' % (kk, kne))
