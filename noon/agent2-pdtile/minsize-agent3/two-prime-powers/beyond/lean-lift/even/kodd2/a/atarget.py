"""Targeted decorations for the cases that can break Lemma 3 and Theorems A, B (the checks are those of atest.check).
usage: atarget.py kind M p seed seconds cap
 c3:   every nonzero class modulo p holds an odd flat-capable set (a fan: one element in each subclass modulo p^2, the same residue
       modulo M/p^b; a fan with one element tripled; three copies of one residue; if 3 | M a triple that differs modulo 3 only);
       inner part: nothing, p*singles, p*singles twice, zeros, p^b*(singles of a prime q of M/p^b); b2 is a second copy of an element (mostly).
 c1:   (M = p^3 m) a pair (or two pairs) in classes prime to p, and p*(fans at the next level) below: first live level with k >= 2.
 c3s:  as c3, but the class of b2 holds three (or five) copies of one residue, b1 = b2 among them (so D* can have a value where D° has none);
 c3d:  as c3 with triples and fans only, the marked pair in the inner part (so D° can have a value at e with p^2 | e).
 comp: pairs (or fans) in the classes prime to p, p*singles (or pairs) below, p^b*(singles of q): values at composite e with p of rank 2."""
import sys, time
from collections import Counter
import numpy as np
from alib import pfac, vp, nrows
import atest
from atest import check, crt, st, fails, maxH

