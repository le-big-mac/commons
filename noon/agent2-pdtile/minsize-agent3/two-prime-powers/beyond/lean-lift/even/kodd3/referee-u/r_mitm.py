# r_mitm.py -- referee: K_other of a decoration by ALL signings, from the definition, by matching two halves of the signs.
# For each divisor d > 1 of L: Q_eps(zeta_d) is the remainder of sum eps_b x^b modulo Phi_d; v_d exists iff its non-constant
# coefficients vanish, v_d = -(constant coefficient).  The non-constant part is linear in the signs: low half + high half = 0.
# Candidates are found by a 64-bit linear hash and EVERY candidate is then checked on the full coefficient vector.
# The last sign is fixed to + (eps -> -eps maps V to -V).  usage: r_mitm.py CASE [seed]
import sys, time, random
from fractions import Fraction as Fr
import numpy as np
from r_u1_lib import redmat, divisors    # my own exact reduction modulo Phi_d (a copy of r_u1.py that runs no test on import)

def K_other_all(L, D, verbose=False):
    r = len(D); rlo = min(14, r // 2); rhi = r - rlo
    nlo = 1 << rlo; nhi = 1 << (rhi - 1)
    il = np.arange(nlo, dtype=np.int64); ih = np.arange(nhi, dtype=np.int64)
    Elo = np.stack([1 - 2 * ((il >> t) & 1) for t in range(rlo)], axis=1)
    Ehi = np.stack([1 - 2 * ((ih >> t) & 1) for t in range(rhi - 1)] + [np.ones(nhi, dtype=np.int64)], axis=1)
    rng = np.random.default_rng(12345)
    ds = [d for d in divisors(L) if d > 1]
    tabs = []
    for d in ds:
        R = redmat(d)
        Mlo = R[[b % d for b in D[:rlo]]]; Mhi = R[[b % d for b in D[rlo:]]]
        NLo = (Elo @ Mlo[:, 1:]).astype(np.int16); NHi = (Ehi @ Mhi[:, 1:]).astype(np.int16)
        c0lo = Elo @ Mlo[:, 0]; c0hi = Ehi @ Mhi[:, 0]
        w = rng.integers(-2 ** 62, 2 ** 62, size=NLo.shape[1], dtype=np.int64)
        with np.errstate(over="ignore"):
            klo = NLo.astype(np.int64) @ w; khi = -(NHi.astype(np.int64) @ w)
        order = np.argsort(klo, kind="stable")
        tabs.append((d, NLo, NHi, c0lo, c0hi, klo[order], order, khi))
    H = 64
    total = 0; nfalse = 0; exists = {d: 0 for d in ds}
    for h0 in range(0, nhi, H):
        h1 = min(nhi, h0 + H)
        keys = []
        for d, NLo, NHi, c0lo, c0hi, sk, order, khi in tabs:
            kh = khi[h0:h1]
            left = np.searchsorted(sk, kh, "left"); right = np.searchsorted(sk, kh, "right")
            cnt = right - left
            tot = int(cnt.sum())
            if tot == 0: continue
            jh = np.repeat(np.arange(h0, h1), cnt)
            start = np.repeat(left, cnt)
            off = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt)
            jl = order[start + off]
            ok = np.ones(tot, dtype=bool)
            CH = 1 << 16
            for s in range(0, tot, CH):
                ok[s:s + CH] = ((NLo[jl[s:s + CH]] + NHi[jh[s:s + CH]]) == 0).all(axis=1)
            nfalse += int((~ok).sum())
            jl = jl[ok]; jh = jh[ok]
            exists[d] += len(jl)
            v = -(c0lo[jl] + c0hi[jh])
            other = ((v - r) % 2) != 0
            jl = jl[other]; jh = jh[other]; v = v[other]
            keys.append(((jh.astype(np.int64) - h0) * nlo + jl) * 4096 + (v + 2048))
        if keys:
            total += len(np.unique(np.concatenate(keys)))
    ns = nlo * nhi
    if verbose: print("   P(v_d exists):", {d: str(Fr(exists[d], ns)) for d in ds}, "; rejected candidates:", nfalse)
    return Fr(total, ns)

