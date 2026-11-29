# Fifteen elements with 3-split (13,1,1): Lemma D15, Lemma E15, Theorems 1 and 2, and Lemma C14 on D = B minus u_2.
# usage: t_main.py seed seconds out families...
import sys, time, json, random, itertools
import rb
rb.EXTRA = True; rb.EXTRA2 = True
seed = int(sys.argv[1]); secs = float(sys.argv[2]); out = sys.argv[3]; fams = sys.argv[4:]
rng = random.Random(seed)
st = {}; st14 = {}; fails = []
L5 = [[11,1,1,1,1],[9,3,1,1,1],[7,5,1,1,1],[10,2,1,1,1],[5,4,2,2,2],[4,4,3,2,2],[7,2,2,2,2],[6,3,2,2,2],[3,3,3,3,3],[15],[6,6,1,1,1],[6,5,2,1,1],[12,1,1,1]]
L7 = [[9,1,1,1,1,1,1],[8,2,1,1,1,1,1],[6,4,1,1,1,1,1],[5,5,1,1,1,1,1],[5,4,2,1,1,1,1],[7,3,1,1,1,1,1],[3,2,2,2,2,2,2],[15],[10,1,1,1,1,1]]
L11 = [[5]+[1]*10,[4,2]+[1]*9,[3,3]+[1]*9,[15],[6]+[1]*9]
L13 = [[3]+[1]*12,[2,2]+[1]*11,[15],[4]+[1]*11]
MOD_ALL = [15015]*6 + [45045, 75075, 105105, 225225]
def pick(L, w0, rng):
    return L[0] if rng.random() < w0 else rng.choice(L)
def other_primes(cl, rng, w=0.75):
    if 11 not in cl: cl[11] = rb.rand_classes(15, pick(L11, w, rng), rng)
    if 13 not in cl: cl[13] = rb.rand_classes(15, pick(L13, w, rng), rng)
    if 7 not in cl: cl[7] = rb.rand_classes(15, pick(L7, w, rng), rng)
    if 5 not in cl: cl[5] = rb.rand_classes(15, pick(L5, w, rng), rng)
    return cl
C = list(range(13)); u1, u2 = 13, 14
TYPES = []
for a in (0,1):
  for b in (0,1):
    for c in (0,1):
      for d in (0,1):
        for k in range(0, 5):
            n5 = 4-a-b; n7 = 6-c-d
            if k <= min(n5, n7) and n5 + n7 - k <= 13: TYPES.append((a,b,c,d,k))
tcount = [0]
def fam_eq(rng):
    # (ii) to (v) built in; the single elements of 3, 5, 7 in every relative position (types in turn)
    a,b,c,d,k = TYPES[tcount[0] % len(TYPES)]; tcount[0] += 1
    Cs = rng.sample(C, 13)
    S5c = Cs[:4-a-b]; rest = Cs[4-a-b:]
    S7c = S5c[:k] + rest[:6-c-d-k]
    S5 = S5c + ([u1] if a else []) + ([u2] if b else [])
    S7 = S7c + ([u1] if c else []) + ([u2] if d else [])
    cl = {3: [C, [u1], [u2]],
          5: [[t for t in range(15) if t not in S5]] + [[t] for t in S5],
          7: [[t for t in range(15) if t not in S7]] + [[t] for t in S7]}
    other_primes(cl, rng, 0.9)
    n = rng.choice(MOD_ALL)
    return rb.build(n, 15, cl, rng), n, "eq type %s" % ((a,b,c,d,k),)
