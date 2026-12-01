# Eighteen elements: Z(C) from its definition against Lemma Z18; the columns of T18's table as bounds for the sets
# E, S' (or II), III \ F_0.  usage: t18z.py SEED SECONDS FAMILY
import sys, time, random, re
import numpy as np
from math import comb
import reflib as L
import refgen as G

seed, budget, fam = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(seed)
t0 = time.time()

# T18's table, read from its final text (data): 3-split -> (equal sums, II other, III), the second number where two
T18 = {}
for lineno, line in enumerate(open("/home/agent3/lean/lift-check/even/round19/t18/result.final.md"), 1):
    if not 80 <= lineno <= 116:
        continue
    mm = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|\s*$', line)
    if mm:
        key = tuple(int(v) for v in mm.group(1).split(','))
        cells = [c.strip() for c in mm.group(2).split('|')]
        vals = []
        for c in cells[:3]:
            nums = re.findall(r'\d+', c)
            vals.append(int(nums[-1]))   # the second number where a cell has two
        T18[key] = tuple(vals)
assert len(T18) == 37, len(T18)
SPECIAL = {(6, 6, 6): 8528, (14, 2, 2): 8462, (10, 4, 4): 8498, (8, 6, 4): 8482}
# what the text uses for the special rows, piece by piece: (E, S', III \ F_0 or the part of Z with j > j_1)
others = max(sum(v) for k, v in T18.items() if k not in SPECIAL)
arg = [k for k, v in T18.items() if k not in SPECIAL and sum(v) == others]
assert others == 8412 and arg == [(10, 6, 2)], (others, arg)

def zparts(C, n):
    pc = L.pieces(C, n)
    tab = pc['tab']
    j1 = pc['j0']
    m = len(C)
    es = [d for d in tab if d % 3]
    Zlo = np.zeros(1 << m, dtype=bool); Zeq = Zlo.copy(); Zhi = Zlo.copy()
    for e in es:
        low = np.zeros(1 << m, dtype=bool)
        for g in es:
            if e % g == 0:
                low |= tab[g]
        for d, a in tab.items():
            j = L.v3(d)
            if j >= 1 and d // 3 ** j == e:
                w = a & ~low
                if j1 is None or j < j1:
                    Zlo |= w
                elif j == j1:
                    Zeq |= w
                else:
                    Zhi |= w
    return pc, Zlo, Zeq, Zhi

def check(C, n, stats, tag=''):
    m = 18
    pc, Zlo, Zeq, Zhi = zparts(C, n)
    F0, N, II, III, Z = pc['F0'], pc['N'], pc['II'], pc['III'], pc['Z']
    assert np.array_equal(Z, Zlo | Zeq | Zhi)
    cls = pc['cls']
    split = tuple(len(c) for c in cls)
    nZ = int(Z.sum())
    assert not Zlo.any(), ("Z below the split level", n, C)
    assert not np.any(Z & F0)
    assert not np.any(Zeq & ~II) and not np.any(Zhi & ~III)
    if len(split) < 3:
        assert not Zeq.any(), ("two classes, j = j1", n, C)
    bound = SPECIAL.get(split, 8412)
    assert nZ <= bound, ("LEMMA Z18 FAILS", n, C, split, nZ, bound)
    col = T18[split]
    nIII = int((III & ~F0).sum())
    rec = dict(Z=nZ, III=nIII)
    if len(split) == 3 and all(s % 2 == 0 for s in split):
        s = [L.sigma(m, c) for c in cls]
        eq = (s[0] == s[1]) & (s[1] == s[2])
        E = eq & ~F0
        nE = int(E.sum())
        assert not np.any(E & ~II)           # every signing of E is in II
        Sp = II & ~F0 & ~eq
        nSp = int(Sp.sum())
        assert nE == col[0], ("E", split, nE, col)
        assert nSp <= col[1], ("S' above T18's column", n, C, split, nSp, col)
        assert nIII <= col[2], ("III above T18's column", n, C, split, nIII, col)
        rec.update(Sp=nSp, SpZ=int((Sp & Z).sum()))
        if split == (6, 6, 6):
            assert nIII <= 1248 and nSp <= 96 and nE == 7184
        if split == (8, 6, 4):
            assert nIII <= 1248 and nSp <= 178 and nE == 7056
        if split == (10, 4, 4):
            assert nSp <= 170 and nE == 6960, ("R10 W(2)", n, C, nSp)
            assert int(Zhi.sum()) <= 1368, ("1368", n, C)
            rec.update(Zhi=int(Zhi.sum()))
        if split == (14, 2, 2):
            assert nE == 6006
            Y = Zeq & ~eq
            assert int(Y.sum()) <= 136, ("Y above 136", n, C)
            assert int(Zhi.sum()) <= 4 * 580, ("4*580", n, C)
            rec.update(Y=int(Y.sum()), Zhi=int(Zhi.sum()))
    elif len(split) == 2:
        assert nIII <= col[2], ("III above T18's column", n, C, split, nIII, col)
        if np.any(Z & II):
            stats['twoII'] = stats.get('twoII', 0) + 1
            if stats['twoII'] == 1:
                print("two classes, a signing of Z(C) that is also in II(C): Z_%d %s 3-split %s, %d such signings" % (
                    n, C, split, int((Z & II).sum())), flush=True)
    elif len(split) == 3:
        nII = int(II.sum())
        assert nII <= col[1], ("II above T18's column", n, C, split, nII, col)
        assert nIII <= col[2], ("III above T18's column", n, C, split, nIII, col)
    st = stats.setdefault(split, dict(n=0))
    st['n'] += 1
    for k, v in rec.items():
        if v > st.get(k, -1):
            st[k] = v
            if k == 'Z':
                st['arg'] = (n, list(C))
    return nZ, split

