"""R16a: a multiset of eighteen elements on Z_5005 with a signing outside F0 that is bad at 55 and at 91 and at no other divisor
(so no member of D(eta) divides all the others), and a multiset of twenty elements of the row (16,2,2) built on it for which
epsilon -> eta(epsilon) is not injective on S.  Exact counts (lib18.bad_at)."""
import numpy as np, lib18, rows1622
def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        m = n // q; x += r * m * pow(m, -1, q)
    return x % n
# elements 0..11 have the sign v (V_1..V_12), 12..17 the sign -v (M_1..M_6)
r13 = list(range(1, 13)) + [0] * 6                       # (6,1^12): the six M in one class, the twelve V alone
r7 = [0] * 12 + [1, 2, 3, 4, 5, 6]                       # (12,1^6): M + one V is (1^7)
r11 = [0, 0] + list(range(1, 11)) + [0] * 6              # (8,1^10): T = V_1, V_2 and the six M
r5 = [0] * 12 + [0, 0, 1, 2, 3, 4]                       # T + b0 is (5,1,1,1,1) with five sums -v
A = [crt([r5[b], r7[b], r11[b], r13[b]], [5, 7, 11, 13]) for b in range(18)]; n = 5005
S = lib18.signs(18); SUM = S.sum(axis=1)
divs = [d for d in lib18.divisors(n) if d > 1]; bad = {d: lib18.bad_at(A, d, S) for d in divs}
eta = np.array([1] * 12 + [-1] * 6); row = int(np.nonzero((S == eta).all(axis=1))[0][0])
print('A =', A, 'on Z_5005; classes:', {q: lib18.classes(A, q) for q in (5, 7, 11, 13)})
print('eta = + on the first twelve, - on the last six; sum', int(SUM[row]), '; bad exactly at', [d for d in divs if bad[d][row]])
anyb = np.zeros(len(S), dtype=bool)
for d in divs: anyb |= bad[d]
print("|N'(A)| =", 2 * int((anyb & (SUM != 0)).sum()), '; by signing (half): D =', [[d for d in divs if bad[d][s]] for s in np.nonzero(anyb & (SUM != 0))[0]])
# twenty elements: C = A less {V_k, M_l} placed in the class 0 modulo 3, P = {p1, p2} = {V_k, M_l} in the class 1, P' = {q, q'} in the class 2
# with q = p1 modulo 55 and = p2 modulo 91, q' = p2 modulo 55 and = p1 modulo 91
best = None
for k in range(12):
    for l in range(12, 18):
        p1, p2 = A[k], A[l]
        if (p1 - p2) % 5 == 0 and (p1 - p2) % 11 == 0: continue
        if (p1 - p2) % 7 == 0 and (p1 - p2) % 13 == 0: continue
        q = crt([p1 % 55, p2 % 91], [55, 91]); q2 = crt([p2 % 55, p1 % 91], [55, 91])
        Cc = [A[b] for b in range(18) if b not in (k, l)]
        B = [crt([0, c], [3, 5005]) for c in Cc] + [crt([1, p1], [3, 5005]), crt([1, p2], [3, 5005]), crt([2, q], [3, 5005]), crt([2, q2], [3, 5005])]
        o = rows1622.pieces(B, 15015, check=False)
        print('k, l =', k, l, 'B =', B, {x: o[x] for x in ('T', 'S1', 'S', 'W', 'NP', 'BAD', 'nA', 'nA2', 'injS', 'splitC')}, flush=True)
        if o['S'] > min(o['nA'], o['nA2']): best = B
        break
    if best: break
print('a multiset of the row with |S| > min(|N\'(A)|, |N\'(A\')|):', best)
