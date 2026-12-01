# Referee: the constants of Lemma F22 (F.3), (F.4), Lemma S22, from the statements.
import itertools
from rl import comb_sum as C

six = [(6,4,4,4,4),(8,4,4,4,2),(6,6,4,4,2),(6,6,6,2,2),(8,6,4,2,2),(8,8,2,2,2)]
five20 = [(4,4,4,4,4),(6,4,4,4,2),(6,6,4,2,2),(8,4,4,2,2),(8,6,2,2,2)]

def pure(s):
    tot = 0
    for w in range(-8, 9):
        if w == 0: continue
        p = 1
        for r in s: p *= C(r, w)
        tot += p
    return tot

print("pure, six lists:", [pure(s) for s in six], "claimed 7692, 7168, 7200, 6750, 6720, 6272")
print("pure, twenty:", [pure(s) for s in five20], "claimed 2050, 1920, 1800, 1792, 1680")

def Q(s, a):
    tot = 0
    for w in range(-8, 9):
        if w == 0: continue
        for tau in (2, -2):
            p = C(s[a] - 4, w + tau)
            for t in range(5):
                if t != a: p *= C(s[t], w)
            tot += p
    return tot

for s in six:
    seen = {}
    for a in range(5):
        if s[a] >= 4 and s[a] not in seen:
            seen[s[a]] = Q(s, a)
    print("Q", s, {k: (v, v + 128) for k, v in seen.items()})

# brute force of Q for one case, by listing signings of the row: (6,4,4,4,4), a = class of six and class of four
def Qbrute(s, a):
    # count signings eps of B (classes s; P u P' = four chosen elements of class a) with: sign tau/2 on P u P',
    # sums w != 0 on the classes t != a, sum w + tau on the rest of class a
    tot = 0
    rest = s[a] - 4
    for tau in (2, -2):
        for sig in itertools.product((1, -1), repeat=sum(s) - 4):
            pos = 0
            sums = []
            for t in range(5):
                r = s[t] if t != a else rest
                sums.append(sum(sig[pos:pos + r])); pos += r
            w = sums[(a + 1) % 5]
            if w == 0: continue
            if all(sums[t] == w for t in range(5) if t != a) and sums[a] == w + tau:
                tot += 1
    return tot
print("Q brute (6,4,4,4,4) a=six:", Qbrute((6,4,4,4,4), 0), " a=four:", Qbrute((6,4,4,4,4), 1))

def Li(u):
    tot = 0
    rng = [range(-r, r + 1, 2) for r in u]
    for sg in itertools.product(*rng):
        if sum(sg) == 0: continue
        ok = True
        for a in range(5):
            for b in range(a + 1, 5):
                r = u[a] + u[b]
                dlt = abs(sg[a] - sg[b])
                if r % 2 == 0:
                    if r <= 12 and dlt != 0: ok = False
                else:
                    if r <= 9 and dlt != 7: ok = False
                    elif r == 11 and dlt not in (7, 11): ok = False
                if not ok: break
            if not ok: break
        if ok:
            p = 1
            for r, w in zip(u, sg): p *= C(r, w)
            tot += p
    return tot

def Lh(u):
    # per class: list of (type, sum, number of signings)
    opts = []
    for r in u:
        o = []
        if r == 5:
            o += [("h", 5, 1), ("h", -5, 1)]
        if r == 7:
            o += [("h", 5, 3), ("h", -5, 3), ("s", 7, 1), ("s", -7, 1)]
        if r % 2 == 0:
            o += [("e", 0, C(r, 0))]
        opts.append(o)
    tot = 0
    for ch in itertools.product(*opts):
        if not any(c[0] == "h" for c in ch): continue
        if sum(c[1] for c in ch) == 0: continue
        p = 1
        for c in ch: p *= c[2]
        tot += p
    return tot

claimed = {(5,3,4,4,4): (10,0), (6,3,3,4,4): (12,0), (5,5,4,4,2): (32,144), (6,5,5,2,2): (30,160),
           (7,5,4,2,2): (56,240), (7,7,2,2,2): (114,336), (6,6,6,1,1): (2,0)}
allu = {}
for s in six:
    best = 0
    us = set()
    for a in range(5):
        for b in range(a + 1, 5):
            u = list(s); u[a] -= 1; u[b] -= 1
            us.add(tuple(sorted(u, reverse=True)))
    for u in sorted(us):
        li, lh = Li(u), Lh(u)
        allu[u] = (li, lh)
        best = max(best, 2 * (128 + li + lh))
    print("(III)", s, "largest 2(128+Li+Lh) =", best, " lists:", {u: allu[u] for u in sorted(us)})
print("claimed (III): 280, 256, 608, 636, 848, 1156")
for u, (li, lh) in sorted(allu.items()):
    key = None
    for cu in claimed:
        if tuple(sorted(cu, reverse=True)) == u: key = cu
    cl = claimed[key] if key else (0, 0)
    print("u", u, "Li, Lh =", (li, lh), "claimed", cl, "OK" if (li, lh) == cl else "DIFFERS")
print("number of lists u:", len(allu))
