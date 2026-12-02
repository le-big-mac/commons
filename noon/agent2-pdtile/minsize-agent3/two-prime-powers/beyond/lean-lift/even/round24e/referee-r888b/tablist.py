# Referee's recomputation of the table by heavy list of part 3 (6) (the author's s888.out): the bound W for every way k.
from lib888 import a_num, Q, LARGE, lst, add
N24 = [((6, 6, 4, 4, 4), 30928), ((8, 4, 4, 4, 4), 30784), ((10, 4, 4, 4, 2), 29800), ((6, 6, 6, 4, 2), 29056), ((8, 6, 4, 4, 2), 28936),
       ((12, 4, 4, 2, 2), 28552), ((10, 6, 4, 2, 2), 28216), ((14, 4, 2, 2, 2), 27616), ((16, 2, 2, 2, 2), 26984), ((8, 6, 6, 2, 2), 27256),
       ((8, 8, 4, 2, 2), 27144), ((12, 6, 2, 2, 2), 27096), ((10, 8, 2, 2, 2), 26696)]
def rows(total, caps):
    if len(caps) == 1:
        if total <= caps[0]:
            yield (total,)
        return
    for x in range(min(total, caps[0]) + 1):
        for rest in rows(total - x, caps[1:]):
            yield (x,) + rest
def kind(s):
    if lst(s) in LARGE:
        return "L"
    if 16 in s:
        return "I"
    return "O"
def pb(kj, kl, km):
    # the bound of the lemma for the pairs of N'(A_jl) x N'(A_jm) with one part on X_j
    t1 = kind(add(kj, kl)); t2 = kind(add(kj, km))
    if t1 != "L" and t2 == "L":
        kl, km, t1, t2 = km, kl, t2, t1
    if t1 == "L" and t2 == "L":
        return Q(kj, kl, km) + 8 * min(a_num(kj, km) + 8, 68) + 8 * a_num(kj, kl)
    if t1 == "L":
        n5 = LARGE[lst(add(kj, kl))]; a = a_num(kj, kl)
        return min(96 * (a + 8), 48 * (n5 + 8)) if t2 == "O" else min(136 * (a + 8), 68 * (n5 + 8))
    assert not (t1 == "I" and t2 == "I")
    return 96 * 68 if "I" in (t1, t2) else 96 * 48
for L, nb in N24:
    n = 0; nl = 0; best = -1; bl = (-1, None); cases = set()
    for k1 in rows(8, L):
        r1 = tuple(a - b for a, b in zip(L, k1))
        for k2 in rows(8, r1):
            k3 = tuple(a - b for a, b in zip(r1, k2))
            n += 1
            kinds = (kind(add(k1, k2)), kind(add(k1, k3)), kind(add(k2, k3)))
            W = pb(k1, k2, k3) + pb(k2, k1, k3) + pb(k3, k1, k2)
            best = max(best, W)
            if "L" in kinds or "I" in kinds:
                nl += 1
                if W > bl[0]:
                    bl = (W, (k1, k2, k3, kinds))
                if kinds.count("L") == 0:
                    cases.add("I without L")
            else:
                assert W == 13824
            assert W <= 13824 and W + nb <= 48544
    print(L, "| ways", n, "| with a large union or a union inside one class", nl, "| largest W", best, "| largest among those", bl, "|", sorted(cases))
