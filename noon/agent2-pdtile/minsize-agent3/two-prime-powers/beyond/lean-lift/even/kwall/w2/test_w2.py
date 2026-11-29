"""Tests of role W2's statements, signing by signing, on decorations with EVEN layers of any size.
For a decoration D on Z_L and d = 3m | L (m > 1, 3 does not divide m):
  E  = {v_d new at d, v_d = r mod 2},  a = s_1 - s_2 (class sums modulo m),  E0 = E and a = 0,  E1 = E and a != 0.
Checked:
  (P1) E0 inside {s_1 != 0} and {v_m(F~) new at m, = |F| mod 2}, with v_d(D) = v_m(F~) on E0;  on E: D_1 not flat at m;
       P(E0) <= (1/4) 2^-e P(v_m(F) new at m, = |F|);  P(E0) <= the weights of e1's Lemma 3 (ii).
  (P2) m = q^j: on E the cell constants a_c, b_c exist and have the parities read from D; the number of odd cells is not 1;
       case N (two or more odd cells): P(E) <= 2^-(k-1) 4^-(q-2) / 2;
       case C (none): P(E1) <= Hhat_q 2^-(k-1), and E1 empty unless some cell has two or more layer elements at every place.
  (P3) m with two primes or more: P(E) <= the base weight 2^-(k-1) prod_{p | d} 2^-(p-2)  (first text's Lemma C).
usage: test_w2.py KIND SEED COUNT"""
import sys, random
import numpy as np
from fractions import Fraction as Fr
from w2tools import *

H5 = Fr(1025, 524288)
def Hhat(q): return H5 / 4**(q - 5)
def L3w(q, k):
    w = Fr(1, 2**(k - 1)) * Fr(1, 4**(q - 1))
    return min(w, Fr(257, 131072)) if q == 5 else w
def rad(n):
    out = 1
    for p in primes_of(n): out *= p
    return out

stats = {}
def bump(key, n=1): stats[key] = stats.get(key, 0) + n
def keepmax(key, val, what):
    if key not in stats or val > stats[key][0]: stats[key] = (val, what)

