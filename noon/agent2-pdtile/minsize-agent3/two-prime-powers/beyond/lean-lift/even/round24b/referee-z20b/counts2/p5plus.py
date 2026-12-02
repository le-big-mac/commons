# p5plus.py -- the counts copy of the second look of referee z20b.  Proposition 5+ of Z20 (the form of Y_E for (8,6,6))
# against exact counts from the definitions (y20.study).  Kinds of multisets: a (shape A, l = 1), b (shape A, l = 2, modulus
# with 49), c (shape B, l = 2, modulus with 49), d (near misses of a, b, c), e (several live levels of 7 / structures at 11,
# 13 beside), f (random under (H)), g (WITHOUT (H): shapes a, b, c with residues modulo 5 that break (H)).
# Under (H) every clause is checked and a failure is printed as a line "FAIL ..." (the run goes on, the failures are counted).
# usage: p5plus.py KIND SECONDS SEED
import sys, time, random
from collections import Counter
from y20 import study, crt, form_one, shape, vp

kind = sys.argv[1]; secs = float(sys.argv[2]); seed = int(sys.argv[3])
rng = random.Random(seed)
NV = [(2,2,2,2,0,0,0), (2,2,2,1,1,0,0), (2,2,1,1,1,1,0), (2,1,1,1,1,1,1)]
ALIST = [(4,4,4,2,2,2,2), (4,4,3,3,2,2,2), (4,3,3,3,3,2,2), (3,3,3,3,3,3,2)]
K8 = list(range(8)); K6 = list(range(8, 14)); K6p = list(range(14, 20))

def lay(K, counts, out):
    """give the positions of K the values with the multiplicities counts (dict value -> count), shuffled"""
    vals = [v for v, c in counts.items() for _ in range(c)]
    assert len(vals) == len(K)
    rng.shuffle(vals)
    for i, v in zip(K, vals): out[i] = v

def seven_A():
    nv = list(rng.choice(NV)); rng.shuffle(nv)
    d = [0] * 20
    lay(K8, {q: nv[q] for q in range(7)}, d); lay(K6, {q: 2 - nv[q] for q in range(7)}, d); lay(K6p, {q: 2 - nv[q] for q in range(7)}, d)
    return d
def seven_B():
    # returns (group, digit) per element: two groups; in group 0: x classes with one of K8, 7 - x with one of K6 and one of K6';
    # in group 1: 8 - x of K8, x - 1 pairs
    x = rng.randint(1, 7)
    perm0 = list(range(7)); rng.shuffle(perm0); perm1 = list(range(7)); rng.shuffle(perm1)
    v8 = [(0, q) for q in perm0[:x]] + [(1, q) for q in perm1[:8 - x]]
    v6 = [(0, q) for q in perm0[x:]] + [(1, q) for q in perm1[8 - x:]]
    assert len(v8) == 8 and len(v6) == 6
    d = [None] * 20
    rng.shuffle(v8); a = list(v6); rng.shuffle(a); b = list(v6); rng.shuffle(b)
    for i, v in zip(K8, v8): d[i] = v
    for i, v in zip(K6, a): d[i] = v
    for i, v in zip(K6p, b): d[i] = v
    return d

def five_H():
    lab = [0]*6 + [1]*6 + [2]*4 + [3]*4; rng.shuffle(lab)
    rs = rng.sample(range(5), 4)
    return [rs[x] for x in lab]
def five_notH():
    while True:
        r = [rng.randrange(5) for _ in range(20)]
        c = Counter(r)
        if len(c) == 5 or max(c.values()) > 6: return r
def other(q, style, base7):
    if style == 'zero': return [0] * 20
    if style == 'random': return [rng.randrange(q) for _ in range(20)]
    if style == 'pairs':
        vals = [rng.randrange(q) for _ in range(10)] * 2; rng.shuffle(vals); return vals
    if style == 'copy7':
        f = [rng.randrange(q) for _ in range(49)]; return [f[b % 49] for b in base7]
    if style == 'distinct14':
        # the fourteen of U = K8 + K6 get q or as many different residues as there are, the rest at random
        vals = list(range(q)); rng.shuffle(vals)
        out = [rng.randrange(q) for _ in range(20)]
        for k, i in enumerate(K8 + K6): out[i] = vals[k % q]
        return out

