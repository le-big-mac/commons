"""Role T19.  Test of Lemma K' (a), (b), (c) on sub-multisets: random multisets B of nineteen elements with the single
structure at 3, 5, 7 (random levels; single elements pairwise disjoint or not), random sub-multisets A of 2 to 19
elements; for every P inside {3, 5, 7} the exact set of the signings of A bad at D(P) (lib19, by slices) against the
set that the lemma predicts: with P' = {p in P : S_p inside A}, empty if A meets some S_p (p in P) without containing
it or if the S_p (p in P') are not pairwise disjoint; otherwise {zeta = e_p on S_p, sum = sum e_p p}.
usage: test_k19.py SEED SECONDS"""
import sys, time, random
from itertools import product, combinations
import numpy as np
import lib19, setm19
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time()
nB = 0; nA = 0; npairs = 0; nonempty = 0; bykind = {'P empty': 0, 'cut': 0, 'not disjoint': 0, 'formula': 0}
while time.time() - t0 < SECS:
    exps = {3: rng.choice([1, 2, 3]), 5: rng.choice([1, 2]), 7: rng.choice([1, 2]), 11: rng.choice([0, 1])}
    B, n = setm19.build(rng, exps, disjoint=rng.random() < 0.6); nB += 1
    Sp = {p: setm19.single_structure(B, n, p) for p in (3, 5, 7)}; assert all(s is not None for s in Sp.values())
    lev = {p: setm19.first_split(B, n, p)[0] for p in (3, 5, 7)}
    for _ in range(12):
        size = rng.randint(2, 19)
        r = rng.random()
        if r < 0.4: idx = rng.sample(range(19), size)
        else:
            core = set()
            for p in (3, 5, 7):
                if rng.random() < 0.6: core |= Sp[p]
            rest = [t for t in range(19) if t not in core]; extra = rng.sample(rest, rng.randint(0, len(rest)))
            idx = list(core) + extra
        if len(idx) < 2: continue
        idx = sorted(idx); A = [B[t] for t in idx]; pos = {t: j for j, t in enumerate(idx)}; nA += 1
        SG = lib19.signs(len(A)); tot = SG.sum(axis=1)
        for k in range(0, 4):
            for P in combinations((3, 5, 7), k):
                d = 1
                for p in P: d *= p ** lev[p]
                exact = np.zeros(SG.shape[0], bool); exact[lib19.bad_at(A, d, SG)] = True
                Pp = [p for p in P if Sp[p] <= set(idx)]
                pred = np.zeros(SG.shape[0], bool)
                if any((Sp[p] & set(idx)) and not Sp[p] <= set(idx) for p in P): kind = 'cut'
                elif any(Sp[p] & Sp[q] for p in Pp for q in Pp if p < q): kind = 'not disjoint'
                else:
                    kind = 'formula' if Pp else 'P empty'
                    for es in product((1, -1), repeat=len(Pp)):
                        ok = tot == sum(e * p for e, p in zip(es, Pp))
                        for e, p in zip(es, Pp):
                            for s in Sp[p]: ok &= SG[:, pos[s]] == e
                        pred |= ok
                assert (exact == pred).all(), ("Lemma K'", B, n, idx, P)
                npairs += 1; bykind[kind] += 1; nonempty += bool(exact.any())
print('seed %s, %d s: multisets B: %d; sub-multisets A: %d; pairs (A, P): %d, the exact set = the predicted set in every one; nonempty sets: %d; by kind of prediction: %s' % (sys.argv[1], int(time.time() - t0), nB, nA, npairs, nonempty, bykind))
