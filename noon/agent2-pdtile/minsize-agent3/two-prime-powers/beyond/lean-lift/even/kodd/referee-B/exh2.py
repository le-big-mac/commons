"""Exhaustive attack and tests (referee B).  usage: exh.py L:seconds [L:seconds ...]
For each modulus L: every multiset of R nonzero residues (R = 1, 2, ... while the time lasts), up to multiplication by
units of Z_L (first element in the order (gcd(b, L), b) is a divisor of L; every multiset has such an image).
Copies of 0 change neither K_same nor K_other nor the shape, so they are left out.
Checks for each decoration, all exact:
 [TH] K_other <= bound of its shape (Theorem 2);
 [P3] (3 | L, an element not = 0 mod 3) the expected number of values of the other parity met at the divisors 3^i <= b_3 of the type;
 [S1] (a class 1 or 2 mod 3 empty, 3 || d) a value at d is the value at d/3 (so it is never new at d);
 [M0] (shape M0 without division, 9 | d, d not a power of 3) P(v_d new at d) <= (1/2) prod f_p;
 [C1] P(v_d new at d) <= prod_{p | d} f_p for every d > 1 (Lemma C with k >= 1);
 [C], [T5], [LIVE] at every d with a new value for some signing: P(v_d new at d) <= 2^-(k(d)-1) prod f_p with k(d) the number
     of classes modulo d/rad(d) occupied by D with 0; every level v_p(d) is live; k(d) >= G(d);
 [THL] K_other <= what the proof gives for the modulus after the division (rbound.py);
 [Q] the expected number of values of the other parity met at the powers of p >= 5 is <= 2^-(p-2) (Lemma Q, as used);
 [E3b] (9 | L, a class 1 or 2 mod 3 with exactly one element) no value at any d with 9 | d.
"""
import sys, time
import numpy as np
from math import gcd
from fractions import Fraction
from kval import Ctx, K_from_triples, popcount, shape, BOUND, B3, prime_factors, OFF, M
from rbound import rbound

