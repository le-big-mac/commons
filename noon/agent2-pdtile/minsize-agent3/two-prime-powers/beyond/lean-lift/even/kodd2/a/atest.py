"""Tests of Road A.  usage:
  atest.py exh M maxr                 every multiset of 2..maxr elements on Z_M, every pair of marked elements (b1, b2)
  atest.py shaped M p seed seconds cap    shaped random decorations on Z_M built around the prime p (rows <= cap)
For a decoration E on Z_M (it plays D° of Proposition S; for the checks at a prime p >= 5 the modulus may be any odd M)
with two marked elements b1, b2:  M2 = gcd(M, b1 - b2),  E* = (E without b2) mod M2  (it plays D*).  For every prime p >= 5 of M:
 A_i = P(v_(p^i)(E) new at p^i, other parity), B_i = P(v_(p^i)(E*) new at p^i, parity of r-1) for p^i | M2,
 O_p = K_other(E mod p^b), part = O_p + (1/2) sum_i B_i.
Checks: [TA] part <= f_p; [EQ] part = f_p iff k(p^i1) = 1 and each class t p^(i1-1) (t = 1..p-1) mod p^i1 holds exactly one element;
[H]/[TO] if some e with p^(i1+1) | e has a value for E (e | M) or for E* (e | M2) at some signing, then part <= (137/240) f_p, and in
case c3 (A_i1 > 0, k = 1) A_i1 <= (3/8)^(p-2), every n_t odd and at least p-2 of them >= 3;
[F] a class modulo q^(i-1) other than that of 0 holding exactly one element: no value at any e with q^i || e, i >= 2 (every prime q);
[X] Lemma X at p^i | M2; [beta] same cells and live levels; [C], [Eo], [rank] the bounds used; [OA] O_p <= sum A_i;
[CH] part + sum over composite e with p of rank >= 2 of (A_e + B_e/2) <= f_p (true terms; only if 3 does not divide M);
[TB] sum_p part + sum_(e composite)(A_e + B_e/2) <= prod_(p | M)(1 + f_p) - 1 - (1/2) sum_(p<q | M) f_p f_q (only if 3 does not divide M)."""
import sys, time, itertools, math
from math import gcd
from collections import Counter
import numpy as np
from fractions import Fraction as Fr
from alib import Dec, divisors, pfac, vp, live_levels, nrows

def f(p): return Fr(1, 2**(p - 2))
st = Counter(); fails = []; maxratio = {}; maxH = {}
def fail(*a):
    fails.append(a); print("FAIL", a, flush=True)

