# Fourteen elements: Z(D) from its definition against Fact Z14 (580; 570 unless the 3-split is (10,2,2)),
# and against T14's columns by 3-split.  usage: t14z.py SEED SECONDS
import sys, time, random, re
import numpy as np
import reflib as L
import refgen as G

seed, budget = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
T14 = {}
for line in open('/home/agent3/lean/lift-check/even/fifteen/t14/result.final.md'):
    mm = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|\s*$', line)
    if mm:
        key = tuple(int(v) for v in mm.group(1).split(','))
        if sum(key) != 14 or key in T14:
            continue
        cells = [c.strip() for c in mm.group(2).split('|')]
        T14[key] = (int(re.findall(r'\d+', cells[0])[0]), int(re.findall(r'\d+', cells[1])[0]))
assert len(T14) == 24, len(T14)
def cap(split):
    if split == (10, 2, 2):
        return 580
    if len(split) == 1:
        return 0
    if len(split) == 2:
        return T14[split][1]
    return T14[split][0] + T14[split][1]
ALL = sorted(T14)
stats = {}
cnt = 0
twoII = 0
while time.time() - t0 < budget:
    depth, m = rng.choice([(4, 35), (4, 35), (3, 35), (4, 5), (4, 55), (3, 385), (3, 175), (4, 7), (3, 245), (5, 5)])
    r = rng.random()
    if r < 0.5:
        split = (10, 2, 2)
        # the class of ten mostly (6,2,2) below
        gm = [[2, 2, 2, 2, 2] if rng.random() < 0.8 else G.mults(10, rng, 0.2), G.mults(2, rng, 0.3), G.mults(2, rng, 0.3)]
    else:
        split = rng.choice(ALL)
        gm = [G.mults(s, rng, rng.choice([0.0, 0.1, 0.3])) for s in split]
    if len(split) == 1:
        D = G.build(gm, depth, m, rng, j0=1, pskip=0.3)
    else:
        j1 = rng.choice([1, 1, 2]) if depth >= 4 else 1
        D = G.build(gm, depth, m, rng, j0=j1, shapes=(['d'] * len(split) if rng.random() < 0.3 else None), pskip=rng.choice([0.1, 0.3]))
    n = 3 ** depth * m
    pc = L.pieces(D, n)
    sp = tuple(len(c) for c in pc['cls'])
    nZ = int(pc['Z'].sum())
    assert nZ <= 580, ("FACT Z14 FAILS", n, D, sp, nZ)
    if sp != (10, 2, 2):
        assert nZ <= 570, ("FACT Z14 (570) FAILS", n, D, sp, nZ)
    assert nZ <= cap(sp), ("above T14's columns", n, D, sp, nZ, cap(sp))
    assert not np.any(pc['Z'] & ~((pc['II'] | pc['III']) & ~pc['F0']))
    if len(sp) == 2:
        assert not np.any(pc['Z'] & ~pc['III'])
        twoII += bool(np.any(pc['Z'] & pc['II']))
    st = stats.setdefault(sp, [0, -1, None])
    st[0] += 1
    if nZ > st[1]:
        st[1] = nZ
        st[2] = (n, D)
    cnt += 1
print("done: %d multisets of fourteen elements, seed %d; no assertion failed; seconds %.0f" % (cnt, seed, time.time() - t0))
print("two classes with a signing of Z(D) that is also in II(D):", twoII)
for sp in sorted(stats, key=lambda k: -stats[k][1]):
    print("  %s: %d multisets, largest |Z| %d (cap %d)%s" % (sp, stats[sp][0], stats[sp][1], cap(sp),
          "  at Z_%d %s" % stats[sp][2] if stats[sp][1] >= 560 else ""))
