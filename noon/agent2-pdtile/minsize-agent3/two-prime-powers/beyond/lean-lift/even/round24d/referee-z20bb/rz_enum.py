"""Referee's own enumeration for Statement 7 (b) and the tables of Statements 9 and 10
(written from the proof's words, not from enum3.py or rows3.py)."""
from itertools import permutations
from math import comb

SIGE = {14: {14, -14}, 16: {14, -14, 4, -4}, 18: {14, -14, 4, -4, 18, -18, 6, -6}}
EPS = {14: 2, 16: 8, 18: 32}
ROWS = [(16, 2, 2), (14, 4, 2), (12, 6, 2), (12, 4, 4), (10, 8, 2), (10, 6, 4), (8, 8, 4), (8, 6, 6)]
PAIRS = [(0, 1), (0, 2), (1, 2)]


def triples(ks, X, rule):
    """rule 'text': a difference in X is allowed for a pair whose union has ten elements or more.
    rule 'one': moreover at most one pair has its difference in X (two pairs that are not of the kind E
    have D in their common class and then the two other sums are equal: so a signing of Y_E has at most one)."""
    out = []
    rng = [range(-k, k + 1, 2) for k in ks]
    for a0 in rng[0]:
        for a1 in rng[1]:
            for a2 in rng[2]:
                a = (a0, a1, a2)
                if a0 == a1 == a2 or a0 + a1 + a2 == 0:
                    continue
                ok = True
                nx = 0
                for (s, t) in PAIRS:
                    d = a[s] - a[t]
                    r = ks[s] + ks[t]
                    if d == 0 or d in SIGE.get(r, set()):
                        continue
                    if d in X and r >= 10:
                        nx += 1
                        continue
                    ok = False
                    break
                if ok and rule == 'one' and nx > 1:
                    ok = False
                if ok:
                    out.append(a)
    return out


def bound(ks, X, rule):
    T = triples(ks, X, rule)
    best = None
    for order in permutations(PAIRS):
        tot = 0
        for pos, (s, t) in enumerate(order):
            r3 = 3 - s - t
            eps = EPS.get(ks[s] + ks[t], 0)
            if eps == 0:
                continue
            by = {}
            for a in T:
                if a[s] - a[t] not in SIGE.get(ks[s] + ks[t], set()):
                    continue
                if any(a[p] - a[q] in SIGE.get(ks[p] + ks[q], set()) for (p, q) in order[:pos]):
                    continue
                by[(a[s], a[t])] = by.get((a[s], a[t]), 0) + comb(ks[r3], (ks[r3] + a[r3]) // 2)
            tot += eps * (max(by.values()) if by else 0)
        best = tot if best is None else min(best, tot)
    return best


def E_num(ks):
    tot = 0
    for u in range(-20, 21):
        if u == 0:
            continue
        pr = 1
        for k in ks:
            if (k + u) % 2 or abs(u) > k:
                pr = 0
                break
            pr *= comb(k, (k + u) // 2)
        tot += pr
    return tot


print('row | X={} | X={+-10} text | X={+-2} text | X={+-10,+-2} text | X={+-10,+-2}, at most one pair in X | X={+-2} one | X={+-10} one')
res = {}
for ks in ROWS:
    v = [bound(ks, set(), 'text'), bound(ks, {10, -10}, 'text'), bound(ks, {2, -2}, 'text'),
         bound(ks, {10, -10, 2, -2}, 'text'), bound(ks, {10, -10, 2, -2}, 'one'), bound(ks, {2, -2}, 'one'),
         bound(ks, {10, -10}, 'one')]
    res[ks] = v
    print(ks, '|', ' | '.join(str(x) for x in v))

# the triples that the differences of X add, by row (rule 'text' against X = {})
for ks in ROWS:
    T0 = set(triples(ks, set(), 'text'))
    T1 = set(triples(ks, {10, -10, 2, -2}, 'text'))
    T2 = set(triples(ks, {10, -10, 2, -2}, 'one'))
    print(ks, 'triples: X={}:', len(T0), '; text rule:', len(T1), '; at most one pair in X:', len(T2),
          '; added by the text rule and with a pair in SigE:',
          sorted(a for a in T1 - T0 if any(a[s] - a[t] in SIGE.get(ks[s] + ks[t], set()) for (s, t) in PAIRS))[:12])

III = {(8, 6, 6): 4544, (16, 2, 2): 8832, (12, 4, 4): 5256, (10, 6, 4): 4968, (12, 6, 2): 7408,
       (8, 8, 4): 4512, (14, 4, 2): 6960, (10, 8, 2): 7008}
EXP_E = {(8, 6, 6): 27232, (16, 2, 2): 22880, (12, 4, 4): 26334, (10, 6, 4): 26640, (12, 6, 2): 23760,
         (8, 8, 4): 26656, (14, 4, 2): 24024, (10, 8, 2): 23520}
YNEW = {(16, 2, 2): 48, (12, 6, 2): 48, (12, 4, 4): 32, (14, 4, 2): 32}
print()
print('row | E (mine) | E (text) | III | Y_E, at most nine of D | S9 sum | Y_E (text, S10) | Y_new | S10 sum | without Y_new | S10 sum with the sharper Y_E')
for ks in ROWS:
    E = E_num(ks)
    ye9 = res[ks][0] if ks != (16, 2, 2) else 32
    ye10 = res[ks][3] if ks != (16, 2, 2) else 32
    yes = res[ks][4] if ks != (16, 2, 2) else 32
    yn = YNEW.get(ks, 0)
    print(ks, '|', E, '|', EXP_E[ks], '|', III[ks], '|', ye9, '|', E + III[ks] + ye9, '|', ye10, '|', yn, '|',
          E + III[ks] + ye10 + yn, '|', E + III[ks] + ye10, '|', E + III[ks] + yes + yn)
print('Z1:', 22880 + 544 + 4 * 2226, 22880 + 544 + 4 * 2208, '; 4*2208 =', 4 * 2208, '; 36*146 =', 36 * 146, '; 12*580 =', 12 * 580,
      '; 6*828 =', 6 * 828)
# the number of 3-splits of twenty
parts = [(a, b, c) for a in range(20, -1, -1) for b in range(a, -1, -1) for c in range(b, -1, -1) if a + b + c == 20]
ev = [p for p in parts if all(x % 2 == 0 and x > 0 for x in p)]
print('3-splits of twenty:', len(parts), '; with three even classes:', len(ev), '; others:', len(parts) - len(ev))
