# Exact counts against the pieces of the rules as this folder's program has them (T24's rules for even sizes, the
# planner's odd rules, rule D, the rule for os), for multisets with repeated elements on small odd moduli.
# Every signing, every divisor; a sum of roots of unity is taken to vanish below 1e-7 in absolute value.
# usage: test_rules.py SEED TRIALS
import sys, random
import numpy as np
seed, trials = int(sys.argv[1]), int(sys.argv[2])
sys.argv = ['rulesrun9.py', '30', 'nu:0.0116:text+D']
exec(open('rulesrun9.py').read().split('print(f"MODE')[0])
assert DPLUS
random.seed(seed)
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
fails = 0; done = {}; tight = {}; nonzero = {}; ratio = {}
def chk(name, actual, bound, info):
    global fails
    done[name] = done.get(name, 0) + 1
    if actual > 0: nonzero[name] = nonzero.get(name, 0) + 1
    if bound > 0 and actual / bound > ratio.get(name, 0): ratio[name] = actual / bound
    if actual == bound and actual > 0: tight[name] = tight.get(name, 0) + 1
    if actual > bound:
        fails += 1; print("FAIL", name, actual, ">", bound, info)
for trial in range(trials):
    n = random.choice([45, 135, 105, 315, 225, 405, 945, 63, 189, 1155])
    m = random.choice([9, 10, 11, 12, 13, 14])
    k = random.randint(2, 7)
    pool = random.sample(range(n), k)
    B = sorted(random.choice(pool) for _ in range(m))
    a3 = v3(n)
    j0 = None
    for j in range(1, a3 + 1):
        if len(set(b_ % 3 ** j for b_ in B)) > 1: j0 = j; break
    S = ((np.arange(2 ** m)[:, None] >> np.arange(m)) & 1) * 2 - 1
    sums = S.sum(axis=1)
    arrB = np.array(B)
    badN = np.zeros(2 ** m, bool); badII = np.zeros(2 ** m, bool); badIII = np.zeros(2 ** m, bool)
    for d in range(1, n + 1):
        if n % d: continue
        hit = np.abs(S @ np.exp(2j * np.pi * arrB / d)) < 1e-7
        if j0 is None or v3(d) < j0: badN |= hit          # by Lemma T such a signing is bad at the part prime to 3
        elif v3(d) == j0: badII |= hit
        else: badIII |= hit
    # N by its definition: bad at some e prime to 3
    Ndef = np.zeros(2 ** m, bool)
    for d in range(1, n + 1):
        if n % d == 0 and d % 3: Ndef |= np.abs(S @ np.exp(2j * np.pi * arrB / d)) < 1e-7
    chk("Lemma T: bad below the split level lies in N", int((badN & ~Ndef).sum()), 0, (n, B))
    F0 = sums == 0
    info = (n, B)
    if m % 2 == 0: chk("N' <= NP(m)", int((Ndef & ~F0).sum()), NP[m], info)
    else: chk("N <= NU(m)", int(Ndef.sum()), NU[m], info)
    if j0 is None: continue
    cls = {}
    for i, b_ in enumerate(B): cls.setdefault(b_ % 3 ** j0, []).append(i)
    parts = sorted(cls.values(), key=len, reverse=True)
    sizes = tuple(len(p_) for p_ in parts)
    psum = [S[:, p_].sum(axis=1) for p_ in parts]
    bad = badN | badII | badIII | Ndef
    if len(parts) == 2:
        a, c = sizes
        chk("two classes: II in N", int((badII & ~Ndef).sum()), 0, info)
        if m % 2 == 1: chk("odd, two classes: III <= b(a)b(c)", int(badIII.sum()), b[a] * b[c], info)
        elif a % 2 == 0: chk("even, two even classes: III \\ F0 (R2)", int((badIII & ~F0).sum()), b[a] * b[c] - Zr[a] * Zr[c], info)
        else: chk("even, two odd classes: III \\ F0 (R3)", int((badIII & ~F0).sum()), PP(a, c), info)
        continue
    x, y, z = sizes
    eq = (psum[0] == psum[1]) & (psum[1] == psum[2])
    par = [t % 2 for t in sizes]
    if z == 1:
        chk("(R5): II with a class of one", int(badII.sum()), NU[x + 1] * NU[y + 1] // 2, info)
        chk("class of one: III empty", int(badIII.sum()), 0, info)
    if par[0] == par[1] == par[2]:
        Eb = E_sum(x, y, z)
        if m % 2 == 0:
            chk("three even classes: E exact", int((eq & ~F0 & ~badII).sum()), 0, info)
            chk("three even classes: S' with rule D", int((badII & ~F0 & ~eq).sum()), S_prime(x, y, z), info)
            chk("three even classes: III \\ F0 (R2)", int((badIII & ~F0).sum()), b[x] * b[y] * b[z] - Zr[x] * Zr[y] * Zr[z], info)
        else:
            chk("three odd classes: equal sums are bad", int((eq & ~badII).sum()), 0, info)
            chk("three odd classes: E count", int(eq.sum()), Eb, info)
            chk("three odd classes: S' with rule D", int((badII & ~eq).sum()), S_prime(x, y, z), info)
            chk("three odd classes: III <= prod b", int(badIII.sum()), b[x] * b[y] * b[z], info)
            other = bad & (np.abs(sums) != 3)
            chk("odd: os of the row", int(other.sum()), NU[m] + b[x] * b[y] * b[z] + E_sum(x, y, z, only=set(range(3, z + 1, 2))) + S_prime(x, y, z), info)
        dif = (psum[0] != psum[1]) & (psum[1] != psum[2]) & (psum[0] != psum[2])
        chk("rule D alone: three different sums", int((badII & dif).sum()),
            min(NP[x + y] * 2 ** z, NP[x + z] * 2 ** y, NP[y + z] * 2 ** x), info)
    elif z > 1:
        o = [i for i in range(3) if par[i] != par[(i + 1) % 3] and par[i] != par[(i + 2) % 3]][0]
        rest = [i for i in range(3) if i != o]
        chk("mixed parities: II by (R6), (R6'')", int(badII.sum()), R6(sizes[o], sizes[rest[0]], sizes[rest[1]]), info)
        if m % 2 == 1: chk("odd, mixed: III <= prod b", int(badIII.sum()), b[x] * b[y] * b[z], info)
        else:
            chk("even, mixed: III \\ F0 (R6)", int((badIII & ~F0).sum()),
                Zr[sizes[o]] * PP(sizes[rest[0]], sizes[rest[1]]) + O(sizes[o]) * b[sizes[rest[0]]] * b[sizes[rest[1]]], info)
    if m % 2 == 1: chk("odd: all bad <= b(m)", int(bad.sum()), b[m], info)
    else: chk("even: bad \\ F0 <= O(m)", int((bad & ~F0).sum()), O(m), info)
print(f"seed {seed}, {trials} multisets: failures {fails}")
for name in sorted(done): print(f"  {name}: {done[name]} cases, count not 0 in {nonzero.get(name, 0)}, largest count/bound {ratio.get(name, 0):.3f}, bound met with equality (and not 0) in {tight.get(name, 0)}")
