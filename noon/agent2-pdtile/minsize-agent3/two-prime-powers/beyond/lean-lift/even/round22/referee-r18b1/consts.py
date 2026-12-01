# Referee: Li, Lh, pure, Q from the statements (the same functions as in nums.py, without printing)
import itertools
from rl import comb_sum as C

def pure(s):
    tot = 0
    for w in range(-8, 9):
        if w == 0: continue
        p = 1
        for r in s: p *= C(r, w)
        tot += p
    return tot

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
