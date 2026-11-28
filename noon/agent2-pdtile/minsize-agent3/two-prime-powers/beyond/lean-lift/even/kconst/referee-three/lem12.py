"""Referee: Lemma 1 (signing by signing) and Lemma 2 (the recursion) of the text, for an odd prime p, from the definition.
For a decoration D on Z_(p^a), all 2^r signings: E_i(D) and v_(p^i)(D) from Q_D(zeta_i) in the power basis; the same for
the inner decoration D' on Z_(p^(a-1)); "W flat at level i" as Q_W(zeta_i) = 0.
 L1(i):  E_1(D) = {s_1 = ... = s_(p-1)}, and v_p - v_1 = p s_1 on it.
 L1(ii): for i >= 2, E_i(D) = E_(i-1)(D') and W flat at i; there v_(p^i)(D) = v_(p^(i-1))(D') and
         v_(p^i)(D) - v_1(D) = v_(p^(i-1))(D') - v_1(D') + sigma(W);  (F2a): W flat at some level => p | sigma(W).
 L2:     the two inequalities with the true K_same, K_other of D and D' (counted here as numbers of distinct values).
usage: lem12.py p a ex RMAX | lem12.py p a rnd SEED COUNT RMAX"""
import sys, itertools, random
from fractions import Fraction as F
import numpy as np
from kk import pp_vec

p = int(sys.argv[1]); a = int(sys.argv[2]); mode = sys.argv[3]; q = p ** a
V = [None] + [np.stack([pp_vec(p, i, x) for x in range(q)], axis=0) for i in range(1, a + 1)]
_S = {}
def signs(r):
    if r not in _S:
        j = np.arange(1 << r); _S[r] = np.stack([1 - 2 * ((j >> i) & 1) for i in range(r)], axis=1).astype(np.int64) if r else np.zeros((1, 0), dtype=np.int64)
    return _S[r]
BIG = 10 ** 6
def values(S, res, levels):
    """for each level i in levels: (exists, value) of the integer -Q(zeta_i)"""
    out = []
    for i in levels:
        co = S @ V[i][res] if len(res) else np.zeros((S.shape[0], V[i].shape[1]), dtype=np.int64)
        out.append((~np.any(co[:, 1:] != 0, axis=1), -co[:, 0]))
    return out
def counts(v1, vals, r):
    """numbers of distinct values of the parity of r and of the other parity, signing by signing"""
    same = np.ones(len(v1), dtype=np.int64); other = np.zeros(len(v1), dtype=np.int64); seen = [(np.ones(len(v1), dtype=bool), v1)]
    for ok, v in vals:
        new = ok.copy()
        for ok2, v2 in seen: new &= ~(ok2 & (v2 == v))
        par = (v - r) % 2 == 0
        same += new & par; other += new & ~par; seen.append((ok, v))
    return same, other