def family(L, primes):
    rad = 1
    for p in primes: rad *= p
    return [((rad // p) * t * (L // rad)) % L for p in primes for t in range(1, p)]

if __name__ == "__main__":
    case = sys.argv[1]; t0 = time.time()
    if case == "self":
        for L, D, want in [(15, [3, 5, 6, 9, 10, 12], Fr(5, 8)), (15, [1, 2, 3, 7, 9, 11], Fr(1, 32)), (105, family(105, [3, 5, 7]), Fr(337, 512)),
                           (1155, family(1155, [3, 5, 7, 11]), Fr(86549, 131072)), (315, family(315, [3, 5, 7]), Fr(337, 512)),
                           (75, [0, 3, 3, 3, 25, 27, 50, 51, 54], Fr(19, 32))]:
            k = K_other_all(L, D); print(L, len(D), "elements: K_other", k, "expected", want, "OK" if k == want else "MISMATCH", "%.1f s" % (time.time() - t0), flush=True)
    else:
        L = 2145; FAM = family(L, [3, 5, 11, 13]); KF = Fr(21058579, 33554432)
        def crt(res):   # residues modulo 3, 5, 11, 13
            return next(x for x in range(L) if (x % 3, x % 5, x % 11, x % 13) == tuple(res))
        cases = {}
        cases["family"] = (L, FAM)
        # one element shared between 11 and 13: replace the singles 195 (class 8 mod 11... any) and 165 by one element
        s11 = 195; s13 = 165
        sh = crt((0, 0, s11 % 11, s13 % 13))
        cases["shared_11_13"] = (L, [x for x in FAM if x not in (s11, s13)] + [sh])
        s3 = 715; sh2 = crt((s3 % 3, 0, 0, s13 % 13))
        cases["shared_3_13"] = (L, [x for x in FAM if x not in (s3, s13)] + [sh2])
        rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
        if case == "rand":
            # decorations near the family that might avoid the coincidence: random moves / extras / removals / lifts
            n = 0
            while time.time() - t0 < 440:
                D = list(FAM); kind = rnd.choice(["move", "move2", "extra", "remove", "swapclass", "merge2", "move2", "merge2"])
                LL = L
                if kind == "move":
                    i = rnd.randrange(len(D)); D[i] = rnd.randrange(L)
                elif kind == "move2":
                    for _ in range(2):
                        i = rnd.randrange(len(D)); D[i] = (D[i] + rnd.choice([3, 5, 11, 13, 15, 33, 39, 55, 65, 143]) * rnd.randrange(1, 13)) % L
                elif kind == "extra":
                    D.append(rnd.randrange(L))
                elif kind == "remove":
                    del D[rnd.randrange(len(D))]
                elif kind == "swapclass":
                    i = rnd.randrange(len(D)); j = rnd.randrange(len(D)); D[i] = (D[i] + D[j]) % L
                elif kind == "lift3":
                    LL = 3 * L; D = [(3 * 0 + x * 1) % LL if x % 3 else (x + L * rnd.randrange(3)) % LL for x in [y for y in D]]
                    D = [x if x % 3 == y % 3 else x for x, y in zip(D, FAM)]
                elif kind == "merge2":
                    a, b = rnd.sample(range(len(D)), 2)
                    ra = (D[a] % 3, D[a] % 5, D[a] % 11, D[a] % 13); rb = (D[b] % 3, D[b] % 5, D[b] % 11, D[b] % 13)
                    if any(x and y for x, y in zip(ra, rb)): continue
                    c = crt(tuple(x + y for x, y in zip(ra, rb))); D = [x for i, x in enumerate(D) if i not in (a, b)] + [c]
                if len(D) > 29: continue
                k = K_other_all(LL, D); n += 1
                flag = "ABOVE THE FAMILY" if k > KF else ("equal" if k == KF else "below")
                print(kind, "Z_%d" % LL, len(D), "elements: K_other", k, "= %.10f" % float(k), "; family minus it in 2^-25:", (KF - k) * 2 ** 25, flag, "; D =", sorted(D), "%.0f s" % (time.time() - t0), flush=True)
            print("decorations counted:", n)
        else:
            LL, D = cases[case]
            k = K_other_all(LL, D, verbose=True)
            print(case, "Z_%d" % LL, len(D), "elements: K_other by all signings =", k, "; family minus it in 2^-25:", (KF - k) * 2 ** 25, "; seconds %.1f" % (time.time() - t0))
            print("   D =", sorted(D))
