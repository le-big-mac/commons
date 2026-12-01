"""W18, Proposition 7 (f) (all three unions have a signing of N' with sum +-2 or +-12): the largest value of G = term_1 + term_2 + term_3,
term_c = max( x_a x_b + min(y_a, y_b),  x_b [y_b' >= 1] + x_a [y_a' >= 1],  2 [both >= 1] )   (see the proof),
over the numbers (p1,p2), (q1,q3), (r2,r3) of marked elements of the three unions in their two classes, each pair with sum at most 3."""
import itertools
def term(xa, yUb, xb, yUa):
    # xa = marked elements of U_b in K_a, yUb = those of U_b in K_c; xb = marked elements of U_a in K_b, yUa = those of U_a in K_c
    return max(xa * xb + min(yUb, yUa), xb * (yUb >= 1) + xa * (yUa >= 1), 2 * (yUb >= 1 and yUa >= 1))
best = 0; args = []
for p1, p2, q1, q3, r2, r3 in itertools.product(range(4), repeat=6):
    if p1 + p2 > 3 or q1 + q3 > 3 or r2 + r3 > 3: continue
    t3 = term(q1, q3, r2, r3)      # c = 3: U_b = K_1 u K_3 (q), U_a = K_2 u K_3 (r)
    t2 = term(p1, p2, r3, r2)      # c = 2: U_b = K_1 u K_2 (p), U_a = K_3 u K_2 (r)
    t1 = term(p2, p1, q3, q1)      # c = 1: U_b = K_2 u K_1 (p), U_a = K_3 u K_1 (q)
    G = t1 + t2 + t3
    if G > best: best = G; args = []
    if G == best: args.append((p1, p2, q1, q3, r2, r3))
print('largest G:', best, '; attained at', len(args), 'points, for instance (p1,p2,q1,q3,r2,r3) =', args[0])
print('so in that case |S\'| <= 6 + 2 G <=', 6 + 2 * best)
assert best <= 15
