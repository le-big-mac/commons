"""Referee B: hill-climbing for K_other, exact counts over all signings (first sign fixed, by symmetry).
usage: hill.py jobsfile   (each line:  L ; shape or ANY ; rmax ; seconds ; seed ; b1,b2,... )
A job climbs from the given decoration with the moves: move one element to another residue, add an element, remove one;
the new residue is drawn by its residues modulo the prime powers of L (0 with probability 1/2; a multiple of p with
probability 0.15 when p^2 | L; else uniform).  With a shape given, only decorations of that shape (Theorem 2's, after
the division by 3) are visited.  Accepts a move when K_other does not fall.
Evaluation: for d | L the remainder of the signed mask modulo Phi_d, packed into one int64 per signing:
  key = c_0 + (2B) * X,  |c_0| < B;  for small phi(d) X is the base-2B number of the other coefficients (injective),
  otherwise a random functional, and then each candidate is verified with the full integer remainder.  So exact.
"""
import sys, time, random
import numpy as np
from fractions import Fraction
from kval import Ctx, shape, BOUND, prime_factors, M, OFF
from rbound import rbound

class Fast:
    def __init__(self, L, rmax, seed=7):
        self.L, self.rmax = L, rmax
        self.ctx = Ctx(L)
        self.divs = [d for d in self.ctx.divs if d > 1]
        rnd = random.Random(seed)
        self.key, self.B, self.exact = {}, {}, {}
        for d in self.divs:
            R = self.ctx.R[d]
            phi = R.shape[0]
            B = 1
            while B <= rmax * int(np.abs(R).max()):
                B *= 2
            self.B[d] = B
            if (2 * B) ** phi < 2 ** 62:
                w = [(2 * B) ** i for i in range(phi)]
                self.exact[d] = True
            else:
                w = [1] + [2 * B * rnd.randrange(1, 1 << 28) for _ in range(phi - 1)]
                assert rmax * int(np.abs(R).max()) * phi * 2 * B * (1 << 28) < 2 ** 62
                self.exact[d] = False
            self.key[d] = np.array([sum(int(R[i, b]) * w[i] for i in range(phi)) for b in range(d)], dtype=np.int64)
        self.nverified = 0
        self.nfalse = 0

    def build(self, elems):
        arrs = {}
        for d in self.divs:
            k = self.key[d]
            a = np.array([k[elems[0] % d]], dtype=np.int64)
            for b in elems[1:]:
                x = k[b % d]
                a = np.concatenate((a + x, a - x))
            arrs[d] = a
        return arrs

    def k_other(self, elems, base=None):
        """K_other of elems; if base is given it is build(elems[:-1])."""
        r = len(elems)
        assert r <= self.rmax
        keys = []
        for d in self.divs:
            k = self.key[d]
            if base is None:
                a = np.array([k[elems[0] % d]], dtype=np.int64)
                for b in elems[1:]:
                    x = k[b % d]
                    a = np.concatenate((a + x, a - x))
            else:
                x = k[elems[-1] % d]
                a = np.concatenate((base[d] + x, base[d] - x))
            B = self.B[d]
            cand = np.flatnonzero(np.abs(a) < B)
            if cand.size == 0:
                continue
            v = -a[cand]
            if not self.exact[d]:
                S = np.ones((cand.size, r), dtype=np.int64)
                for j in range(1, r):
                    S[:, j] = 1 - 2 * ((cand >> (j - 1)) & 1)
                rem = S @ self.ctx.R[d][:, [b % d for b in elems]].T
                ok = ~rem[:, 1:].any(axis=1)
                self.nverified += cand.size
                self.nfalse += int((~ok).sum())
                assert (rem[ok, 0] == -v[ok]).all()
                cand, v = cand[ok], v[ok]
            odd = ((v - r) & 1) == 1
            if odd.any():
                keys.append(cand[odd] * M + (v[odd] + OFF))
        no = np.unique(np.concatenate(keys)).size if keys else 0
        return Fraction(no, 1 << (r - 1))