def analyse(D, L, d, kind):
    r = len(D); S = signs(r); m = d // 3; N = 1 << r
    assert d % 3 == 0 and m % 3 != 0 and m > 1 and L % d == 0
    cols = list(range(r))
    i0 = [i for i in cols if D[i] % 3 == 0]; i1 = [i for i in cols if D[i] % 3 == 1]; i2 = [i for i in cols if D[i] % 3 == 2]
    n1, n2 = len(i1), len(i2)
    assert n1 % 2 == 0 and n2 % 2 == 0
    new, v = new_at(S, D, cols, d)
    E = new & ((v - r) % 2 == 0)
    s0 = classsums(S, [D[i] for i in i0], i0, m); s1 = classsums(S, [D[i] for i in i1], i1, m); s2 = classsums(S, [D[i] for i in i2], i2, m)
    a = s1 - s2
    eq = ~np.any(a != 0, axis=1)
    E0 = E & eq; E1 = E & ~eq
    iF = i0 + i1
    newF, vF = new_at(S, [D[i] for i in iF], iF, m, flip=set(i1))
    EF = newF & ((vF - len(iF)) % 2 == 0)
    assert not np.any(E0 & ~(np.any(s1 != 0, axis=1) & EF)), ("inclusion", D, L, d)
    assert not np.any(E0 & (vF != v)), ("value", D, L, d)
    flat1 = ~np.any((s1 @ redmat(m)) != 0, axis=1)
    assert not np.any(E & flat1), ("D_1 flat on E", D, L, d)
    m0 = m // rad(m)
    cells = sorted(set([0] + [b % m0 for b in D])); k = len(cells)
    cellsF = set([0] + [D[i] % m0 for i in iF]); e = k - len(cellsF)
    pE, pE0, pE1, pF = Fr(int(E.sum()), N), Fr(int(E0.sum()), N), Fr(int(E1.sum()), N), Fr(int(EF.sum()), N)
    assert pE0 <= Fr(1, 4) * Fr(1, 2**e) * pF, ("(i)", D, L, d, pE0, e, pF)
    bump((kind, d, "pairs")); bump("pairs")
    if pE > 0: bump((kind, d, "E>0"))
    if pE0 > 0: bump((kind, d, "E0>0"))
    if pE1 > 0: bump((kind, d, "E1>0")); bump("pairs with E1>0")
    if pE0 > 0 and pE1 > 0: bump((kind, d, "both>0"))
    if pE0 > 0 and max(n1, n2) >= 6: bump((kind, d, "E0>0 with a layer of six or more"))
    if pE0 > 0 and max(n1, n2) >= 6 and pE0 == Fr(1, 4) * Fr(1, 2**e) * pF: bump((kind, d, "eq(i) with a layer of six or more"))
    if e >= 1 and pF > 0: bump((kind, d, "e>=1,F>0"))
    if pE0 > 0 and pE0 == Fr(1, 4) * Fr(1, 2**e) * pF: bump((kind, d, "eq(i)"))
    ps = primes_of(m)
    keepmax(("maxE1", d), pE1, (D, L, n1, n2)); keepmax(("maxE", d), pE, (D, L, n1, n2)); keepmax(("maxE0", d), pE0, (D, L, n1, n2))
    if n1 + n2 >= 10: keepmax(("maxE, layers of ten or more", d), pE, (D, L, n1, n2))
    if pE0 > 0 and pE1 > 0: keepmax(("maxE with both parts positive", d), pE, (D, L, n1, n2, str(pE0), str(pE1)))
    if len(ps) == 1:
        q = ps[0]
        assert pE0 <= L3w(q, k), ("L3", D, L, d, pE0, k)
        # cells: constants and parities
        cnt = {c: [0, 0, 0] for c in cells}
        for b in D: cnt[b % m0][b % 3] += 1
        apar = {c: (cnt[c][1] + cnt[c][2]) % 2 for c in cells}
        bpar = {c: (cnt[c][0] + cnt[c][1]) % 2 for c in cells if c != 0}
        bpar[0] = sum(bpar.values()) % 2
        nodd = sum(1 for c in cells if apar[c] or bpar[c])
        assert nodd != 1
        cand = []
        for c in cells:
            mx = [sum(1 for b in D if b % 3 != 0 and b % m == (c + m0 * x) % m) for x in range(q)]
            if all(t >= 2 and t % 2 == 0 for t in mx): cand.append(c)
        if E.any():
            aE = a[E]; uE = (s0 - s1)[E].copy(); uE[:, 0] += v[E]
            for c in cells:
                idx = [(c + m0 * x) % m for x in range(q)]
                assert not np.any(aE[:, idx] != aE[:, idx[:1]]), ("a_c", D, L, d)
                assert not np.any(uE[:, idx] != uE[:, idx[:1]]), ("b_c", D, L, d)
                assert not np.any((aE[:, idx[0]] - apar[c]) % 2 != 0), ("a parity", D, L, d)
                assert not np.any((uE[:, idx[0]] - bpar[c]) % 2 != 0), ("b parity", D, L, d)
            other = [y for y in range(m) if (y % m0) not in cells]
            if other: assert not np.any(aE[:, other] != 0)
        if nodd >= 2:
            bump((kind, d, "case N"))
            bound = Fr(1, 2**(k - 1)) * Fr(1, 4**(q - 2)) / 2
            assert k >= 2 or pE == 0, ("N with k = 1", D, L, d)
            if pE > 0: bump((kind, d, "case N, E>0")); keepmax(("ratio N", d), pE / bound, (D, L, k))
            assert pE <= bound, ("N", D, L, d, pE, k)
            if pE == bound: bump((kind, d, "eq N"))
            W = bound
        else:
            bump((kind, d, "case C"))
            b1 = Hhat(q) * Fr(1, 2**(k - 1))
            assert pE1 <= b1, ("C, E1", D, L, d, pE1, k)
            if pE1 > 0:
                assert cand, ("E1 without a candidate cell", D, L, d)
                keepmax(("ratio C, E1", d), pE1 / b1, (D, L, k)); bump((kind, d, "case C, E1>0"))
            W = L3w(q, k) + b1
            if pE > 0: keepmax(("ratio C, E", d), pE / W, (D, L, k)); keepmax(("ratio C, E against L3", d), pE / L3w(q, k), (D, L, k, n1, n2))
        assert pE <= W
        if q == 5 and k == 1:       # Proposition 4 (one cell, powers of 5)
            bump((kind, d, "one cell, q = 5"))
            if cand:
                bump((kind, d, "one cell, q = 5, every class with two or more layer elements"))
                assert pE0 <= Fr(1, 2048), ("P4, E0", D, L, d, pE0)
                keepmax(("P4: largest P(E0) when every class holds two or more layer elements", d), pE0, (D, L, n1, n2))
                keepmax(("P4: largest P(E) when every class holds two or more layer elements", d), pE, (D, L, n1, n2, str(pE0), str(pE1)))
            else:
                assert pE1 == 0, ("P4, E1", D, L, d)
            assert pE <= Fr(1281, 524288), ("P4", D, L, d, pE)
        if n1 + n2 <= 8: assert pE1 == 0, ("E1 with at most eight layer elements", D, L, d)
    else:
        base = Fr(1, 2**(k - 1))
        for p in primes_of(d): base *= Fr(1, 2**(p - 2))
        assert pE <= base, ("C base", D, L, d, pE, k)
        assert pE0 <= base / 2, ("L3 composite", D, L, d, pE0, k)
        if pE > 0: keepmax(("ratio composite, E against base", d), pE / base, (D, L, k, n1, n2))
        if n1 + n2 <= 8: assert pE1 == 0
    return pE, pE0, pE1

