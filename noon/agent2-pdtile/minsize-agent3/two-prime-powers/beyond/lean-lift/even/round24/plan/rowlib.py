"""Second map: the placements of the two pairs in a heavy list, as functions (the arithmetic of row24.py).
usage: import rowlib"""
from math import comb
T = 335920; TARGET = 3206110 - comb(24, 12)
N24 = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936, (12,4,4,2,2): 28552,
       (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984, (8,6,6,2,2): 27256, (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (10,8,2,2,2): 26696}
U22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234, (8,8,2,2,2): 6786,
       (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7128}
NH22 = 5174
def u22(lst):
    l = tuple(sorted(lst, reverse=True))
    return (U22[l], l) if (len(l) == 5 and all(x > 0 and x % 2 == 0 for x in l)) else (NH22, None)
def pure(sizes):
    tot = 0
    for s in range(-max(sizes), max(sizes) + 1):
        if s == 0: continue
        p = 1
        for c in sizes:
            if (c + s) % 2 or abs(s) > c: p = 0; break
            p *= comb(c, (c + s) // 2)
        tot += p
    return tot
def s5_inside(L, c):
    s = L[c]; tot = 0
    for u in range(-s, s + 1):
        if u == 0: continue
        p = 1
        for k, sk in enumerate(L):
            if k == c: continue
            if (sk + u) % 2 or abs(u) > sk: p = 0; break
            p *= comb(sk, (sk + u) // 2)
        if not p: continue
        for tau in (2, -2):
            x = s - 4 + u + tau
            if x % 2 == 0 and 0 <= x // 2 <= s - 4: tot += comb(s - 4, x // 2) * p
    return tot
def placements(L):
    """list of (kind, name, S by U22, |Z| may be with it, part of S at 5 by hand or None, list of C or None); kind: 'alpha' (P u P' a class of four), 'in' (both inside one class), 'two' (inside two classes), 'split'"""
    n = N24[L]; out = []
    sizes = sorted(set(L), reverse=True)
    def idx(s, skip=()):
        for k, x in enumerate(L):
            if x == s and k not in skip: return k
    for sa in sizes:
        a = idx(sa)
        if sa >= 4:
            Lc = list(L); Lc[a] -= 4; La = list(L); La[a] -= 2
            S = u22(La)[0]
            if sa == 4: out.append(('alpha', 'P ∪ P′ a class of four', S, (TARGET - T - n - S) // 4, pure(La), tuple(sorted(Lc, reverse=True))))
            else: out.append(('in', 'both pairs inside one class of %d' % sa, S, (TARGET - T - n - S) // 4, s5_inside(L, a), tuple(sorted(Lc, reverse=True))))
        for sb in sizes:
            if sb > sa: continue
            b = idx(sb, skip=(a,))
            if b is None: continue
            La = list(L); La[b] -= 2; La2 = list(L); La2[a] -= 2; Lc = list(L); Lc[a] -= 2; Lc[b] -= 2
            S = min(u22(La)[0], u22(La2)[0])
            out.append(('two', 'the pairs inside two classes, of %d and of %d' % (sa, sb), S, (TARGET - T - n - S) // 4, 0, tuple(sorted(Lc, reverse=True))))
    out.append(('split', 'a pair with its two elements in two classes', NH22, (TARGET - T - n - NH22) // 4, None, None))
    return out