def check(M, mult, b1, b2):
    E = Dec(M, mult); r = E.r
    M2 = gcd(M, (b1 - b2) % M)
    ms = dict(E.mult); ms[b2 % M] -= 1
    assert ms[b2 % M] >= 0 and ms[b1 % M] >= 1
    mstar = {}
    for x, n in ms.items():
        if n > 0: mstar[x % M2] = mstar.get(x % M2, 0) + n
    S = Dec(M2, mstar)
    assert S.r == r - 1
    st['decorations with a marked pair'] += 1
    key = (M, tuple(sorted(E.mult.items())), b1, b2)
    for (X, MM, nm) in ((E, M, 'E'), (S, M2, 'E*')):
        for e in divisors(MM):
            for q, i in pfac(e).items():
                if i >= 2:
                    cnt = Counter()
                    for x, n in X.mult.items(): cnt[x % q**(i - 1)] += n
                    if any(n == 1 and c != 0 for c, n in cnt.items()):
                        st['[F] cases (a lone element)'] += 1
                        if X.exists(e).any(): fail('F', key, nm, e, q)
                    elif X.exists(e).any(): st['[F] values at e with q^2 | e, no lone element'] += 1
    tot = Fr(0); allp5 = all(p >= 5 for p in pfac(M))
    for p, b in pfac(M).items():
        if p < 5: continue
        c = vp(M2, p); fp = f(p)
        live, k = live_levels(E.mult, p, b)
        liveS, kS = live_levels(S.mult, p, c)
        if liveS != [i for i in live if i <= c] or any(kS[i] != k[i] for i in range(1, c + 1)): fail('beta', key, p)
        A = {i: E.prob(E.new_at(p**i) & E.par(p**i, False)) for i in range(1, b + 1)}
        Bv = {i: S.prob(S.new_at(p**i) & S.par(p**i, True)) for i in range(1, c + 1)}
        Op = E.K(False, [p**i for i in range(0, b + 1)])
        part = Op + sum(Bv.values()) / 2; tot += part
        st['prime parts'] += 1
        if part > fp: fail('TA', key, p, part)
        if Op > sum(A.values()): fail('OA', key, p)
        for i in range(1, b + 1):
            pn = E.prob(E.new_at(p**i))
            if pn > 0:
                st['[C] new value at p^i'] += 1
                if i not in live: fail('live', key, p, i); continue
                j = live.index(i) + 1
                if k[i] < 1 + (j - 1) * (p - 1): fail('rank', key, p, i)
                if pn > fp / 2**(k[i] - 1): fail('C', key, p, i)
                if j >= 2: st['[C] new value at a level of rank >= 2'] += 1
        for i in range(1, c + 1):
            if Bv[i] > 0:
                st['[Eo] B_i > 0'] += 1
                if i not in live: fail('liveS', key, p, i); continue
                if live.index(i) >= 1: st['[Eo] B_i > 0 at rank >= 2'] += 1
                if Bv[i] > fp * fp / 2**(k[i] - 1): fail('Eo', key, p, i)
        for i in range(1, c + 1):
            exE = E.exists(p**i); exS = S.exists(p**i)
            if exE.any() and exS.any():
                st['[X] both have a value at p^i'] += 1
                if b1 % p**i != 0: fail('X1', key, p, i)
                tE = set(((E.val[p**i][1][exE] - r) % 2).tolist()); tS = set(((S.val[p**i][1][exS] - (r - 1)) % 2).tolist())
                if len(tE) != 1 or tE != tS: fail('X2', key, p, i)
                if A[i] > 0 and Bv[i] > 0: fail('X3', key, p, i)
        if not live:
            if part != 0: fail('nolive', key, p)
            st['case: no live level'] += 1
            continue
        i1 = live[0]
        H = any(E.exists(e).any() for e in divisors(M) if e % p**(i1 + 1) == 0) or \
            any(S.exists(e).any() for e in divisors(M2) if e % p**(i1 + 1) == 0)
        Hcomp = any(E.exists(e).any() for e in divisors(M) if e % p**(i1 + 1) == 0 and len(pfac(e)) >= 2) or \
            any(S.exists(e).any() for e in divisors(M2) if e % p**(i1 + 1) == 0 and len(pfac(e)) >= 2)
        Bi1 = Bv.get(i1, Fr(0))
        nt = [sum(n for x, n in E.mult.items() if x % p**i1 == t * p**(i1 - 1)) for t in range(1, p)]
        if A[i1] == 0 and Bi1 == 0: case = 'a'
        elif A[i1] == 0: case = 'b'
        elif k[i1] >= 2: case = 'c1'
        else: case = 'c3' if H else 'c2'
        st['case ' + case + (', H holds' if H else ', H fails') + (' (through a composite e too)' if Hcomp else '')] += 1
        ratio = part / fp
        if H:
            if ratio > maxH.get((p, case), (Fr(-1),))[0]: maxH[(p, case)] = (ratio, key)
            if part > Fr(137, 240) * fp: fail('TO', key, p, part)
            if case == 'c3':
                if A[i1] > Fr(3, 8)**(p - 2): fail('c3 bound', key, p)
                if any(n % 2 == 0 for n in nt) or sum(1 for n in nt if n >= 3) < p - 2: fail('c3 structure', key, p)
        eqstruct = (k[i1] == 1 and all(n == 1 for n in nt))
        if (part == fp) != eqstruct: fail('EQ', key, p, part)
        if part == fp: st['equality part = f_p'] += 1
        if M % 3 != 0:
            ch = part; anyc = False
            for e in divisors(M):
                if len(pfac(e)) >= 2 and e % p == 0 and vp(e, p) in live and live.index(vp(e, p)) >= 1:
                    Ae = E.prob(E.new_at(e) & E.par(e, False))
                    Be = S.prob(S.new_at(e) & S.par(e, True)) if M2 % e == 0 else Fr(0)
                    if Ae + Be > 0: anyc = True
                    ch += Ae + Be / 2
            if anyc: st['[CH] with a positive composite term of rank >= 2'] += 1
            if ch > fp: fail('CH', key, p, ch)
    if allp5:
        comp = Fr(0)
        for e in divisors(M):
            if len(pfac(e)) >= 2:
                comp += E.prob(E.new_at(e) & E.par(e, False))
                if M2 % e == 0: comp += S.prob(S.new_at(e) & S.par(e, True)) / 2
        ps = sorted(pfac(M)); bd = Fr(1)
        for p in ps: bd *= 1 + f(p)
        bd -= 1
        for a in range(len(ps)):
            for b_ in range(a + 1, len(ps)): bd -= f(ps[a]) * f(ps[b_]) / 2
        st['[TB] decorations'] += 1
        if comp > 0: st['[TB] with a positive composite term'] += 1
        if tot + comp > bd: fail('TB', key, tot + comp, bd)
        if tot + comp == bd: st['[TB] equality'] += 1

def crt(xp, pb, xm, m1):
    for y in range(xp % pb, pb * m1, pb):
        if y % m1 == xm % m1: return y
