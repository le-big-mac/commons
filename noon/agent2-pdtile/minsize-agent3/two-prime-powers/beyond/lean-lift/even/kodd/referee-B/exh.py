"""Exhaustive attack and tests (referee B).  usage: exh.py L:seconds [L:seconds ...]
For each modulus L: every multiset of R nonzero residues (R = 1, 2, ... while the time lasts), up to multiplication by
units of Z_L (first element in the order (gcd(b, L), b) is a divisor of L; every multiset has such an image).
Copies of 0 change neither K_same nor K_other nor the shape, so they are left out.
Checks for each decoration, all exact:
 [TH] K_other <= bound of its shape (Theorem 2);
 [P3] (3 | L, an element not = 0 mod 3) the expected number of values of the other parity met at the divisors 3^i <= b_3 of the type;
 [S1] (a class 1 or 2 mod 3 empty, 3 || d) a value at d is the value at d/3 (so it is never new at d);
 [M0] (shape M0 without division, 9 | d, d not a power of 3) P(v_d new at d) <= (1/2) prod f_p;
 [C1] P(v_d new at d) <= prod_{p | d} f_p for every d > 1 (Lemma C with k >= 1).
"""
import sys, time
import numpy as np
from math import gcd
from fractions import Fraction
from kval import Ctx, K_from_triples, popcount, shape, BOUND, B3, prime_factors, OFF, M

def run(L, seconds, out):
    ctx = Ctx(L)
    order = sorted(range(1, L), key=lambda b: (gcd(b, L), b))
    pos = {b: i for i, b in enumerate(order)}
    pf = {d: sorted(prime_factors(d)) for d in ctx.divs}
    fprod = {d: Fraction(1, 2 ** sum(p - 2 for p in pf[d])) for d in ctx.divs}
    pow3 = set(d for d in ctx.divs if d > 1 and set(pf[d]) == {3})
    t0 = time.time()
    best = {}           # shape -> (K_other, elems)
    cnt_shape = {}
    stats = dict(P3=0, P3eq=0, S1=0, M0=0, C1=0, C1pos=0, fail=0)
    state = dict(n=0, stop=False)

    def evaluate(H, elems):
        r = len(elems)
        den = 1 << (r - 1)
        tr = ctx.triples(H, elems)
        ns, no = K_from_triples(tr, r)
        ko = Fraction(no, den)
        sh, L2, el2 = shape(L, elems)
        cnt_shape[sh] = cnt_shape.get(sh, 0) + 1
        if sh not in best or ko > best[sh][0]:
            best[sh] = (ko, list(elems))
        if float(ko) >= BOUND[sh]:
            stats['fail'] += 1
            print('FAIL [TH]', L, elems, sh, ko, file=out, flush=True)
        undiv = (L2 == L)
        if L % 3 == 0 and undiv and sh != 'N':
            stats['P3'] += 1
            _, no3 = K_from_triples(tr, r, only=pow3)
            k3 = Fraction(no3, den)
            if k3 > B3[sh]:
                stats['fail'] += 1
                print('FAIL [P3]', L, elems, sh, k3, file=out, flush=True)
            if k3 == B3[sh]:
                stats['P3eq'] += 1
        # keys by divisor
        keys = {}
        for d, idx, v in tr:
            keys[d] = idx * M + (v + OFF)
        n1 = sum(1 for b in elems if b % 3 == 1) if L % 3 == 0 else -1
        n2 = sum(1 for b in elems if b % 3 == 2) if L % 3 == 0 else -1
        empty_class = (L % 3 == 0) and (n1 == 0 or n2 == 0)
        for d, idx, v in tr:
            k = keys[d]
            new = np.ones(k.size, dtype=bool)
            for p in pf[d]:
                e = d // p
                if e == 1:
                    v1 = -(r - 2 * popcount(idx))
                    new &= (v != v1)
                elif e in keys:
                    new &= ~np.isin(k, keys[e])
            pn = Fraction(int(new.sum()), den)
            stats['C1'] += 1
            if pn > 0:
                stats['C1pos'] += 1
            if pn > fprod[d]:
                stats['fail'] += 1
                print('FAIL [C1]', L, elems, d, pn, file=out, flush=True)
            if empty_class and d % 3 == 0 and d % 9 != 0:
                stats['S1'] += 1
                e = d // 3
                if e == 1:
                    v1 = -(r - 2 * popcount(idx))
                    okk = bool((v == v1).all())
                else:
                    okk = (e in keys) and bool(np.isin(k, keys[e]).all())
                if not okk:
                    stats['fail'] += 1
                    print('FAIL [S1]', L, elems, d, file=out, flush=True)
            if sh == 'M0' and undiv and d % 9 == 0 and d not in pow3:
                stats['M0'] += 1
                if pn > fprod[d] / 2:
                    stats['fail'] += 1
                    print('FAIL [M0]', L, elems, d, pn, file=out, flush=True)

    def dfs(H, elems, R):
        if state['stop']:
            return
        if len(elems) == R:
            evaluate(H, elems)
            state['n'] += 1
            if state['n'] % 256 == 0 and time.time() - t0 > seconds:
                state['stop'] = True
            return
        for i in range(pos[elems[-1]], len(order)):
            b = order[i]
            dfs(ctx.extend(H, b), elems + [b], R)
            if state['stop']:
                return

    R = 0
    done = []
    while not state['stop'] and R < 40:
        R += 1
        state['n'] = 0
        for g in ctx.divs:
            if g < L:
                dfs(ctx.start(g), [g], R)
        if state['stop']:
            print(f'Z_{L}: size {R} NOT complete: {state["n"]} multisets (the first in the order) before the clock', file=out, flush=True)
        else:
            done.append((R, state['n']))
            print(f'Z_{L}: size {R} complete: {state["n"]} multisets up to units, {time.time()-t0:.0f} s', file=out, flush=True)
    print(f'Z_{L} summary: complete sizes 1..{done[-1][0] if done else 0}; multisets in complete sizes {sum(n for _, n in done)};'
          f' by shape (all evaluated, the incomplete size included): {dict(sorted(cnt_shape.items()))}', file=out)
    print(f'   checks: {stats}; false positives of the functional (removed by the exact check): {ctx.false_pos}', file=out)
    for sh in sorted(best):
        ko, el = best[sh]
        print(f'   best {sh}: K_other = {ko} = {float(ko):.6f} (bound {BOUND[sh]})  {el}', file=out)
    out.flush()

if __name__ == '__main__':
    out = sys.stdout
    for a in sys.argv[1:]:
        L, s = a.split(':')
        run(int(L), float(s), out)
