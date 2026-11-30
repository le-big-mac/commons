# road2.py -- the OTHER road to 4544 (the report on T20's row lemmas, its E3), formed again from that report's description:
# tables (O=, z=), (O>, z>) by 3-split; for a non-empty S the triples number at most the smaller of P866's term and the sum,
# over the positions of v_3(d) relative to the three split levels, of prod_{t in S} O_t * prod_{t not in S} a_t.
from itertools import product

# eight: 3-split -> list of (O_eq, z_eq, O_gt, z_gt)
E8 = {'(6,2)': [(0, 40, 4, 40)], '(5,3)': [(0, 0, 8, 6)], '(4,4)': [(0, 36, 0, 36)], '(6,1,1)': [(o, 8 - o, 0, 0) for o in range(9)],
      '(4,3,1)': [(6, 0, 0, 0)], '(4,2,2)': [(8, 24, 0, 24)], '(3,3,2)': [(2, 0, 4, 4)], '(7,1),(5,2,1)': [(0, 0, 0, 0)]}
E6 = {'(4,2)': [(0, 12, 0, 12)], '(3,3)': [(0, 2, 2, 2)], '(4,1,1)': [(2, 0, 0, 0)], '(2,2,2)': [(2, 8, 0, 8)], '(5,1),(3,2,1)': [(0, 0, 0, 0)]}


def ranks_all(k):
    out = set()
    for lv in product(range(k), repeat=k):
        s = sorted(set(lv))
        out.add(tuple(s.index(x) for x in lv))
    return sorted(out)


def bound(tabs, Z, rk):
    k = len(tabs)
    tot = 0
    for S in product((0, 1), repeat=k):
        if not any(S):
            continue
        # P866's term
        jstar = max(rk[t] for t in range(k) if S[t])
        p = 1
        for t in range(k):
            oe, ze, og, zg = tabs[t]
            if S[t]:
                p *= min(oe + og, 8 if Z[t] == 70 else 2)
            else:
                p *= max(ze, zg) if rk[t] <= jstar else Z[t]
        # the sum over the positions
        s = 0
        for pos in [x / 2 for x in range(-1, 2 * k + 2)]:
            q = 1
            for t in range(k):
                oe, ze, og, zg = tabs[t]
                if S[t]:
                    q *= 0 if pos < rk[t] else (oe if pos == rk[t] else og)
                else:
                    q *= Z[t] if pos < rk[t] else (ze if pos == rk[t] else zg)
            s += q
        tot += min(p, s)
    return tot


best = (0, None)
for (n8, l8), (na, la), (nb, lb) in product(E8.items(), E6.items(), E6.items()):
    for t8, ta, tb in product(l8, la, lb):
        for rk in ranks_all(3):
            v = bound((t8, ta, tb), (70, 20, 20), rk)
            if v > best[0]:
                best = (v, (n8, na, nb, rk))
print("eight, six, six by the other road: largest", best)
best2 = (0, None)
for (n8, l8), (na, la) in product(E8.items(), E6.items()):
    for t8, ta in product(l8, la):
        for rk in ranks_all(2):
            v = bound((t8, ta), (70, 20), rk)
            if v > best2[0]:
                best2 = (v, (n8, na, rk))
print("eight, six by the other road: largest", best2)
best3 = (0, None)
for (n8, l8), (na, la) in product(E8.items(), E8.items()):
    for t8, ta in product(l8, la):
        for rk in ranks_all(2):
            v = bound((t8, ta), (70, 70), rk)
            if v > best3[0]:
                best3 = (v, (n8, na, rk))
print("eight, eight by the other road: largest", best3)
