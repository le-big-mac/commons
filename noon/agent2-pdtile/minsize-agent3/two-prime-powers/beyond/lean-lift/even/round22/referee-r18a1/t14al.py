# Fourteen elements, "aligned" family: every class parts at one and the same next level, so that the classes can be bad
# at one common divisor (random trees give an empty Z(D) for the 3-splits with odd classes).  Fact Z14 and T14's columns.
# usage: t14al.py SEED SECONDS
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
assert len(T14) == 24
def cap(split):
    if split == (10, 2, 2):
        return 580
    if len(split) == 1:
        return 0
    if len(split) == 2:
        return T14[split][1]
    return T14[split][0] + T14[split][1]
ALL = [k for k in sorted(T14) if len(k) >= 2]

def parts3(s, rng):
    r = rng.random()
    if s % 3 == 0 and r < 0.35:
        return [s // 3] * 3
    if s >= 3 and r < 0.7:
        return [s - 2, 1, 1]
    a = rng.randrange(0, s + 1); b = rng.randrange(0, s - a + 1)
    return [a, b, s - a - b]

stats = {}
cnt = 0
while time.time() - t0 < budget:
    m = rng.choice([1, 1, 5, 7, 35, 35, 55])
    split = rng.choice(ALL)
    depth = 4
    digs = rng.sample([0, 1, 2], len(split))
    mode = rng.choice(['one', 'cell', 'cell'])
    D = []
    common = rng.randrange(m)
    pr = [p for p, q in G.primeparts(m)] or [1]
    for g, s in enumerate(split):
        for h, sz in enumerate(parts3(s, rng)):
            if sz == 0:
                continue
            sub = parts3(sz, rng) if (sz >= 3 and rng.random() < 0.4) else [sz, 0, 0]
            for k, sz2 in enumerate(sub):
                r3 = digs[g] + 3 * h + 9 * k
                rm = common if (mode == 'one' or m == 1) else (common + rng.choice([0, 0, 0, 1, 2, 3, 4]) * (m // rng.choice(pr))) % m
                x = G.crt(r3, 3 ** depth, rm, m) if m > 1 else r3
                D += [x] * sz2
    n = 3 ** depth * m
    assert len(D) == 14
    pc = L.pieces(D, n)
    sp = tuple(len(c) for c in pc['cls'])
    nZ = int(pc['Z'].sum())
    assert nZ <= 580, ("FACT Z14 FAILS", n, D, sp, nZ)
    if sp != (10, 2, 2):
        assert nZ <= 570, ("FACT Z14 (570) FAILS", n, D, sp, nZ)
    assert nZ <= cap(sp), ("above T14's columns", n, D, sp, nZ, cap(sp))
    nIII = int((pc['III'] & ~pc['F0']).sum())
    if len(sp) >= 2:
        assert nIII <= T14[sp][1], ("III above T14's column", n, D, sp, nIII)
    st = stats.setdefault(sp, [0, -1, None, -1])
    st[0] += 1
    st[3] = max(st[3], nIII)
    if nZ > st[1]:
        st[1] = nZ
        st[2] = (n, D)
    cnt += 1
print("done: %d multisets of fourteen elements (aligned), seed %d; no assertion failed; seconds %.0f" % (cnt, seed, time.time() - t0))
for sp in sorted(stats, key=lambda k: -stats[k][1]):
    print("  %s: %d multisets, largest |Z| %d (cap %d), largest |III - F_0| %d (T14: %s)%s" % (sp, stats[sp][0], stats[sp][1], cap(sp), stats[sp][3],
          T14[sp][1] if len(sp) >= 2 else 0, "  at Z_%d %s" % stats[sp][2] if stats[sp][1] >= 400 else ""))