def fam_eqdeep(rng):
    # as eq with the single elements apart, on moduli with 25 (and 9, 49): deeper digits of 5 at random, so that
    # the level of the structure of A' and the congruences modulo 5^k of (E7) vary
    Cs = rng.sample(C, 13)
    S5 = Cs[:4]; S7 = Cs[4:10]
    if rng.random() < 0.3:
        S7 = rng.sample(range(15), 6)
    cl = {3: [C, [u1], [u2]],
          5: [[t for t in range(15) if t not in S5]] + [[t] for t in S5],
          7: [[t for t in range(15) if t not in S7]] + [[t] for t in S7]}
    if rng.random() < 0.5:
        cl[5] = [list(range(15))]          # all in one class modulo 5: the structure sits at level 2
        lev = {3: 1, 5: 1, 7: 1, 11: 1, 13: 1}
        other_primes(cl, rng, 0.9)
        n = rng.choice([75075, 525, 5775, 2625])
        B = rb.build(n, 15, cl, rng, lev)
        # second digit of 5: heavy layout, or shifted by one element
        S5b = S5 if rng.random() < 0.6 else rng.sample(range(15), 4)
        digs = rng.sample(range(1, 5), 4)
        f = rb.factor(n); mods = [p ** e for p, e in f]
        for t in range(15):
            r5 = B[t] % 5 + 5 * (digs[S5b.index(t)] if t in S5b else 0)
            if rng.random() < 0.04: r5 = rng.randrange(25)
            if 125 in mods: r5 += 25 * rng.randrange(5)
            B[t] = rb.crt([r5 if p == 5 else B[t] % (p ** e) for p, e in f], mods)
        return B, n, "eqdeep level 2"
    other_primes(cl, rng, 0.9)
    n = rng.choice([75075, 75075, 225225, 45045, 105105, 525, 5775])
    return rb.build(n, 15, cl, rng), n, "eqdeep"
def fam_y7alt(rng):
    # |Y_7| = 20 without the heavy structure of 7: D has ((5,4,1^5);0) at 7, the class of four single at 5
    T4 = rng.sample(C, 4)
    restD = [t for t in range(14) if t not in T4]
    rng.shuffle(restD)
    T5 = restD[:5]; S = restD[5:]
    cls7 = [list(T5), list(T4)] + [[t] for t in S]
    r = rng.random()
    if r < 0.8:
        for c in cls7:
            if u1 in c: c.append(u2)
    else:
        rng.choice(cls7).append(u2)
    S5 = T4 if rng.random() < 0.8 else rng.sample(range(15), 4)
    cl = {3: [C, [u1], [u2]], 7: cls7, 5: [[t for t in range(15) if t not in S5]] + [[t] for t in S5]}
    other_primes(cl, rng, 0.8)
    n = rng.choice([15015]*4 + [1155, 105, 525, 735, 75075])
    return rb.build(n, 15, cl, rng), n, "y7alt"
def fam_y11(rng):
    # Y_11 beside the heavy structure of 5: D has ((4,1^10);0) at 11, the class of four single at 5
    T = rng.sample(range(14), 4) if rng.random() < 0.25 else rng.sample(C, 4)
    cls11 = [list(T)] + [[t] for t in range(14) if t not in T]
    r = rng.random()
    if r < 0.8:
        for c in cls11:
            if u1 in c: c.append(u2)
    else:
        rng.choice(cls11).append(u2)
    S5 = T if rng.random() < 0.8 else rng.sample(range(15), 4)
    cl = {3: [C, [u1], [u2]], 11: cls11, 5: [[t for t in range(15) if t not in S5]] + [[t] for t in S5]}
    other_primes(cl, rng, 0.8)
    n = rng.choice([15015]*4 + [165, 2145, 1155, 75075, 165165])
    return rb.build(n, 15, cl, rng), n, "y11"
def fam_y5(rng):
    # Y_5: D with (4,4,2,2,2) or (6,2,2,2,2) at 5 and u_2 beside u_1
    sizes = rng.choice([[4,4,2,2,2],[6,2,2,2,2],[4,4,2,2,2],[6,2,2,2,2],[4,2,2,2,2,2],[8,2,2,1,1]])
    perm = rng.sample(range(14), 14)
    cls5 = rb.cut(perm, sizes)
    if len(cls5) > 5: cls5 = cls5[:4] + [cls5[4] + cls5[5]]
    if rng.random() < 0.85:
        for c in cls5:
            if u1 in c: c.append(u2)
    else:
        rng.choice(cls5).append(u2)
    cl = {3: [C, [u1], [u2]], 5: cls5}
    other_primes(cl, rng, 0.8)
    n = rng.choice([15015]*3 + [105, 15, 75, 1155, 75075, 525])
    return rb.build(n, 15, cl, rng), n, "y5"