stat = {'decorations': 0, 'L1 failures': 0, 'L2 failures': 0, 'L2 equality in both': 0, 'with P(J) > 0': 0, 'with P(Y_e) > 0': 0, 'with P(Y_o) > 0': 0, 'r odd': 0, 'with elements = 0 mod p': 0}
worst = F(0)
def test(D):
    global worst
    D = np.array(sorted(D), dtype=np.int64); r = len(D); S = signs(r); n = 1 << r
    stat['decorations'] += 1; stat['r odd'] += r % 2
    iw = np.nonzero(D % p != 0)[0]; ii = np.nonzero(D % p == 0)[0]
    stat['with elements = 0 mod p'] += int(len(ii) > 0)
    Dp = D[ii] // p; SW = S[:, iw]; SI = S[:, ii]
    v1 = -S.sum(axis=1); v1p = -SI.sum(axis=1); sW = SW.sum(axis=1)
    vals = values(S, D, range(1, a + 1)); valsp = values(SI, Dp, range(1, a))
    st = [S[:, D % p == t].sum(axis=1) for t in range(1, p)]
    alleq = np.ones(n, dtype=bool)
    for t in range(1, p - 1): alleq &= st[t] == st[0]
    ok1, val1 = vals[0]
    bad = not np.array_equal(ok1, alleq) or np.any((val1 - v1 != p * st[0]) & ok1)
    flatW = []
    for i in range(2, a + 1):
        co = SW @ V[i][D[iw]] if len(iw) else np.zeros((n, 1), dtype=np.int64)
        fl = ~np.any(co != 0, axis=1); flatW.append(fl)
        oki, vi = vals[i - 1]; okp, vp = valsp[i - 2]
        bad |= not np.array_equal(oki, okp & fl) or bool(np.any(oki & (vi != vp))) or bool(np.any(oki & (vi - v1 != vp - v1p + sW)))
        bad |= bool(np.any(fl & (sW % p != 0)))
    if bad: stat['L1 failures'] += 1; print("L1 FAILURE", q, D.tolist(), flush=True)
    J = np.zeros(n, dtype=bool)
    for fl in flatW: J |= fl
    g = np.where(J, sW // p, 0)
    Ae = alleq & (st[0] % 2 == 0) & (st[0] != 0); Ao = alleq & (st[0] % 2 != 0)
    Z = J & (g == 0); Ye = J & (g % 2 == 0) & (g != 0); Yo = J & (g % 2 != 0)
    same, other = counts(v1, vals, r); samep, otherp = counts(v1p, valsp, len(ii))
    P = lambda ev: F(int(ev.sum()), n)
    Ks, Ko = F(int(same.sum()), n), F(int(other.sum()), n); Ksp, Kop = F(int(samep.sum()), n), F(int(otherp.sum()), n)
    r1 = P(Ae) + (Ksp - 1) * P(Z) + Ksp * P(Ye) + Kop * P(Yo); r2 = P(Ao) + Kop * (P(Z) + P(Ye)) + Ksp * P(Yo)
    if not (Ks - 1 <= r1 and Ko <= r2): stat['L2 failures'] += 1; print("L2 FAILURE", q, D.tolist(), Ks, r1, Ko, r2, flush=True)
    if Ks - 1 == r1 and Ko == r2: stat['L2 equality in both'] += 1
    stat['with P(J) > 0'] += int(J.any()); stat['with P(Y_e) > 0'] += int(Ye.any()); stat['with P(Y_o) > 0'] += int(Yo.any())
    if p == 3 and not (Ks < F(7, 6) and Ko <= F(1, 2)): print("THEOREM 1 FAILURE", q, D.tolist(), Ks, Ko, flush=True)
    worst = max(worst, Ks)

if mode == 'ex':
    for r in range(0, int(sys.argv[4]) + 1):
        for D in itertools.combinations_with_replacement(range(q), r): test(D)
    what = f"every multiset of at most {sys.argv[4]} elements"
elif mode == 'rnd':
    rng = random.Random(int(sys.argv[4])); cnt = int(sys.argv[5]); rmax = int(sys.argv[6])
    for _ in range(cnt):
        r = rng.randrange(2, rmax + 1); kind = rng.randrange(4)
        if kind == 0: D = [rng.randrange(q) for _ in range(r)]
        elif kind == 1:                                            # few residues, repeated
            pool = [rng.randrange(q) for _ in range(rng.randrange(2, 6))]; D = [rng.choice(pool) for _ in range(r)]
        elif kind == 2:                                            # pairs
            D = [x for _ in range(r // 2) for x in [rng.randrange(q)] * 2] + ([rng.randrange(q)] if r % 2 else [])
        else:                                                      # top classes spread over one class modulo p^j, over an inner part
            j = rng.randrange(1, a + 1); D = []
            for t in range(1, p):
                x = t + p * rng.randrange(q // p) if rng.random() < 0.5 else t
                k = rng.choice([1, 2, 2])
                if rng.random() < 0.5 and j < a: D += [(x + u * p ** j) % q for u in range(p) for _ in range(k)][:max(2, r // (p - 1))]
                else: D += [x] * rng.choice([1, 2, 2, 3, 4])
            D = D[:rmax - 2] + [p * rng.randrange(q // p) for _ in range(rng.randrange(0, 3))]
        test(D[:rmax])
    what = f"{cnt} random and shaped decorations of at most {rmax} elements (seed {sys.argv[4]})"
if mode == 'spread':
    # first layers that can be flat at a level >= 2 with a sum other than 0 (so that Y_e, Y_o occur), over inner parts
    # with values of their own: one or two top classes are full cells x + u p^j (u < p), once or twice; the others
    # are empty or pairs on one residue; the inner part is a layer of singles or pairs, or random.
    rng = random.Random(int(sys.argv[4])); cnt = int(sys.argv[5]); rmax = int(sys.argv[6])
    for k in stat: stat[k] = 0
    done = 0
    while done < cnt:
        D = []; j = rng.randrange(1, a)
        full = rng.sample(range(1, p), rng.choice([1, 1, 2]) if p > 3 else rng.choice([1, 2]))
        for t in range(1, p):
            x = (t + p * rng.randrange(p ** (j - 1))) % q if j > 1 else t
            if t in full: D += [(x + u * p ** j) % q for u in range(p)] * rng.choice([1, 1, 2])
            elif rng.random() < 0.4: D += [x] * 2
        kind = rng.randrange(4)
        if kind == 0: D += [p * t for t in range(1, p)]
        elif kind == 1: D += [p * t for t in range(1, p)] * 2
        elif kind == 2: D += [p * rng.randrange(q // p) for _ in range(rng.randrange(0, 5))]
        if len(D) > rmax or len(D) == 0: continue
        test(D); done += 1
    what = f"{cnt} decorations with full cells in the first layer, at most {rmax} elements (seed {sys.argv[4]})"
print(f"Z_{q} (p = {p}), {what}: " + "; ".join(f"{k}: {v}" for k, v in stat.items()) + f"; largest K_same met: {worst}")