def build(k):
    """returns (n, C, underH, tag)"""
    H = (k != 'g')
    sub = k if k != 'g' else rng.choice('abc')
    if k == 'd': sub = rng.choice('abc')
    with49 = sub in 'bc' or (sub in 'aef' and rng.random() < 0.35)
    extra = rng.choice([1, 1, 11, 13]) if not with49 else rng.choice([1, 1, 11])
    with25 = (not with49) and extra == 1 and rng.random() < 0.3
    with9 = (not with49) and extra == 1 and not with25 and rng.random() < 0.2
    q3 = 9 if with9 else 3; q5 = 25 if with25 else 5; q7 = 49 if with49 else 7
    mods = [q3, q5, q7] + ([extra] if extra > 1 else [])
    n = 1
    for q in mods: n *= q
    r3 = [0]*8 + [1]*6 + [2]*6
    if with9: r3 = [x + 3 * rng.randrange(3) for x in r3]
    r5 = five_H() if H else five_notH()
    if with25: r5 = [x + 5 * rng.randrange(5) for x in r5]
    tag = sub
    if sub == 'a':
        d0 = seven_A(); r7 = [x + (7 * rng.randrange(7) if with49 else 0) for x in d0]
    elif sub == 'b':
        g = rng.randrange(7); d1 = seven_A(); r7 = [g + 7 * x for x in d1]
    elif sub == 'c':
        gs = rng.sample(range(7), 2); d = seven_B(); r7 = [gs[a] + 7 * b for a, b in d]
    elif sub == 'e':
        # several live levels of 7, or big classes modulo 7
        if with49:
            sizes = rng.choice([(8,2,2,2,2,2,2), (14,1,1,1,1,1,1), (7,7,2,1,1,1,1), (10,5,1,1,1,1,1), (7,3,2,2,2,2,2), (20,), (10,10), (14,6), (7,7,6)])
            lab = [q for q, s in enumerate(sizes) for _ in range(s)]; rng.shuffle(lab)
            perm = rng.sample(range(7), 7)
            cnt = Counter(); r7 = []
            for x in lab:
                r7.append(perm[x] + 7 * ((cnt[x] + rng.randrange(7) * (rng.random() < 0.2)) % 7)); cnt[x] += 1
        else:
            d0 = seven_A() if rng.random() < 0.6 else [rng.randrange(7) for _ in range(20)]; r7 = d0
    else:  # f
        st = rng.random()
        if st < 0.4: r7 = [rng.randrange(q7) for _ in range(20)]
        elif st < 0.7:
            vals = [rng.randrange(q7) for _ in range(10)] * 2; rng.shuffle(vals); r7 = vals
        else:
            # two in each class modulo 7 on U, K6' at random or as K6
            d0 = seven_A()
            if rng.random() < 0.7:
                for i in K6p: d0[i] = rng.randrange(7)
            r7 = [x + (7 * rng.randrange(7) if with49 else 0) for x in d0]
    if k == 'd':
        # a near miss: one element takes another class modulo 7 or 49, or K6' is laid as a permutation of K6's residues changed in one place
        i = rng.randrange(20); old = r7[i]
        while r7[i] == old: r7[i] = rng.randrange(q7)
        tag = 'd' + sub
    res = [r3, r5, r7]
    if extra > 1:
        style = rng.choice(['zero', 'random', 'pairs', 'copy7', 'distinct14'])
        res.append(other(extra, style, r7)); tag += '+' + str(extra) + style
    C = [crt(n, mods, [r[i] for r in res]) for i in range(20)]
    return n, C, H, tag

