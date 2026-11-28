# t_struct.py: Theorem 5 (one element in each nonzero class modulo every prime of a squarefree g: a new value at g
# exists only for the family's places, exactly when every prime is flat, and it is v_1 + sum e_p p).
#  usage: t_struct.py g seed seconds   (all signings listed when at most 16 elements, else the two-halves count)
import sys, time, random
from fractions import Fraction
import numpy as np
from tl import *
g = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
S = sorted(set(factor(g))); n = len(S); rng = random.Random(seed)
gg, w = crt_weights(S)
prodf = Fraction(1)
for p in S: prodf /= 2 ** (p - 2)
t0 = time.time(); cnt = {}; fail = 0; nfam = 0; npos = 0; listed = 0; nvals = 0
while time.time() - t0 < secs:
    kind = rng.choice(['family', 'family', 'shared', 'off-axis', 'mixed'])
    elems = []   # coordinate tuples
    for i, p in enumerate(S):
        if kind == 'off-axis' and rng.random() < .6:
            base = [0] * n
            j = rng.choice([x for x in range(n) if x != i])
            # the singles of p on a line that is not the axis: common coordinate at q must be carried by elements that
            # are not singles of q, which is impossible; so we put them on singles of q instead (they become shared)
        for t in range(1, p):
            if kind in ('shared', 'mixed', 'off-axis') and elems and rng.random() < (.25 if kind != 'off-axis' else .5):
                cand = [e for e in elems if e[i] == 0]
                if cand:
                    e = rng.choice(cand); e[i] = t; continue
            e = [0] * n; e[i] = t; elems.append(e)
    extra = rng.randrange(0, 3)
    D = [to_res(tuple(e), S, g, w) for e in elems] + [0] * extra
    isfam = all(sum(1 for c in e if c) <= 1 for e in elems)
    # the hypothesis: exactly one element in each nonzero class modulo each p
    for p in S:
        assert sorted(d % p for d in D if d % p) == list(range(1, p))
    r = len(D)
    cnt[kind] = cnt.get(kind, 0) + 1; nfam += isfam
    if r <= 16:
        listed += 1
        Dn = np.array(D); E = signs(r).astype(np.int32)
        Q = E @ redtable(g)[Dn % g].astype(np.int32)
        ok = (Q[:, 1:] == 0).all(axis=1); v = -Q[ok, 0]; Es = E[ok]
        new = np.ones(len(v), dtype=bool)
        for p in S:
            d = g // p
            Qd = Es @ redtable(d)[Dn % d].astype(np.int32)
            ex = (Qd[:, 1:] == 0).all(axis=1) if Qd.shape[1] > 1 else np.ones(len(v), dtype=bool)
            new &= ~(ex & (-Qd[:, 0] == v))
        Es = Es[new]; v = v[new]
        tot = len(v)
        for sg, vv in zip(Es, v):
            v1 = -int(sg.sum()); pred = v1
            for p in S:
                ss = [int(sg[k]) for k in range(r) if D[k] % p]
                if len(set(ss)) != 1: fail += 1; print('NEW VALUE WITHOUT FLAT PRIME', g, D, sg); break
                pred += ss[0] * p
            else:
                nvals += 1
                if pred != vv: fail += 1; print('VALUE IS NOT v_1 + sum e_p p', g, D, sg, vv, pred)
        wrong = int(((v - r - n) % 2 == 1).sum())
    else:
        res = count_new(D, g, rng, cap=10 ** 6)
        tot = res[1] + res[2]; wrong = res[2] if n % 2 == 0 else res[1]
    share = Fraction(tot, 2 ** r)
    if tot: npos += 1
    if (isfam and share != prodf) or ((not isfam) and tot != 0) or wrong != 0:
        fail += 1; print('FAILS', g, D, isfam, share, wrong)
print('Z_%d, seed %d: %d decorations with one element in each nonzero class modulo each of %s (by kind %s), %d of them the family (with 0 to 2 elements 0); signings listed for %d of them' % (g, seed, sum(cnt.values()), S, dict(sorted(cnt.items())), nfam, listed))
print('  a new value at g in %d (exactly the family ones: %s), each with P(new) = prod f; %d new values checked to be v_1 + sum e_p p with every prime flat; none of the parity v ≢ r + n; failures %d' % (npos, npos == nfam, nvals, fail))
