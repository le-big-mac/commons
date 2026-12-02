# Referee h24b: my generator of the multisets of full groups, held against U20's refereed count at twenty-two
# (197 structures in U20's form: a multiset of full groups, each of one parity, with R other elements; 10 heavy;
#  19 with one even full group and other elements; 33 two odd full groups that are all of B; 60 with one odd full group).
import sys
from collections import Counter

def parts(n, k, mx=None):
    if mx is None:
        mx = n
    if k == 0:
        if n == 0:
            yield ()
        return
    for first in range(min(mx, n - (k - 1)), 0, -1):
        if first * k < n:
            break
        for rest in parts(n - first, k - 1, first):
            yield (first,) + rest

def coarse(M):
    FULL = [p for tot in range(5, M + 1) for p in parts(tot, 5) if len({x % 2 for x in p}) == 1]
    out = []
    def rec(start, chosen, tot):
        if chosen:
            out.append((tuple(chosen), M - tot))
        for j in range(start, len(FULL)):
            s = sum(FULL[j])
            if tot + s <= M:
                chosen.append(FULL[j]); rec(j, chosen, tot + s); chosen.pop()
    rec(0, [], 0)
    return out

for M in (22, 24):
    c = coarse(M)
    kinds = Counter()
    for fulls, R in c:
        odd = [f for f in fulls if f[0] % 2]
        if len(fulls) == 1 and R == 0:
            kinds["one full group, all of B (heavy)"] += 1
        elif len(fulls) == 1 and not odd:
            kinds["one even full group with other elements"] += 1
        elif len(fulls) == 1:
            kinds["one odd full group"] += 1
        elif len(fulls) == 2 and len(odd) == 2 and R == 0:
            kinds["two odd full groups that are all of B"] += 1
        else:
            kinds["left"] += 1
    print(M, "elements: multisets of full groups (U20's form):", len(c), "; with R odd:", sum(1 for f, R in c if R % 2), "; by kind:", dict(kinds))