ALL = sorted(T18.keys())
EV3 = [k for k in ALL if len(k) == 3 and all(s % 2 == 0 for s in k)]
stats = {}
cnt = 0
NAMED = [
    (2835, [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]),
    (2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]),
    (4725, [235, 235, 955, 955, 1595, 1595, 1675, 1675, 1701, 1701, 2703, 2703, 3354, 3354, 3402, 3402, 3890, 3890]),
    (2835, [648, 648, 489, 489, 2112, 2112, 1297, 1297, 820, 820, 424, 424, 1298, 1298, 596, 596, 380, 380]),
]
REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
B = sorted(REC + REC)
j0, cl = L.split3(B)
NAMED.append((93555, [B[i] for i in cl[0]]))

if fam == 'named':
    for n, C in NAMED:
        nZ, split = check(C, n, stats)
        print("named: Z_%d %s: 3-split %s |Z(C)| = %d" % (n, C, split, nZ), flush=True)
        cnt += 1
    # around them: one or two atoms moved (modulo a prime of the modulus, or modulo the power of 3)
    while time.time() - t0 < budget:
        n, C = rng.choice(NAMED)
        C = list(C)
        atoms = sorted(set(C))
        for rep in range(rng.choice([1, 1, 2])):
            a = rng.choice(atoms)
            fac = L.factor(n)
            p = rng.choice(list(fac.keys()))
            q = p ** fac[p]
            if p == 3:
                lev = rng.randrange(fac[p])
                a2 = (a + rng.randrange(1, 3) * 3 ** lev * (n // q) * pow(n // q, -1, q)) % n
            else:
                a2 = (a + rng.randrange(1, q) * (n // q) * pow(n // q, -1, q)) % n
            k = rng.choice([1, 2]) if rng.random() < 0.3 else 2
            done = 0
            for i in range(len(C)):
                if C[i] == a and done < k:
                    C[i] = a2
                    done += 1
        check(C, n, stats)
        cnt += 1
elif fam == 'aligned':
    # every class parts at one and the same next level (so that the classes can be bad at one common divisor):
    # made for the 3-splits with odd classes and for two classes, where random trees give an empty Z(C)
    def parts3(s, rng):
        r = rng.random()
        if s % 3 == 0 and r < 0.35:
            return [s // 3] * 3
        if s >= 3 and r < 0.7:
            return [s - 2, 1, 1]
        a = rng.randrange(0, s + 1); b = rng.randrange(0, s - a + 1)
        return [a, b, s - a - b]
    while time.time() - t0 < budget:
        m = rng.choice([1, 1, 5, 7, 35, 35, 55])
        split = rng.choice([k for k in ALL if len(k) >= 2])
        depth = 4
        digs = rng.sample([0, 1, 2], len(split))
        mode = rng.choice(['one', 'cell', 'cell'])
        C = []
        common = rng.randrange(m)
        for g, s in enumerate(split):
            for h, sz in enumerate(parts3(s, rng)):
                if sz == 0:
                    continue
                sub = parts3(sz, rng) if (sz >= 3 and rng.random() < 0.4) else [sz, 0, 0]
                for k, sz2 in enumerate(sub):
                    r3 = digs[g] + 3 * h + 9 * k
                    rm = common if mode == 'one' else (common + rng.choice([0, 0, 0, 1, 2, 3, 4]) * (m // rng.choice([p for p, q in G.primeparts(m)] or [1])) if m > 1 else 0) % m
                    x = G.crt(r3, 3 ** depth, rm, m) if m > 1 else r3
                    C += [x] * sz2
        n = 3 ** depth * m
        assert len(C) == 18
        check(C, n, stats)
        cnt += 1
else:
    while time.time() - t0 < budget:
        depth, m = rng.choice([(5, 35), (4, 35), (4, 35), (4, 385), (3, 385), (4, 175), (4, 245), (5, 5), (5, 7), (4, 55), (4, 77), (3, 1225)])
        r = rng.random()
        if r < 0.55:
            split = rng.choice(list(SPECIAL.keys()))
        elif r < 0.8:
            split = rng.choice(EV3)
        else:
            split = rng.choice(ALL)
        ps = rng.choice([0.0, 0.0, 0.0, 0.1, 0.3])
        if len(split) == 1:
            C = G.build([G.mults(18, rng, ps)], depth, m, rng, j0=1, pskip=0.3)
        else:
            gm = [G.mults(s, rng, ps if s % 2 == 0 else max(ps, 0.1)) for s in split]
            j1 = rng.choice([1, 1, 2]) if depth >= 4 else 1
            shapes = ['d'] * len(split) if rng.random() < 0.5 else None
            C = G.build(gm, depth, m, rng, j0=j1, shapes=shapes, pskip=rng.choice([0.1, 0.3]))
        n = 3 ** depth * m
        check(C, n, stats)
        cnt += 1
print("done: %d multisets, family %s, seed %d; no assertion failed; seconds %.0f" % (cnt, fam, seed, time.time() - t0))
print("multisets of two classes with a signing of Z(C) that is also in II(C):", stats.pop('twoII', 0))
for split in sorted(stats, key=lambda k: -stats[k].get('Z', 0)):
    st = stats[split]
    print("  %s: %d multisets; largest |Z| %d (Lemma Z18: %d); largest: %s; at Z_%d %s" % (
        split, st['n'], st['Z'], SPECIAL.get(split, 8412),
        ", ".join("%s %d" % (k, v) for k, v in st.items() if k not in ('n', 'arg', 'Z')), st['arg'][0], st['arg'][1]))