def gen(M, p, rng, cap):
    b = vp(M, p); pb = p**b; m1 = M // pb
    while True:
        E = []; mode = rng.integers(0, 4)
        kinds = ['none', 'single', 'pair', 'triple', 'fan', 'fan+1', 'fan+2', 'same3', 'two']
        wts = [[1, 3, 3, 2, 3, 2, 1, 2, 1], [0, 0, 0, 3, 4, 0, 2, 3, 0], [0, 5, 2, 1, 1, 1, 0, 1, 1], [1, 1, 3, 1, 3, 3, 1, 1, 1]][mode]
        wts = np.array(wts, float) / sum(wts)
        deep = (b >= 2)
        for t in range(1, p):
            kind = kinds[rng.choice(len(kinds), p=wts)]
            base = (t + p * int(rng.integers(0, pb // p))) % pb; xm = int(rng.integers(0, m1))
            def xm2(): return xm if rng.random() < 0.75 else int(rng.integers(0, m1))
            if kind == 'single': E += [crt(base, pb, xm, m1)]
            elif kind == 'pair': E += [crt(base, pb, xm, m1), crt(base, pb, xm2(), m1)]
            elif kind == 'same3': E += [crt(base, pb, xm, m1)] * 3
            elif kind == 'triple':
                if m1 % 3 == 0: E += [crt(base, pb, xm + j * (m1 // 3), m1) for j in range(3)]
                else: E += [crt(base, pb, xm, m1), crt(base, pb, xm, m1), crt(base, pb, xm2(), m1)]
            elif kind == 'two': E += [crt(base, pb, xm, m1), crt(base + (p if deep else 0), pb, xm, m1)]
            elif kind.startswith('fan') and deep:
                fan = [crt(base + j * p, pb, xm if rng.random() < 0.9 else xm2(), m1) for j in range(p)]
                E += fan
                if kind == 'fan+1': E += [fan[int(rng.integers(0, p))]]
                if kind == 'fan+2': E += [fan[int(rng.integers(0, p))]] * 2
            elif kind.startswith('fan'): E += [crt(base, pb, xm, m1)] * 3
        ik = rng.integers(0, 7)
        z = int(rng.integers(0, m1))
        if ik == 1: E += [crt(p * t, pb, z, m1) for t in range(1, p)]
        elif ik == 2: E += [crt(p * t, pb, z, m1) for t in range(1, p)] * 2
        elif ik == 3: E += [crt(p * int(rng.integers(0, pb // p)), pb, int(rng.integers(0, m1)), m1) for _ in range(int(rng.integers(1, 5)))]
        elif ik == 4: E += [crt(0, pb, int(rng.integers(0, m1)), m1) for _ in range(int(rng.integers(1, 4)))]
        elif ik == 5:
            qs = [q for q in pfac(m1)]
            if qs:
                q = qs[int(rng.integers(0, len(qs)))]
                E += [crt(0, pb, (m1 // q) * t, m1) for t in range(1, q)]
        elif ik == 6 and b >= 3: E += [crt(p * p * t, pb, z, m1) for t in range(1, p)]
        for _ in range(int(rng.integers(0, 3))):
            if rng.random() < 0.3: E += [int(rng.integers(0, M))]
        if len(E) < 2: continue
        i2 = int(rng.integers(0, len(E))); b2 = E[i2]
        u = rng.random()
        cands = [j for j in range(len(E)) if j != i2 and (E[j] - b2) % (p * p if deep else p) == 0]
        if u < 0.55 and cands: b1 = E[cands[int(rng.integers(0, len(cands)))]]
        elif u < 0.8: E.append(b2); b1 = b2
        elif u < 0.9: b1 = (b2 + pb * int(rng.integers(0, m1))) % M; E.append(b1)
        else:
            j = int(rng.integers(0, len(E) - 1)); j += (j >= i2); b1 = E[j]
        mult = Counter(E)
        if nrows(mult) <= cap: return dict(mult), b1, b2

if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'exh':
        M = int(sys.argv[2]); maxr = int(sys.argv[3])
        for r in range(2, maxr + 1):
            for D in itertools.combinations_with_replacement(range(M), r):
                mult = Counter(D)
                for b1 in mult:
                    for b2 in mult:
                        if b1 == b2 and mult[b1] < 2: continue
                        check(M, dict(mult), b1, b2)
            print(f"exh Z_{M}: r = {r} done, {st['decorations with a marked pair']} so far, {time.time()-t0:.0f} s", flush=True)
    else:
        M = int(sys.argv[2]); p = int(sys.argv[3]); seed = int(sys.argv[4]); secs = float(sys.argv[5]); cap = int(sys.argv[6])
        rng = np.random.default_rng(seed); sizes = Counter()
        while time.time() - t0 < secs:
            mult, b1, b2 = gen(M, p, rng, cap)
            sizes[sum(mult.values())] += 1
            check(M, mult, b1, b2)
        print("sizes (elements: decorations):", sorted(sizes.items()))
    print("args:", sys.argv[1:], f"; {time.time()-t0:.0f} s")
    for k_, v_ in sorted(st.items()): print(f"  {k_}: {v_}")
    for k_, v_ in sorted(maxH.items()): print(f"  largest part/f_p under H, (p, case) = {k_}: {v_[0]} = {float(v_[0]):.6f} at {v_[1]}")
    print("FAILURES:", len(fails))
