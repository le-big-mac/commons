# Referee (second look): Tool 1's numbers for one level of 5, own code.
# A structure = a multiset of full groups (five positive sizes, of one parity each) and R other elements.
# number(all) = sum over the common sums (s_1..s_k) of prod C(r, (r+s_j)/2), times Z(R); "outside F_0": sum of s_j != 0.
from math import comb
from itertools import product, combinations_with_replacement
from collections import Counter

def parts5(n):
    out = []
    def rec(k, rem, mx, cur):
        if k == 0:
            if rem == 0: out.append(tuple(cur))
            return
        for a in range(min(rem - (k - 1), mx), 0, -1):
            rec(k - 1, rem - a, a, cur + [a])
    rec(5, n, n, [])
    return [p for p in out if len({x % 2 for x in p}) == 1]

def Z(R): return comb(R, R // 2) if R % 2 == 0 else 0

def number(groups, R, outside=True):
    tot = 0
    ranges = [range(-min(g), min(g) + 1, 2) for g in groups]
    for ss in product(*ranges):
        if outside and sum(ss) == 0: continue
        pr = 1
        for g, s in zip(groups, ss):
            for r in g: pr *= comb(r, (r + s) // 2)
        tot += pr
    return tot * Z(R)

def structures(m):
    allg = [p for n in range(5, m + 1) for p in parts5(n)]
    out = []
    for k in range(1, m // 5 + 1):
        for gs in combinations_with_replacement(allg, k):
            tot = sum(sum(g) for g in gs)
            if tot <= m: out.append((tuple(sorted(gs, reverse=True)), m - tot))
    return out

def evenparts(n, mn=1):
    # partitions of n into even parts; returns list of tuples
    out = []
    def rec(rem, mx, cur):
        if rem == 0: out.append(tuple(cur)); return
        for a in range(min(rem, mx), 1, -2):
            rec(rem - a, a, cur + [a])
    rec(n, n if n % 2 == 0 else n - 1, [])
    return out

S = structures(22)
print("twenty-two: structures with at least one full group, each of one parity:", len(S))
cases = Counter(); mx = Counter(); e3 = []
for gs, R in S:
    num = number(gs, R)
    k = len(gs)
    par = [g[0] % 2 for g in gs]
    if k == 1 and par[0] == 0 and R == 0: c = "heavy"
    elif k == 1 and par[0] == 0:
        g = gs[0]
        if g[0] + g[-1] <= 12:
            c = "E3"
            T = 0
            if (g, R) in (((10,4,2,2,2), 2), ((10,2,2,2,2), 4), ((4,2,2,2,2), 10)): T = 192
            if (g, R) == ((2,2,2,2,2), 12): T = 256
            if 10 in g or 12 in g or R >= 10: assert T > 0, (g, R)
            e3.append((num + T + 514, num, T, g, R))
        else: c = "one even full group, largest + least > 12: " + str((g, R))
    elif k == 1: c = "one odd full group"
    elif k == 2 and par == [1, 1] and R == 0:
        c = "(vi)" if set(gs) == {(13,1,1,1,1), (1,1,1,1,1)} else "E2"
    elif (set(gs), R) == ({(1,1,1,1,1), (11,1,1,1,1)}, 2) and k == 2: c = "E4"
    elif gs == ((1,1,1,1,1), (1,1,1,1,1)) and R == 12: c = "E5"
    else: c = "left (at least two full groups)"
    cases[c] += 1; mx[c] = max(mx[c], num)
for c in sorted(cases): print("   ", c, ": structures", cases[c], "; largest number of Tool 1 outside F_0:", mx[c])
print("    total", sum(cases.values()))
e3.sort(reverse=True)
print("    E3, Tool 1 + T + 514 from the top:", [(a, g, R) for a, b, t, g, R in e3[:7]])
left = sorted([(number(gs, R), gs, R) for gs, R in S if len(gs) >= 2 and not (len(gs) == 2 and R == 0 and gs[0][0] % 2 == 1 and gs[1][0] % 2 == 1)], reverse=True)
print("    at least two full groups, not (two odd groups that are all of B), from the top:", left[:6])
print("    sums: 1512 + 2540 + 432 =", 1512 + 2540 + 432, "; 1008 + 2540 + 432 =", 1008 + 2540 + 432, "; 3432 + 432 =", 3432 + 432, "; 4100 + 514 =", 4100 + 514, "; 2772 + 514 =", 2772 + 514, "; 3552 + 2540 + 432 =", 3552 + 2540 + 432, "; 2772 + 2540 + 432 =", 2772 + 2540 + 432)

for m in (7, 12, 14, 15, 17):
    Sm = structures(m)
    full = sorted([(number(gs, R, outside=False), gs, R) for gs, R in Sm], reverse=True)
    nofull = sorted([(eval("*".join(str(comb(a, a // 2)) for a in p)) if p else 1, p) for p in evenparts(m)], reverse=True) if m % 2 == 0 else []
    print(m, "elements, all signings bad at 5^i: with a full group, from the top:", full[:4])
    if nofull: print("    no full group: one class", nofull[0], "; at least two classes:", [x for x in nofull if len(x[1]) >= 2][:2])

# Tool B's numbers at 7 for twenty-two elements, R = 0 (a full group with a single element that is all of B)
n = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 126, 13: 1733, 14: 462, 15: 6503, 16: 1716}
def parts7(nn):
    out = []
    def rec(k, rem, mx, cur):
        if k == 0:
            if rem == 0: out.append(tuple(cur))
            return
        for a in range(min(rem - (k - 1), mx), 0, -1): rec(k - 1, rem - a, a, cur + [a])
    rec(7, nn, nn, [])
    return out
tb = []
for p in parts7(22):
    if 1 not in p: continue
    v = 2
    for r in p:
        if r >= 2: v *= n[r]
    tb.append((v, p))
tb.sort(reverse=True)
print("Tool B, ((sizes); 0) with a single element, twenty-two, from the top:", tb[:9])