def crt_sampler(L, rnd):
    pf = prime_factors(L)
    parts = []
    for p, a in pf.items():
        q = p ** a
        m = L // q
        inv = pow(m, -1, q)
        parts.append((p, a, q, m * inv % L))       # idempotent: = 1 mod q, 0 mod the rest
    def draw():
        while True:
            x = 0
            for p, a, q, e in parts:
                u = rnd.random()
                if u < 0.5:
                    t = 0
                elif u < 0.65 and a >= 2:
                    t = p * rnd.randrange(q // p)
                else:
                    t = rnd.randrange(q)
                x = (x + t * e) % L
            if x:
                return x
    return draw

eq_by_shape = {}
closest = {}
def climb(L, shp, rmax, seconds, seed, start, out, best_by_shape, ntries=6):
    rnd = random.Random(seed)
    F = Fast(L, rmax)
    draw = crt_sampler(L, rnd)
    t0 = time.time()
    cur = [b % L for b in start]
    kcur = F.k_other(cur)
    nev = 1
    def note(k, el):
        s, L2, el2 = shape(L, el)
        if s not in best_by_shape or k > best_by_shape[s][0]:
            best_by_shape[s] = (k, L, list(el))
        if float(k) >= BOUND[s]:
            print('FAIL: above the bound of its shape', L, s, k, el, file=out, flush=True)
        rb = rbound(s, L2)
        if k > rb:
            print('FAIL-L: above what the proof gives for this modulus', L, L2, s, k, rb, el, file=out, flush=True)
        if k == rb:
            eq_by_shape[s] = eq_by_shape.get(s, 0) + 1
        margin = rb - k
        if s not in closest or margin < closest[s][0]:
            closest[s] = (margin, k, rb, L, L2, list(el))
    note(kcur, cur)
    print(f'job Z_{L} shape {shp} rmax {rmax}: start K_other = {kcur} = {float(kcur):.6f}, {len(cur)} elements, shape {shape(L, cur)[0]}', file=out, flush=True)
    kbest, best = kcur, list(cur)
    while time.time() - t0 < seconds:
        u = rnd.random()
        r = len(cur)
        if u < 0.15 and r > 1:
            i = rnd.randrange(r)
            cand = cur[:i] + cur[i + 1:]
            if shp != 'ANY' and shape(L, cand)[0] != shp:
                continue
            k = F.k_other(cand); nev += 1
            note(k, cand)
            if k >= kcur:
                cur, kcur = cand, k
        else:
            if u < 0.40 and r < rmax:
                basel = list(cur)
            else:
                i = rnd.randrange(r)
                basel = cur[:i] + cur[i + 1:]
            if not basel:
                continue
            base = F.build(basel)
            bk, bc = None, None
            for _ in range(ntries):
                x = draw()
                cand = basel + [x]
                if cand == cur or (shp != 'ANY' and shape(L, cand)[0] != shp):
                    continue
                k = F.k_other(cand, base); nev += 1
                note(k, cand)
                if bk is None or k > bk:
                    bk, bc = k, cand
                if time.time() - t0 > seconds:
                    break
            del base
            if bk is not None and bk >= kcur:
                cur, kcur = bc, bk
        if kcur > kbest:
            kbest, best = kcur, list(cur)
            print(f'   {time.time()-t0:5.0f} s  K_other = {kbest} = {float(kbest):.6f}  {sorted(best)}', file=out, flush=True)
    print(f'   end: {nev} evaluations; best K_other = {kbest} = {float(kbest):.6f} ({len(best)} elements) {sorted(best)};'
          f' candidates verified exactly {F.nverified}, false {F.nfalse}', file=out, flush=True)

if __name__ == '__main__':
    out = sys.stdout
    best_by_shape = {}
    for line in open(sys.argv[1]):
        line = line.split('#')[0].strip()
        if not line:
            continue
        L, shp, rmax, seconds, seed, els = [x.strip() for x in line.split(';')]
        climb(int(L), shp, int(rmax), float(seconds), int(seed), [int(x) for x in els.split(',')], out, best_by_shape)
    print('largest K_other met in this run, by shape:', file=out)
    for s in sorted(best_by_shape):
        k, L, el = best_by_shape[s]
        print(f'   {s}: {k} = {float(k):.6f} (bound {BOUND[s]}) on Z_{L}: {sorted(el)}', file=out)
    print('equality with what the proof gives for the modulus, number of decorations visited by shape:', eq_by_shape, file=out)
    print('closest to what the proof gives for its modulus, by shape:', file=out)
    for s in sorted(closest):
        margin, k, rb, L, L2, el = closest[s]
        print(f'   {s}: K_other = {k} = {float(k):.6f}, the proof gives {float(rb):.6f} for Z_{L2} (room {float(margin):.6f}); on Z_{L}: {sorted(el)}', file=out)