def fam_main(rng):
    cl = {3: [C, [u1], [u2]]}
    other_primes(cl, rng, 0.55)
    n = rng.choice([15015]*4 + [1155, 105, 45045, 75075, 105105, 5005*3*11, 15015*13])
    return rb.build(n, 15, cl, rng), n, "main"
def fam_h7(rng):
    # heavy at 7 with u_1, u_2 in T_7 and the nine elements A' laid out at 5 in many ways (near misses of (E7))
    S7 = rng.sample(C, 6)
    T7 = [t for t in range(15) if t not in S7]
    A1 = [t for t in T7 if t != u2]
    sizes = rng.choice([[5,1,1,1,1],[5,1,1,1,1],[3,3,1,1,1],[3,1,1,1,1,2],[4,2,1,1,1],[1,1,1,1,1,4]])
    perm = rng.sample(A1, 8) + [None]
    # A' = A1 + b0: place b0 at a random position among the nine
    b0 = S7[0]
    nine = A1 + [b0]; rng.shuffle(nine)
    cls = rb.cut(nine, sizes)
    if len(cls) > 5: cls = cls[:4] + [cls[4] + cls[5]]
    def cof(t):
        for j, c in enumerate(cls):
            if t in c: return j
    # the other single elements of 7 beside b0 (mostly), u2 beside u1 (mostly)
    for t in S7[1:]:
        (cls[cof(b0)] if rng.random() < 0.9 else rng.choice(cls)).append(t)
    (cls[cof(u1)] if rng.random() < 0.85 else rng.choice(cls)).append(u2)
    cl = {3: [C, [u1], [u2]], 7: [T7] + [[t] for t in S7], 5: cls}
    other_primes(cl, rng, 0.8)
    n = rng.choice([15015]*3 + [105, 525, 1155, 75075, 735])
    return rb.build(n, 15, cl, rng), n, "h7"
def fam_y7pair(rng):
    # |Y_7| = 20 with (8,2,1^5) at 7: D has ((8,1^6);0), u_1 one of its single elements, u_2 beside u_1
    T = rng.sample(C, 8)
    cls7 = [list(T), [u1, u2]] + [[t] for t in C if t not in T]
    S5 = rng.sample(T, 4) if rng.random() < 0.8 else rng.sample(range(15), 4)
    cl = {3: [C, [u1], [u2]], 7: cls7, 5: [[t for t in range(15) if t not in S5]] + [[t] for t in S5]}
    other_primes(cl, rng, 0.8)
    n = rng.choice([15015]*4 + [1155, 105, 525, 75075])
    return rb.build(n, 15, cl, rng), n, "y7pair"
FAM = dict(eq=fam_eq, eqdeep=fam_eqdeep, y7alt=fam_y7alt, y11=fam_y11, y5=fam_y5, main=fam_main, h7=fam_h7, y7pair=fam_y7pair)
t0 = time.time(); it = 0
while time.time() - t0 < secs:
    f = fams[it % len(fams)]; it += 1
    B, n, tag = FAM[f](rng)
    kind = f
    if rng.random() < 0.3 and f != "eq":
        B = rb.perturb(B, n, rng, rng.choice([1, 1, 2])); kind = f + " perturbed"
    try:
        rb.analyse15(B, n, st, st14, kind)
        rb.bump(st, "15:modulus %d" % n)
        if f == "eq": rb.bump(st, "15:eq types done" )
    except rb.Fail as e:
        fails.append(str(e)); rb.bump(st, "FAILURES")
        if len(fails) > 200: break
res = dict(seed=seed, seconds=round(time.time() - t0, 1), families=fams, eq_types=len(TYPES), stats15=dict(sorted(st.items())), stats14=dict(sorted(st14.items())), failures=fails[:50], n_failures=len(fails))
json.dump(res, open(out, "w"), indent=1)
print(json.dumps(res, indent=1))
