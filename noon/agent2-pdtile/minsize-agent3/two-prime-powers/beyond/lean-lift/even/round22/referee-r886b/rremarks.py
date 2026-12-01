# Referee's recomputation of the numbers of T14's Remark N14' and T16's Remark N16'.
# (1) the largest number of signings of m' elements that are bad at one power 5^i: by (F1) with x = 1 a signing is
#     bad at 5^i exactly if every group at level i has five equal sums; so the number is the product over the groups
#     of g(sizes) = sum over s of prod_c p(k_c, s); the largest value over all lists of groups, by recursion.
# (2) the products 2 * prod tau(r_t) * rho(R) over the structures of case (C) for fourteen and sixteen elements.
from math import comb
from itertools import combinations_with_replacement
from functools import lru_cache

def p(k, s):
    if abs(s) > k or (k + s) % 2:
        return 0
    return comb(k, (k + s) // 2)

def g(sizes):
    return sum(_prod(p(k, s) for k in sizes) for s in range(-max(sizes), max(sizes) + 1))

def _prod(it):
    r = 1
    for x in it:
        r *= x
    return r

def groups(t):
    """the lists of five sizes (non-increasing, zeros allowed) with sum t"""
    out = []
    def rec(rest, cap, acc):
        if len(acc) == 5:
            if rest == 0:
                out.append(tuple(acc))
            return
        for k in range(min(rest, cap), -1, -1):
            rec(rest - k, k, acc + [k])
    rec(t, t, [])
    return out

@lru_cache(None)
def best(m):
    if m == 0:
        return (1, ())
    b = (0, ())
    for t in range(1, m + 1):
        for sz in groups(t):
            v = g(sz)
            if v == 0:
                continue
            w, lst = best(m - t)
            if v * w > b[0]:
                b = (v * w, (sz,) + lst)
    return b

for m in (5, 7, 9, 11):
    print("the largest number of signings of", m, "elements bad at one power of 5:", best(m))
b7, b9, b11 = best(7)[0], best(9)[0], best(11)[0]
assert (b7, b9, b11) == (6, 20, 70)

# case (C): one full group G of 7 with a single element; parts r >= 3; R elements outside in subclasses of sizes
# other than 1 and 3.  tau(r) = signings of T (r elements) for a given sign v of the single elements;
# sub(k) = signings of an outside subclass of k elements.
def table(new):
    tau = {3: 3, 4: 1, 5: 10, 6: (b7 // 2 if new else 4), 7: 35, 8: (b9 // 2 if new else 13), 10: (b11 // 2 if new else 46)}
    sub = {2: 2, 4: 6, 5: 2, 6: 20, 7: (b7 if new else 8), 9: (b9 if new else 26)}
    @lru_cache(None)
    def rho(R, cap=99):
        if R == 0:
            return 1
        bst = 0
        for k in sub:
            if k <= R and k <= cap:
                bst = max(bst, sub[k] * rho(R - k, k))
        return bst
    return tau, rho

for m in (14, 16):
    for new in (False, True):
        tau, rho = table(new)
        rows = []
        for j in range(0, 7):
            for parts in combinations_with_replacement(sorted(tau), j):
                G = 7 - j + sum(parts)
                R = m - G
                if R < 0 or R in (1, 3):
                    continue
                if rho(R) == 0 and R > 0:
                    continue
                rows.append((2 * _prod(tau[r] for r in parts) * rho(R), tuple(sorted(parts, reverse=True)), R))
        rows.sort(reverse=True)
        print(m, "elements,", "the remark's numbers" if new else "the lemma's numbers as returned", ":", len(rows), "structures; products:", [r[0] for r in rows])
        print("    largest:", rows[0], " the four largest:", rows[:4])
print("fourteen: N_5 empty: 20 + 2 =", 20 + 2, "; sixteen: 16 + 70 + 8 + 2 =", 16 + 70 + 8 + 2)