def run(L, seconds, out, mode='exh'):
    ctx = Ctx(L)
    order = sorted(range(1, L), key=lambda b: (gcd(b, L), b))
    pos = {b: i for i, b in enumerate(order)}
    pf = {d: sorted(prime_factors(d)) for d in ctx.divs}
    fprod = {d: Fraction(1, 2 ** sum(p - 2 for p in pf[d])) for d in ctx.divs}
    pow3 = set(d for d in ctx.divs if d > 1 and set(pf[d]) == {3})
    ppow = {p: set(d for d in ctx.divs if d > 1 and set(pf[d]) == {p}) for p in pf[L] if p >= 5}
    t0 = time.time()
    best = {}           # shape -> (K_other, elems)
    closest = {}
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
        rb = rbound(sh, L2)
        stats['THL'] = stats.get('THL', 0) + 1
        if ko > rb:
            stats['fail'] += 1
            print('FAIL [THL] above what the proof gives for the modulus', L, L2, elems, sh, ko, rb, file=out, flush=True)
        if ko == rb:
            stats['THLeq'] = stats.get('THLeq', 0) + 1
        if sh not in closest or rb - ko < closest[sh][0]:
            closest[sh] = (rb - ko, ko, rb, L2, list(elems))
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
        for p, pw in ppow.items():
            _, nop = K_from_triples(tr, r, only=pw)
            stats['Q'] = stats.get('Q', 0) + 1
            kq = Fraction(nop, den)
            if kq > Fraction(1, 2 ** (p - 2)):
                stats['fail'] += 1
                print('FAIL [Q]', L, elems, p, kq, file=out, flush=True)
            if kq == Fraction(1, 2 ** (p - 2)):
                stats['Qeq'] = stats.get('Qeq', 0) + 1
        if L % 9 == 0:
            m1 = sum(1 for b in elems if b % 3 == 1); m2 = sum(1 for b in elems if b % 3 == 2)
            if m1 == 1 or m2 == 1:
                stats['E3b'] = stats.get('E3b', 0) + 1
                if any(d % 9 == 0 for d, idx, v in tr):
                    stats['fail'] += 1
                    print('FAIL [E3b] a value at d with 9 | d', L, elems, file=out, flush=True)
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
            if pn > 0:
                # Lemma C in full, and the facts quoted with it: d fully live for B = D with 0 (every v_p(d) a live level),
                # k(d) >= G(d) (T5), term <= 2^-(k(d)-1) prod f_p
                Bset = set(elems) | {0}
                rad = 1
                for p in pf[d]: rad *= p
                kd = len(set(b % (d // rad) for b in Bset))
                G = 1
                for p in pf[d]:
                    vp = 0
                    while d % p ** (vp + 1) == 0: vp += 1
                    rank = 0; live_here = False
                    for i in range(1, vp + 1):
                        occ = set(b % p ** i for b in Bset)
                        low = set(b % p ** (i - 1) for b in Bset)
                        live = any(all((c + t * p ** (i - 1)) in occ for t in range(p)) for c in low)
                        if live: rank += 1
                        if i == vp: live_here = live
                    if not live_here:
                        stats['fail'] += 1
                        print('FAIL [LIVE] a new value at a d that is not fully live', L, elems, d, p, file=out, flush=True)
                    G = max(G, 1 + (rank - 1) * (p - 1))
                stats['C'] = stats.get('C', 0) + 1
                if kd < G:
                    stats['fail'] += 1
                    print('FAIL [T5]', L, elems, d, kd, G, file=out, flush=True)
                if pn > fprod[d] / 2 ** (kd - 1):
                    stats['fail'] += 1
                    print('FAIL [C]', L, elems, d, pn, kd, file=out, flush=True)
                if pn == fprod[d] / 2 ** (kd - 1):
                    stats['Ceq'] = stats.get('Ceq', 0) + 1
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

    if mode == 'shaped':
        import random
        rnd = random.Random(1000 + L)
        a3 = 0
        while L % 3 ** (a3 + 1) == 0: a3 += 1
        q3 = 3 ** a3; m = L // q3
        e3 = (m * pow(m, -1, q3)) % L if m > 1 else 1          # = 1 mod 3^a, 0 mod m
        em = (q3 * pow(q3, -1, m)) % L if m > 1 else 0         # = 0 mod 3^a, 1 mod m
        pm = sorted(p for p in pf[L] if p >= 5)
        types = [(3, 3), (3, 5), (5, 5), (3, 0), (5, 0), (7, 0), (9, 0), (3, 2), (3, 4), (1, 2), (2, 0), (4, 0), (6, 0), (2, 2), (2, 4),
                 (4, 4), (1, 3), (1, 5), (1, 1), (1, 0), (5, 2), (3, 6)]
        nsh = 0
        while time.time() - t0 < seconds:
            n1, n2 = rnd.choice(types)
            if rnd.random() < 0.5: n1, n2 = n2, n1
            els = []
            for t, n in ((1, n1), (2, n2)):
                spread = rnd.random()
                c0 = rnd.randrange(q3 // 3)
                for i in range(n):
                    if spread < 0.45: x3 = t + 3 * ((c0 + i * (q3 // 9 if q3 >= 9 else 0)) % (q3 // 3))   # one class modulo 3^(a-1) split in three, cyclically
                    elif spread < 0.7: x3 = t + 3 * ((c0 + i) % (q3 // 3))
                    elif spread < 0.85: x3 = t + 3 * c0
                    else: x3 = t + 3 * rnd.randrange(q3 // 3)
                    xm = 0 if (m == 1 or rnd.random() < 0.6) else rnd.randrange(m)
                    els.append((x3 * e3 + xm * em) % L)
            k = rnd.randrange(0, 7)
            kind = rnd.random()
            for i in range(k):
                if kind < 0.4: x3 = 3 * (1 + (i // 2) % 2) * (3 ** rnd.randrange(max(1, a3 - 1))) % q3      # pairs at 3, 6 (times a power of 3)
                else: x3 = 3 * rnd.randrange(q3 // 3)
                xm = 0 if (m == 1 or rnd.random() < 0.5) else rnd.randrange(m)
                els.append((x3 * e3 + xm * em) % L)
            if pm and rnd.random() < 0.5:
                p = rnd.choice(pm)
                mp = L // p
                for t in range(1, p):
                    els.append((mp * t) % L)
            els = [b for b in els if b % L]
            if not els or len(els) > 14:
                continue
            H = ctx.start(els[0])
            for b in els[1:]:
                H = ctx.extend(H, b)
            evaluate(H, els)
            nsh += 1
        print(f'Z_{L} shaped draws: {nsh} decorations (draws, with repetitions possible); by shape: {dict(sorted(cnt_shape.items()))}', file=out)
        print(f'   checks: {stats}; false positives of the functional (removed by the exact check): {ctx.false_pos}', file=out)
        for sh in sorted(best):
            ko, el = best[sh]
            print(f'   best {sh}: K_other = {ko} = {float(ko):.6f} (bound {BOUND[sh]})  {el}', file=out)
        for sh in sorted(closest):
            mg, ko, rb, L2, el = closest[sh]
            print(f'   closest {sh}: K_other = {ko} = {float(ko):.6f}; the proof gives {rb} = {float(rb):.6f} for Z_{L2}; room {float(mg):.6f}  {el}', file=out)
        out.flush()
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
    for sh in sorted(closest):
        mg, ko, rb, L2, el = closest[sh]
        print(f'   closest {sh}: K_other = {ko} = {float(ko):.6f}; the proof gives {rb} = {float(rb):.6f} for Z_{L2}; room {float(mg):.6f}  {el}', file=out)
    out.flush()

if __name__ == '__main__':
    out = sys.stdout
    for a in sys.argv[1:]:
        parts = a.split(':')
        run(int(parts[0]), float(parts[1]), out, parts[2] if len(parts) > 2 else 'exh')
