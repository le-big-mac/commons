# referee: a pair of classes for which the set counted by the PROOF of Lemma A (common d, not both bad at the part e of d) is larger
# than the 816 of Lemma A+ in case (C2a): X five pairs modulo 5, congruent modulo 7 and 11; Y congruent modulo 5, its pairs
# (0,1),(0,1),(0,1) modulo 7 and (0,1),(0,1),(1,0) modulo 11. Z_31185 = 81 * 5 * 7 * 11.
import rf, tp
def crtl(rs, ms):
    x, M = 0, 1
    for r, m in zip(rs, ms):
        for t in range(m):
            if (x + M * t) % m == r % m: x += M * t; break
        M *= m
    return x
n = 81 * 385; ms = [81, 5, 7, 11]; ds = rf.divisors(n)
X3 = [0, 0, 27, 27, 54, 54, 9, 9, 18, 18]; Y3 = [1, 1, 4, 4, 7, 7]
X = [crtl([a, r, 0, 0], ms) for a, r in zip(X3, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4])]
Y = [crtl([a, 0, r7, r11], ms) for a, r7, r11 in zip(Y3, [0, 1, 0, 1, 0, 1], [0, 1, 0, 1, 1, 0])]
stats = {}
t0, t1, tpl, t2, c = tp.check_pair(X, Y, n, 385, ds, stats)
print('Z_%d X=%s Y=%s' % (n, X, Y))
print('case %s: the set of the proof of Lemma A (P*): %d; the set of Lemma A+ (P+): %d; Pmax: %d; exact with Z four equal elements: %d (Lemma A and A+ asserted and held)' % (c, t2, tpl, t1, t0))
