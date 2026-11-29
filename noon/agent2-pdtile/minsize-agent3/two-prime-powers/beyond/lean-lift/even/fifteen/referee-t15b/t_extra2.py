# The referee's consequences (part E): multisets with 3-split (13,1,1) that are heavy at 5 and at 7 (mostly),
# with many layouts at 11 and 13, also second levels of 11 and 13; every assertion of analyse15 stays.
# usage: t_extra.py seed seconds out
import sys, time, json, random
import rb
rb.EXTRA = True; rb.EXTRA2 = True
seed = int(sys.argv[1]); secs = float(sys.argv[2]); out = sys.argv[3]
rng = random.Random(seed)
C = list(range(13)); u1, u2 = 13, 14
L11 = [[5]+[1]*10,[4,2]+[1]*9,[3,3]+[1]*9,[15],[6]+[1]*9,[3,2]+[1]*10+[0]]
L13 = [[3]+[1]*12,[2,2]+[1]*11,[15],[4]+[1]*11]
L5 = [[9,3,1,1,1],[7,5,1,1,1],[10,2,1,1,1],[5,5,3,1,1],[7,3,3,1,1]]
def gen(rng):
    r = rng.random()
    if r < 0.5:      # the single elements apart
        Cs = rng.sample(C, 13); S5 = Cs[:4]; S7 = Cs[4:10]
    elif r < 0.75:   # one of them moved
        Cs = rng.sample(C, 13); S5 = Cs[:4]; S7 = Cs[4:10]
        if rng.random() < 0.5: S5[rng.randrange(4)] = rng.choice([u1, u2] + S7)
        else: S7[rng.randrange(6)] = rng.choice([u1, u2] + S5)
        S5 = list(dict.fromkeys(S5)); S7 = list(dict.fromkeys(S7))
        while len(S5) < 4: S5.append(rng.choice([t for t in range(15) if t not in S5]))
        while len(S7) < 6: S7.append(rng.choice([t for t in range(15) if t not in S7]))
    else:
        S5 = rng.sample(range(15), 4); S7 = rng.sample(range(15), 6)
    cl = {3: [C, [u1], [u2]],
          5: [[t for t in range(15) if t not in S5]] + [[t] for t in S5],
          7: [[t for t in range(15) if t not in S7]] + [[t] for t in S7]}
    kind = "heavy at 5 and 7"
    if rng.random() < 0.2:
        cl[5] = rb.rand_classes(15, rng.choice(L5), rng); kind = "heavy at 7, another layout of 5"
    n = rng.choice([15015]*4 + [165165, 195195, 2147145])
    # 11
    r = rng.random()
    special11 = special13 = None
    if r < 0.3: cl[11] = rb.rand_classes(15, L11[0], rng)
    elif r < 0.5:
        # ((4,2,1^9);0) with the pair u1,u2 and the four the single elements of 5
        T = S5 if (rng.random() < 0.7 and u1 not in S5 and u2 not in S5) else rng.sample(C, 4)
        cl[11] = [list(T), [u1, u2]] + [[t] for t in C if t not in T]
    elif r < 0.65: cl[11] = rb.rand_classes(15, L11[2], rng)
    elif r < 0.8 and n % 121 == 0: special11 = True; cl[11] = [list(range(15))]
    else: cl[11] = rb.rand_classes(15, rng.choice(L11[:5]), rng)
    r = rng.random()
    if r < 0.5: cl[13] = rb.rand_classes(15, L13[0], rng)
    elif r < 0.8 and n % 169 == 0: special13 = True; cl[13] = [list(range(15))]
    else: cl[13] = rb.rand_classes(15, rng.choice(L13), rng)
    lev = {p: 1 for p in (3, 5, 7, 11, 13)}
    B = rb.build(n, 15, cl, rng, lev)
    f = rb.factor(n); mods = [p ** e for p, e in f]
    def setres(q, p, vals):
        for t in range(15):
            B[t] = rb.crt([vals[t] if pp == p else B[t] % (pp ** ee) for pp, ee in f], mods)
    if special11:
        # ((1^11);4) at the second level of 11: eleven elements 11*j, four outside in subclasses of two or four
        perm = rng.sample(range(15), 15); vals = [0] * 15
        for j, t in enumerate(perm[:11]): vals[t] = 11 * j
        c = [rng.randrange(11) for _ in range(2)]
        if rng.random() < 0.4: c[1] = c[0]
        for j, t in enumerate(perm[11:]): vals[t] = 1 + 11 * c[j // 2]
        if rng.random() < 0.15: vals[perm[14]] = 1 + 11 * rng.randrange(11)
        setres(121, 11, vals)
    if special13:
        perm = rng.sample(range(15), 15); vals = [0] * 15
        for j, t in enumerate(perm[:13]): vals[t] = 13 * j
        c = rng.randrange(13)
        vals[perm[13]] = 1 + 13 * c; vals[perm[14]] = 1 + 13 * (c if rng.random() < 0.8 else rng.randrange(13))
        setres(169, 13, vals)
    return B, n, kind
st = {}; st14 = {}; fails = []
t0 = time.time()
while time.time() - t0 < secs:
    B, n, kind = gen(rng)
    if rng.random() < 0.15:
        B = rb.perturb(B, n, rng, 1); kind += " perturbed"
    try:
        rb.analyse15(B, n, st, st14, kind)
        rb.bump(st, "15:modulus %d" % n)
    except rb.Fail as e:
        fails.append(str(e)); rb.bump(st, "FAILURES")
        if len(fails) > 200: break
ex = st.pop("E:examples of the difference", [])
res = dict(seed=seed, seconds=round(time.time() - t0, 1), stats15=dict(sorted(st.items())), stats14=dict(sorted(st14.items())), examples_of_difference=ex[:10], failures=fails[:50], n_failures=len(fails))
json.dump(res, open(out, "w"), indent=1)
print(json.dumps(res, indent=1))