# ---------- generators: a decoration on Z_(3M) is built from a dict (t, y) -> count, t mod 3, y mod M ----------
def build(M, spec):
    D = []
    for (t, y), c in spec.items(): D += [crt3(t, y, M)] * c
    return D
def even_layers(spec):
    n1 = sum(c for (t, y), c in spec.items() if t == 1); n2 = sum(c for (t, y), c in spec.items() if t == 2)
    return n1 % 2 == 0 and n2 % 2 == 0 and n1 + n2 >= 2
def size(spec): return sum(spec.values())
WL = [(2, 0), (0, 2), (1, 1), (2, 2), (3, 1), (1, 3), (4, 0), (0, 4), (0, 0)]
WW = [5, 5, 5, 2, 1, 1, 1, 1, 1]
def gen_cellA(rng, q, base, step, zero_cell, maxW=4):
    """one cell aimed at E1: every place gets an even number of layer elements; class 0 with the parity of n_1"""
    spec = {}
    for x in range(q):
        n1, n2 = rng.choices(WL, WW)[0]
        y = base + step * x
        if n1: spec[(1, y)] = n1
        if n2: spec[(2, y)] = n2
        if zero_cell and x == 0: n0 = rng.choice([0, 0, 1, 2])
        else: n0 = rng.choice([0, 0, 0, 2] if n1 % 2 == 0 else [1, 1, 1, 3]) if rng.random() < 0.85 else rng.choice([0, 1, 2])
        if n0: spec[(0, y)] = n0
    return spec
def gen_random(rng, M, lo, hi, maxc=2):
    while True:
        spec = {}
        for _ in range(rng.randint(lo, hi)):
            key = (rng.randrange(3), rng.randrange(M)) if rng.random() < 0.5 else (rng.choice([1, 2]), rng.randrange(M))
            spec[key] = spec.get(key, 0) + 1
        if even_layers(spec) and sum(c for (t, y), c in spec.items() if t) >= 6: return spec
def perturb(rng, M, spec, moves, support=None):
    spec = dict(spec)
    for _ in range(moves):
        op = rng.random()
        ys = support if support else list(range(M))
        if op < 0.4 and spec:      # move one element
            key = rng.choice(list(spec)); spec[key] -= 1
            if not spec[key]: del spec[key]
            k2 = (rng.randrange(3), rng.choice(ys)); spec[k2] = spec.get(k2, 0) + 1
        elif op < 0.7:              # add one or two
            for _ in range(rng.choice([1, 2])):
                k2 = (rng.randrange(3), rng.choice(ys)); spec[k2] = spec.get(k2, 0) + 1
        elif spec:                  # remove one
            key = rng.choice(list(spec)); spec[key] -= 1
            if not spec[key]: del spec[key]
    return spec