def gen(kind, M, p, rng, cap):
    b = vp(M, p); pb = p**b; m1 = M // pb; qs = list(pfac(m1))
    while True:
        E = []
        z = int(rng.integers(0, m1)) if rng.random() < 0.3 else 0
        def fan(base, xm, lev=1):   # one element in each subclass modulo p^(lev+1) of the class of base modulo p^lev
            return [crt(base + j * p**lev, pb, xm, m1) for j in range(p)]
        if kind == 'c3':
            for t in range(1, p):
                base = (t + p * int(rng.integers(0, pb // p))) % pb; xm = int(rng.integers(0, m1)) if rng.random() < 0.5 else 0
                ch = rng.choice(['fan', 'fan3', 'same3', 'triple', 'same5', 'single', 'pair'], p=[.36, .1, .25, .15, .04, .05, .05])
                if ch == 'fan': E += fan(base, xm)
                elif ch == 'fan3': F = fan(base, xm); E += F + [F[int(rng.integers(0, p))]] * 2
                elif ch == 'same3': E += [crt(base, pb, xm, m1)] * 3
                elif ch == 'same5': E += [crt(base, pb, xm, m1)] * 5
                elif ch == 'single': E += [crt(base, pb, xm, m1)]
                elif ch == 'pair': E += [crt(base, pb, xm, m1)] * 2
                elif m1 % 3 == 0: E += [crt(base, pb, xm + j * (m1 // 3), m1) for j in range(3)]
                else: E += [crt(base, pb, xm, m1)] * 3
        elif kind in ('c3s', 'c3d'):
            t2 = int(rng.integers(1, p)) if kind == 'c3s' else 0
            for t in range(1, p):
                base = (t + p * int(rng.integers(0, pb // p))) % pb; xm = int(rng.integers(0, m1)) if rng.random() < 0.5 else 0
                if t == t2:
                    mark = crt(base, pb, xm, m1); E += [mark] * int(rng.choice([3, 3, 3, 5])); continue
                ch = rng.choice(['triple', 'fan', 'same3', 'single', 'fan3'], p=[.62, .2, .08, .04, .06] if m1 % 3 == 0 else [0, .8, .08, .04, .08])
                if ch == 'fan': E += fan(base, xm)
                elif ch == 'fan3': F = fan(base, xm); E += F + [F[int(rng.integers(0, p))]] * 2
                elif ch == 'same3': E += [crt(base, pb, xm, m1)] * 3
                elif ch == 'single': E += [crt(base, pb, xm, m1)]
                else: E += [crt(base, pb, xm + j * (m1 // 3), m1) for j in range(3)]
            nfirst = len(E)
        elif kind == 'c1':
            for t in range(1, 1 + int(rng.integers(1, 3))):
                base = (t + p * int(rng.integers(0, pb // p))) % pb
                E += [crt(base, pb, z, m1)] * int(rng.choice([2, 2, 4]))
            for t in range(1, p):
                base = p * ((t + p * int(rng.integers(0, pb // p**2))) % (pb // p))
                ch = rng.choice(['fan', 'same3', 'single', 'fan3'], p=[.6, .2, .1, .1])
                if ch == 'fan': E += fan(base, z, 2)
                elif ch == 'fan3': F = fan(base, z, 2); E += F + [F[0]] * 2
                elif ch == 'same3': E += [crt(base, pb, z, m1)] * 3
                else: E += [crt(base, pb, z, m1)]
        elif kind == 'comp':
            for t in range(1, p):
                base = (t + p * int(rng.integers(0, pb // p))) % pb; xm = int(rng.integers(0, m1)) if rng.random() < 0.3 else 0
                ch = rng.choice(['pair', 'pair2', 'four', 'none', 'single'], p=[.6, .15, .1, .1, .05])
                if ch == 'pair': E += [crt(base, pb, xm, m1)] * 2
                elif ch == 'pair2': E += [crt(base, pb, xm, m1), crt(base, pb, xm + 1, m1)]
                elif ch == 'four': E += [crt(base, pb, xm, m1)] * 4
                elif ch == 'single': E += [crt(base, pb, xm, m1)]
        ik = rng.choice(['none', 'singles', 'singles2', 'zeros', 'qsingles', 'singles+q', 'singles2+q', 'deep'],
                        p=[.15, .2, .1, .05, .1, .25, .1, .05] if kind != 'c1' else [.5, 0, 0, .1, .2, 0, 0, .2])
        if ik in ('singles', 'singles+q'): E += [crt(p * t, pb, z, m1) for t in range(1, p)]
        if ik in ('singles2', 'singles2+q'): E += [crt(p * t, pb, z, m1) for t in range(1, p)] * 2
        if ik == 'zeros': E += [0] * int(rng.integers(1, 4))
        if ik in ('qsingles', 'singles+q', 'singles2+q') and qs:
            q = qs[int(rng.integers(0, len(qs)))]; E += [crt(0, pb, (m1 // q) * t, m1) for t in range(1, q)]
        if ik == 'deep' and b >= 3: E += [crt(p**(b - 1) * t, pb, 0, m1) for t in range(1, p)]
        if len(E) < 2: continue
        if kind == 'c3s':
            mult = Counter(E)
            if nrows(mult) <= cap: return dict(mult), mark, mark
            continue
        if kind == 'c3d':
            if len(E) > nfirst: b2 = E[nfirst + int(rng.integers(0, len(E) - nfirst))]; E.append(b2)
            else: b2 = 0; E += [0, 0]
            mult = Counter(E)
            if nrows(mult) <= cap: return dict(mult), b2, b2
            continue
        u = rng.random(); i2 = int(rng.integers(0, len(E))); b2 = E[i2]
        if u < 0.6: E.append(b2); b1 = b2
        elif u < 0.75: b1 = (b2 + pb * int(rng.integers(0, m1))) % M; E.append(b1)
        else:
            cands = [j for j in range(len(E)) if j != i2 and (E[j] - b2) % (p * p) == 0]
            if not cands: continue
            b1 = E[cands[int(rng.integers(0, len(cands)))]]
        mult = Counter(E)
        if nrows(mult) <= cap: return dict(mult), b1, b2

if __name__ == '__main__':
    kind = sys.argv[1]; M = int(sys.argv[2]); p = int(sys.argv[3]); seed = int(sys.argv[4]); secs = float(sys.argv[5]); cap = int(sys.argv[6])
    rng = np.random.default_rng(seed); sizes = Counter(); t0 = time.time()
    while time.time() - t0 < secs:
        mult, b1, b2 = gen(kind, M, p, rng, cap)
        sizes[sum(mult.values())] += 1
        check(M, mult, b1, b2)
    print("sizes (elements: decorations):", sorted(sizes.items()))
    print("args:", sys.argv[1:], f"; {time.time()-t0:.0f} s")
    for k_, v_ in sorted(st.items()): print(f"  {k_}: {v_}")
    for k_, v_ in sorted(maxH.items()): print(f"  largest part/f_p under H, (p, case) = {k_}: {v_[0]} = {float(v_[0]):.6f} at {v_[1]}")
    print("FAILURES:", len(fails))
