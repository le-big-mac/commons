# p5more.py -- the counts copy of the second look of referee z20b.  Proposition 5+ of Z20 at level 3 of 7 (modulus with 343)
# and under (H) with i = 2 (modulus with 25), with near misses; the same checks as p5plus.py, from the definitions.
# kinds: A3 (shape A at l = 3), B3s (shape B at l = 3, the two classes modulo 49 inside one class modulo 7), B3d (in two
# classes modulo 7), H2 (shape A at l = 1; (H) with i = 2: C in one class modulo 5, sizes (6,6,4,4,0) modulo 25), near (one
# element of one of these moved).   usage: p5more.py SECONDS SEED
import sys, time, random
from collections import Counter
from y20 import study, crt, form_one, shape, vp

secs = float(sys.argv[1]); seed = int(sys.argv[2]); rng = random.Random(seed)
NV = [(2,2,2,2,0,0,0), (2,2,2,1,1,0,0), (2,2,1,1,1,1,0), (2,1,1,1,1,1,1)]
ALIST = [(4,4,4,2,2,2,2), (4,4,3,3,2,2,2), (4,3,3,3,3,2,2), (3,3,3,3,3,3,2)]
K8 = list(range(8)); K6 = list(range(8, 14)); K6p = list(range(14, 20))
def lay(K, counts, out):
    vals = [v for v, c in counts.items() for _ in range(c)]; rng.shuffle(vals)
    for i, v in zip(K, vals): out[i] = v
def seven_A():
    nv = list(rng.choice(NV)); rng.shuffle(nv); d = [0] * 20
    lay(K8, {q: nv[q] for q in range(7)}, d); lay(K6, {q: 2 - nv[q] for q in range(7)}, d); lay(K6p, {q: 2 - nv[q] for q in range(7)}, d)
    return d
def seven_B():
    x = rng.randint(1, 7)
    p0 = rng.sample(range(7), 7); p1 = rng.sample(range(7), 7)
    v8 = [(0, q) for q in p0[:x]] + [(1, q) for q in p1[:8 - x]]; v6 = [(0, q) for q in p0[x:]] + [(1, q) for q in p1[8 - x:]]
    d = [None] * 20; rng.shuffle(v8); a = list(v6); rng.shuffle(a); b = list(v6); rng.shuffle(b)
    for i, v in zip(K8, v8): d[i] = v
    for i, v in zip(K6, a): d[i] = v
    for i, v in zip(K6p, b): d[i] = v
    return d
def five_H():
    lab = [0]*6 + [1]*6 + [2]*4 + [3]*4; rng.shuffle(lab); rs = rng.sample(range(5), 4)
    return [rs[x] for x in lab]

t0 = time.time(); total = 0; fails = 0; stats = Counter(); shapes = Counter(); wits = Counter()
while time.time() - t0 < secs:
    k = rng.choice(['A3', 'B3s', 'B3d', 'H2', 'near'])
    sub = k if k != 'near' else rng.choice(['A3', 'B3s', 'B3d', 'H2'])
    r3 = [0]*8 + [1]*6 + [2]*6
    if sub == 'H2':
        n = 3 * 25 * 7; mods = [3, 25, 7]
        g = rng.randrange(5); r5 = [g + 5 * x for x in five_H()]; r7 = seven_A()
        q7 = 7
    else:
        n = 3 * 5 * 343; mods = [3, 5, 343]; r5 = five_H(); q7 = 343
        if sub == 'A3':
            g = rng.randrange(49); r7 = [g + 49 * x for x in seven_A()]
        elif sub == 'B3s':
            a = rng.randrange(7); b1, b2 = rng.sample(range(7), 2); gs = [a + 7 * b1, a + 7 * b2]
            r7 = [gs[u] + 49 * v for u, v in seven_B()]
        else:
            a1, a2 = rng.sample(range(7), 2); gs = [a1 + 7 * rng.randrange(7), a2 + 7 * rng.randrange(7)]
            r7 = [gs[u] + 49 * v for u, v in seven_B()]
    if k == 'near':
        i = rng.randrange(20); old = r7[i]
        while r7[i] == old:
            r7[i] = rng.randrange(q7) if rng.random() < 0.5 else (old + 49 * rng.randrange(1, 7)) % q7 if q7 == 343 else rng.randrange(q7)
    C = [crt(n, mods, [r3[i], r5[i], r7[i]]) for i in range(20)]
    r = study(n, C); assert r['split'] == (8, 6, 6)
    cl = r['classes']; k8, k6, k6p = cl; total += 1; stats['kind ' + k] += 1
    U = [C[i] for i in k8 + k6]; Up = [C[i] for i in k8 + k6p]; b7 = vp(n, 7)
    forms = [l for l in range(1, b7 + 1) if form_one(U, l) and form_one(Up, l)]
    c0 = sum(1 << i for i in k8); comp = ((1 << 20) - 1) ^ c0; YE = set(r['YE']); lines = []
    for l in range(1, b7 + 1):
        sh, sizes = shape(C, k8, k6, k6p, l); f = l in forms
        if f != (sh is not None): lines.append(f"shape: FORM({l}) = {f}, shape {sh}")
        if sh == 'A' and sizes not in ALIST: lines.append(f"shape A with sizes {sizes}")
        if f: shapes[(sh, sizes, l)] += 1
    if forms:
        stats['FORM'] += 1; l = forms[0]
        if not (c0 in YE and comp in YE and all(7**l in r['wit'][c] for c in (c0, comp))): lines.append(f"if: FORM({l}), Y_E = {sorted(YE)}, wit {r['wit']}")
        else:
            for c in (c0, comp): wits[tuple(r['wit'][c])] += 1
        if l not in r['live7']: lines.append(f"level {l} not live: {r['live7']}")
        stats['live levels of 7 with FORM: ' + str(r['live7'])] += 1
    if len(forms) > 1: lines.append(f"FORM for several l: {forms}")
    if bool(YE) != bool(forms): lines.append(f"exactly-if: |Y_E| = {len(YE)}, FORM levels {forms}")
    if not YE <= {c0, comp}: lines.append(f"Y_E outside +-c_0: {r['sums']}")
    if r['Np_not_kindE'] != 0 or r['Np'] > 128: lines.append(f"Proposition N: {r['Np']}, {r['Np_not_kindE']}")
    if not r['live7'] and YE: lines.append("Proposition 5++")
    if YE: stats['Y_E not empty'] += 1
    if lines:
        fails += 1; print("FAIL", k, n, C, "|", " || ".join(lines), flush=True)
print(f"seed {seed}, {secs:.0f} s: {total} multisets of twenty with 3-split (8,6,6) under (H); multisets with a failed clause: {fails}")
print("  stats:", sorted(stats.items()))
print("  shapes with FORM (shape, sizes, l) -> multisets:", sorted(shapes.items(), key=str))
print("  witnesses e (split level) of c_0 and -c_0 where FORM holds -> signings:", sorted(wits.items()))