PLANT15 = {
  "E1 (8,2): pairs of class 1 at the four nonzero classes mod 5, a pair of class 2 at 0": {(1, 1): 2, (1, 2): 2, (1, 3): 2, (1, 4): 2, (2, 0): 2},
  "E1 (2,8)": {(2, 1): 2, (2, 2): 2, (2, 3): 2, (2, 4): 2, (1, 0): 2},
  "E1 (10,0)+pair": {(1, 0): 2, (1, 1): 2, (1, 2): 2, (1, 3): 2, (1, 4): 2, (2, 0): 2},
  "E1 singles (6,4)": {(1, 0): 2, (1, 1): 1, (1, 2): 1, (1, 3): 1, (1, 4): 1, (2, 1): 1, (2, 2): 1, (2, 3): 1, (2, 4): 1, (0, 1): 1, (0, 2): 1, (0, 3): 1, (0, 4): 1},
  "E0: pairs of class 0 at nonzero classes, pairs of 1 and 2 at 0": {(0, 1): 2, (0, 2): 2, (0, 3): 2, (0, 4): 2, (1, 0): 2, (2, 0): 2},
  "E0: fours": {(0, 1): 2, (0, 2): 2, (0, 3): 2, (0, 4): 2, (1, 0): 4, (2, 0): 4},
  "mixed: (1,1,1) columns": {(0, 1): 1, (1, 1): 1, (2, 1): 1, (0, 2): 1, (1, 2): 1, (2, 2): 1, (0, 3): 1, (1, 3): 1, (2, 3): 1, (0, 4): 1, (1, 4): 1, (2, 4): 1, (1, 0): 2, (2, 0): 2},
  "mixed: (2,0,2) columns": {(0, 1): 2, (2, 1): 2, (0, 2): 2, (2, 2): 2, (0, 3): 2, (2, 3): 2, (0, 4): 2, (2, 4): 2, (1, 0): 2},
}
PLANT75 = {   # (t, y mod 25): cell = y mod 5, place = (y - cell)/5
  "odd cells: zero cell 1 at places 1,2,3, 2 at places 0,4, 0 at place 4; cell 1 full of single 1s": {(1, 5): 1, (1, 10): 1, (1, 15): 1, (2, 0): 1, (2, 20): 1, (0, 20): 1, (1, 1): 1, (1, 6): 1, (1, 11): 1, (1, 16): 1, (1, 21): 1},
  "C: E1 cell at 0 (pairs of 1 at places 1..4, pair of 2 at place 0), a pair of class 0 in cell 1": {(1, 5): 2, (1, 10): 2, (1, 15): 2, (1, 20): 2, (2, 0): 2, (0, 1): 2},
  "C: E1 cell at 1 (pairs of 2 everywhere), pairs of 1 and 2 at one place of the zero cell": {(2, 1): 2, (2, 6): 2, (2, 11): 2, (2, 16): 2, (2, 21): 2, (1, 5): 2, (2, 5): 2},
  "C: E1 cell at 1 with a pair of 1 and a pair of 0 inside": {(2, 1): 2, (2, 6): 2, (2, 11): 2, (2, 16): 2, (2, 21): 2, (1, 1): 2, (0, 1): 2},
  "C: E1 cell at 1 as (8,2) with a pair of 0": {(1, 6): 2, (1, 11): 2, (1, 16): 2, (1, 21): 2, (2, 1): 2, (0, 1): 2},
  "odd cells, mixed singles": {(1, 1): 1, (1, 6): 1, (1, 11): 1, (2, 16): 1, (2, 21): 1, (0, 16): 1, (0, 21): 1, (1, 2): 1, (1, 7): 1, (1, 12): 1, (2, 17): 1, (2, 22): 1, (0, 17): 1, (0, 22): 1},
}
def main():
    kind, seed, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed); done = 0; seen = set()
    def run(M, spec, ds, maxr):
        nonlocal done
        if not even_layers(spec) or size(spec) > maxr: return
        D = sorted(build(M, spec)); key = (M, tuple(D))
        if key in seen: return
        seen.add(key)
        for d in ds: analyse(D, 3 * M, d, kind)
        done += 1; bump((kind, "decorations")); bump("decorations")
        n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
        bump(("layers", "both at most 4" if max(n1, n2) <= 4 else ("sum at most 8" if n1 + n2 <= 8 else "sum 10 or more")))
    if kind == "plant15":
        for name, spec in PLANT15.items():
            D = sorted(build(5, spec)); res = analyse(D, 15, 15, kind); bump((kind, "decorations")); bump("decorations")
            print(f"  planted on Z_15: {name}: r = {len(D)}, D = {D}: P(E) = {res[0]}, P(E0) = {res[1]}, P(E1) = {res[2]}")
        for name, spec in PLANT75.items():
            D = sorted(build(25, spec)); bump((kind, "decorations")); bump("decorations")
            for d in (15, 75):
                res = analyse(D, 75, d, kind)
                print(f"  planted on Z_75, d = {d}: {name}: r = {len(D)}, D = {D}: P(E) = {res[0]}, P(E0) = {res[1]}, P(E1) = {res[2]}")
    tries = 0
    while done < count and tries < 200 * count + 1000:
        tries += 1
        if kind == "plant15": break
        if kind == "aim15":       # one cell on Z_15, aimed at E1
            run(5, gen_cellA(rng, 5, 0, 1, True), [15], 15)
        elif kind == "pert15":
            spec = perturb(rng, 5, rng.choice(list(PLANT15.values())), rng.randint(1, 3)); run(5, spec, [15], 15)
        elif kind == "rand15":
            run(5, gen_random(rng, 5, 8, 14), [15], 14)
        elif kind == "aim75":     # two or three cells on Z_75
            spec = {}
            cs = rng.sample([0, 1, 2, 3, 4], rng.choice([1, 2, 2, 3]))
            for c in cs:
                if rng.random() < 0.6: spec.update(gen_cellA(rng, 5, c, 5, c == 0))
                else:
                    for _ in range(rng.randint(1, 3)):
                        y = c + 5 * rng.randrange(5); t = rng.randrange(3)
                        for tt in ([t] if rng.random() < 0.5 else [0, 1, 2]): spec[(tt, y)] = spec.get((tt, y), 0) + rng.choice([1, 2])
            run(25, spec, [15, 75], 14)
        elif kind == "pert75":
            base = rng.choice(list(PLANT75.values())); sup = sorted(set(y for (t, y) in base)) + [0, 5]
            spec = perturb(rng, 25, base, rng.randint(1, 3), support=sup if rng.random() < 0.7 else None); run(25, spec, [15, 75], 15)
        elif kind == "aim21":     # q = 7: fourteen layer elements at least for E1
            spec = {}
            for x in range(7):
                n1, n2 = rng.choice([(2, 0), (0, 2), (1, 1)])
                if n1: spec[(1, x)] = n1
                if n2: spec[(2, x)] = n2
            for _ in range(rng.choice([0, 1, 2])):
                y = rng.randrange(7); spec[(0, y)] = spec.get((0, y), 0) + 1
            if rng.random() < 0.5: spec = perturb(rng, 7, spec, 1)
            run(7, spec, [21], 16)
        elif kind == "odd75":     # cells of single elements: layer elements of class 1 or 2 at every place (odd cells)
            spec = {}
            cs = rng.choice([[0, 1], [0, 2], [1, 2], [0, 1, 2], [1, 3]])
            for c in cs:
                if len(cs) == 3 and c == cs[-1] and rng.random() < 0.7:
                    y = c + 5 * rng.randrange(5); spec[(rng.randrange(3), y)] = 2; continue
                typ = [rng.choice([1, 2]) for x in range(5)] if rng.random() < 0.8 else [rng.choice([1, 2])] * 5
                where = rng.choice([1, 2, None, None])
                for x in range(5):
                    y = c + 5 * x; spec[(typ[x], y)] = spec.get((typ[x], y), 0) + 1
                    if where == typ[x] and not (c == 0 and x == 0 and rng.random() < 0.8): spec[(0, y)] = spec.get((0, y), 0) + 1
            if rng.random() < 0.3: spec = perturb(rng, 25, spec, 1, support=sorted(set(y for (t, y) in spec)))
            run(25, spec, [15, 75], 16)
        elif kind == "even75":    # a cell with a pair of the layer at every place, class 0 pairs to fit, and a second small cell
            spec = {}
            c = rng.choice([0, 0, 1, 2]); typ = [rng.choice([1, 2, 3]) for x in range(5)]; where = rng.choice([1, 2])
            for x in range(5):
                y = c + 5 * x
                if typ[x] == 3: spec[(1, y)] = 1; spec[(2, y)] = 1
                else: spec[(typ[x], y)] = 2
                if typ[x] == where and not (c == 0 and x == 0) and rng.random() < 0.9: spec[(0, y)] = spec.get((0, y), 0) + 2
            c2 = rng.choice([cc for cc in range(5) if cc != c])
            if rng.random() < 0.8:
                y = c2 + 5 * rng.randrange(5)
                for tt in rng.choice([[0], [0], [1, 2], [0, 1, 2], [1], [2]]): spec[(tt, y)] = spec.get((tt, y), 0) + rng.choice([1, 2, 2])
            run(25, spec, [15, 75], 16)
        elif kind == "pert21":
            base = {(1, x): 2 for x in range(1, 7)}; base[(2, 0)] = 2
            if rng.random() < 0.3: base = {(2, x): 2 for x in range(7)}; base[(1, rng.randrange(7))] = 2
            if rng.random() < 0.3:
                base = {}
                for x in range(7): base[(rng.choice([1, 2]), x)] = 2
            spec = perturb(rng, 7, base, rng.randint(0, 2)); run(7, spec, [21], 16)
        elif kind == "plant105":  # single elements on the axes of Z_35 (classes 0 and 1), copies of class 2 over those of class 1
            ax = [5, 10, 15, 20, 25, 30, 7, 14, 21, 28]
            ones = rng.sample(ax, rng.choice([2, 2, 4])); spec = {}
            for y in ax: spec[(1 if y in ones else 0, y)] = 1
            for y in ones: spec[(2, y)] = 1
            u = rng.random()
            if u < 0.35:
                y = rng.choice(ax + [0, 1]); t = rng.choice([1, 2]); spec[(t, y)] = spec.get((t, y), 0) + 2
            elif u < 0.6: spec = perturb(rng, 35, spec, 1, support=ax + [0])
            run(35, spec, [15, 21, 105], 16)
        elif kind in ("e0big15", "e0big75"):   # aimed at E0 with a layer of six or more
            M = 5 if kind == "e0big15" else 25; st = 1 if M == 5 else 5
            xs = rng.choice([1, 2, 3, 4]); spec = {}
            u = rng.random()
            if u < 0.6:
                for x in range(1, 5):
                    if x == xs: spec[(1, st * x)] = 2; spec[(2, st * x)] = 2
                    else: spec[(0, st * x)] = 2
            else:
                for x in range(1, 5):
                    for t in range(3): spec[(t, st * x)] = 1
            for _ in range(rng.choice([1, 1, 2])):
                t = rng.choice([1, 2]); y = st * rng.choice([0, 0, xs, rng.randrange(5)]); spec[(t, y)] = spec.get((t, y), 0) + 2
            if rng.random() < 0.4:
                y = st * rng.randrange(5); spec[(1, y)] = spec.get((1, y), 0) + 1; spec[(2, y)] = spec.get((2, y), 0) + 1
            if M == 25 and rng.random() < 0.8:
                c = rng.choice([1, 2]); y = c + 5 * rng.randrange(5)
                for tt in rng.choice([[0], [0], [1, 2], [0, 1, 2]]): spec[(tt, y)] = spec.get((tt, y), 0) + rng.choice([1, 2, 2])
            run(M, spec, [15] if M == 5 else [15, 75], 16)
        elif kind == "rand105":
            if rng.random() < 0.5: spec = gen_random(rng, 35, 8, 13)
            else:
                spec = {}
                for _ in range(rng.randint(4, 6)):
                    y = rng.choice([0, 5, 7, 10, 14, 15, 20, 21, 25, 28, 30]); t = rng.randrange(3); spec[(t, y)] = spec.get((t, y), 0) + 2
                spec = perturb(rng, 35, spec, rng.randint(0, 2), support=[0, 5, 7, 10, 14, 15, 20, 21, 25, 28, 30])
            run(35, spec, [15, 21, 105], 13)
    print(f"==== kind {kind}, seed {seed}: {done if kind != 'plant15' else stats.get((kind, 'decorations'))} decorations, no failure ====")
    for key in sorted(stats, key=str):
        val = stats[key]
        if isinstance(val, tuple): print(f"  {key}: {val[0]} = {float(val[0]):.6f}   at {val[1]}")
        else: print(f"  {key}: {val}")
if __name__ == "__main__": main()