t0 = time.time(); total = 0; fails = 0; stats = Counter(); wits = Counter(); shapes = Counter(); mods_seen = Counter()
notH_extra = []
while time.time() - t0 < secs:
    n, C, H, tag = build(kind)
    r = study(n, C)
    assert r['split'] == (8, 6, 6), r['split']
    cl = r['classes']; k8, k6, k6p = cl[0], cl[1], cl[2]
    total += 1; mods_seen[n] += 1
    U = [C[i] for i in k8 + k6]; Up = [C[i] for i in k8 + k6p]
    b7 = vp(n, 7)
    forms = [l for l in range(1, b7 + 1) if form_one(U, l) and form_one(Up, l)]
    c0 = sum(1 << i for i in k8); comp = ((1 << 20) - 1) ^ c0
    YE = set(r['YE'])
    bad_lines = []
    # the shapes, from residues (no count)
    for l in range(1, b7 + 1):
        sh, sizes = shape(C, k8, k6, k6p, l)
        f = form_one(U, l) and form_one(Up, l)
        if f != (sh is not None): bad_lines.append(f"shape: FORM({l}) = {f} but shape = {sh}")
        if sh == 'A' and sizes not in ALIST: bad_lines.append(f"shape A with sizes {sizes}")
        if f: shapes[(sh, sizes, l)] += 1
    if forms:
        stats['FORM'] += 1
        l = forms[0]
        ok_if = (c0 in YE and comp in YE and all(7**l in r['wit'][c] for c in (c0, comp)))
        if not ok_if: bad_lines.append(f"if: FORM({l}) but c_0, -c_0 not both in Y_E with the witness (j_1, 7^{l}): Y_E = {sorted(YE)}, wit = {r['wit']}")
        else:
            for c in (c0, comp): wits[tuple(r['wit'][c])] += 1
        stats['live7 with FORM: ' + str(r['live7'])] += 1
    if YE: stats['Y_E nonempty'] += 1
    if H:
        if len(forms) > 1: bad_lines.append(f"FORM for several l: {forms}")
        if bool(YE) != bool(forms): bad_lines.append(f"exactly-if: Y_E has {len(YE)} signings, FORM levels {forms}")
        if forms and forms[0] not in r['live7']: bad_lines.append(f"level {forms[0]} not live for C: live {r['live7']}")
        if not YE <= {c0, comp}: bad_lines.append(f"Y_E outside +-c_0: {sorted(YE)} sums {r['sums']}")
        if forms and YE != {c0, comp}: bad_lines.append(f"Y_E is not the two: {sorted(YE)}")
        # Propositions N and 5++ on the same multisets
        if r['Np_not_kindE'] != 0 or r['Np'] > 128: bad_lines.append(f"Proposition N: |N'| = {r['Np']}, not of the kind E: {r['Np_not_kindE']}")
        if not r['live7'] and YE: bad_lines.append("Proposition 5++: no live level of 7 and Y_E not empty")
        if len(r['Y5']) > 72: bad_lines.append(f"|Y_5| = {len(r['Y5'])} > 72")
        stats['max Np'] = max(stats['max Np'], r['Np']); stats['max Y5'] = max(stats['max Y5'], len(r['Y5']))
        if len(r['live7']) > 1: stats['several live levels of 7'] += 1
        if r['live11'] or r['live13']: stats['a live level of 11 or 13'] += 1
    else:
        if YE - {c0, comp} or (YE and not forms):
            stats['without (H): Y_E beyond the proposition'] += 1
            if len(notH_extra) < 5: notH_extra.append((n, C, sorted(YE), forms, {c: r['sums'][c] for c in YE}))
    stats['kind ' + tag.split('+')[0]] += 1
    if bad_lines:
        fails += 1
        print("FAIL", tag, n, C, "|", " || ".join(bad_lines), flush=True)
print(f"kind {kind}, seed {seed}, {secs:.0f} s: {total} multisets of twenty with 3-split (8,6,6), {'under (H)' if kind != 'g' else 'WITHOUT (H)'}; multisets with a failed clause: {fails}")
print("  by modulus:", sorted(mods_seen.items()))
print("  stats:", sorted(stats.items()))
print("  shapes with FORM (shape, sizes, l) -> multisets:", sorted(shapes.items(), key=str))
print("  witnesses e (split level) of c_0 and -c_0 where FORM holds -> signings:", sorted(wits.items()))
if kind == 'g': print("  without (H), examples where Y_E holds other signings or is not empty without FORM:", notH_extra)
