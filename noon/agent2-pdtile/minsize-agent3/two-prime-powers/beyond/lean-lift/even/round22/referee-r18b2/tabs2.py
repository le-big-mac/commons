# tabs2.py -- Li(u), Lh(u) of Lemma F22 (F.4) (ii) from the text's definitions, and the numbers of Lemma S22 (III)
# (the largest 2*(128 + Li + Lh) over the lists u that are one of the six lists less one element in each of two classes).
from itertools import product
from math import comb


def Cs(r, w):
    if abs(w) > r or (r + w) % 2:
        return 0
    return comb(r, (r + w) // 2)


def Li(u):
    tot = 0
    ranges = [range(-r, r + 1, 2) for r in u]
    for sig in product(*ranges):
        if sum(sig) == 0:
            continue
        ok = True
        for a in range(5):
            for b in range(a + 1, 5):
                r = u[a] + u[b]
                d = abs(sig[a] - sig[b])
                if r % 2 == 0 and r <= 12:
                    if d != 0:
                        ok = False
                elif r % 2 == 1 and r <= 11:
                    if not (d == 7 or (d == 11 and r > 9)):
                        ok = False
        if ok:
            w = 1
            for r, s in zip(u, sig):
                w *= Cs(r, s)
            tot += w
    return tot


def Lh(u):
    opts = []
    for r in u:
        if r == 5:
            o = [(5, 1, True), (-5, 1, True)]
        elif r == 7:
            o = [(5, 3, True), (-5, 3, True), (7, 1, False), (-7, 1, False)]
        elif r % 2 == 0:
            o = [(0, Cs(r, 0), False)]
        else:
            o = []
        opts.append(o)
    tot = 0
    for ch in product(*opts):
        if not any(c[2] for c in ch):
            continue
        if sum(c[0] for c in ch) == 0:
            continue
        w = 1
        for c in ch:
            w *= c[1]
        tot += w
    return tot


SIX = [(6, 4, 4, 4, 4), (8, 4, 4, 4, 2), (6, 6, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (8, 8, 2, 2, 2)]
TEXT = {(5, 3, 4, 4, 4): (10, 0), (6, 3, 3, 4, 4): (12, 0), (5, 5, 4, 4, 2): (32, 144), (6, 5, 5, 2, 2): (30, 160),
        (7, 5, 4, 2, 2): (56, 240), (7, 7, 2, 2, 2): (114, 336), (6, 6, 6, 1, 1): (2, 0)}
TEXT3 = dict(zip(SIX, [280, 256, 608, 636, 848, 1156]))
diff = []
seen = {}
for s in SIX:
    worst = 0
    for a in range(5):
        for b in range(a + 1, 5):
            u = list(s)
            u[a] -= 1
            u[b] -= 1
            key = tuple(sorted(u, reverse=True))
            if key not in seen:
                seen[key] = (Li(tuple(u)), Lh(tuple(u)))
            li, lh = seen[key]
            worst = max(worst, 2 * (128 + li + lh))
    ok = worst == TEXT3[s]
    print(('ok   ' if ok else 'DIFF ') + 'S22 (III) for %s: mine %d, text %d' % (s, worst, TEXT3[s]))
    if not ok:
        diff.append(s)
for key in sorted(seen, reverse=True):
    li, lh = seen[key]
    t = TEXT.get(key, (0, 0))
    # the text names its lists in its own order of sizes; compare as sorted lists
    tt = None
    for k2, v in TEXT.items():
        if tuple(sorted(k2, reverse=True)) == key:
            tt = v
    if tt is None:
        tt = (0, 0)
    ok = (li, lh) == tt
    print(('ok   ' if ok else 'DIFF ') + 'u = %s: Li %d, Lh %d (text %s)' % (key, li, lh, tt))
    if not ok:
        diff.append(key)
print('lists u: %d; DIFFERENCES: %s' % (len(seen), diff if diff else 'none'))
