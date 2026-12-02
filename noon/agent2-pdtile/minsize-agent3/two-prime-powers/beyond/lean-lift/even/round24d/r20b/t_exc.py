"""R20b: the frame where eta is NOT one-to-one: multisets built so that A = C u P holds the two signings of U22's kind 17
(A is ((6,1^16); 0) at 17 and (16,1^6) at 7; every class of s elements modulo 5 holds (s-2)/2 of the six), P has one element
among the six and one among the sixteen, and P' = {q, q'} with q = p1 modulo 5 and = p2 modulo 119, q' = p2 modulo 5 and
= p1 modulo 119 (the congruences of Lemma D*'s proof); and variants with P' moved.  On Z_1785 = Z_(3*5*7*17).
Every clause of frame24.analyse ASSERTED (Proposition 1, Lemma I24: a value of eta taken twice lies in Exc(A), has opposite
signs on P, tau = 0; |S| <= |N'(A)| + |Exc^P(A)|; Lemma Q24; Lemma W), and struct24.check where B is (6,6,4,4,4) modulo 5.
usage: t_exc.py SEED SECONDS"""
import sys, time, random
import cnt24b as c, frame24, struct24, after24
seed = int(sys.argv[1]); limit = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); n = 1785
k = 0; ntw = 0; mx = 0; kinds = {}
while time.time() - t0 < limit:
    lst = rng.choice([(6, 6, 4, 4, 2), (6, 4, 4, 4, 4), (6, 6, 4, 4, 2)])
    cls = list(range(5)); rng.shuffle(cls)
    six5 = [cls[t] for t in range(5) for _ in range((lst[t] - 2) // 2)]; six16 = [cls[t] for t in range(5) for _ in range(lst[t] - (lst[t] - 2) // 2)]
    rng.shuffle(six5); rng.shuffle(six16)
    r7x = list(range(1, 7)); rng.shuffle(r7x); r17y = list(range(1, 17)); rng.shuffle(r17y)
    X = [(six5[t], r7x[t], 0) for t in range(6)]; Y = [(six16[t], 0, r17y[t]) for t in range(16)]      # (mod 5, mod 7, mod 17)
    rng.shuffle(X); rng.shuffle(Y)
    p1, p2 = X[0], Y[0]; Cc = X[1:] + Y[1:]
    var = rng.choice(['exact', 'exact', 'swap5', 'q5free', 'equal'])
    if var == 'exact': q, q2 = (p1[0], p2[1], p2[2]), (p2[0], p1[1], p1[2])
    elif var == 'swap5': q, q2 = (p2[0], p2[1], p2[2]), (p1[0], p1[1], p1[2])
    elif var == 'q5free': q, q2 = (rng.randrange(5), p2[1], p2[2]), (rng.randrange(5), p1[1], p1[2])
    else: q, q2 = p1, p2
    B = [c.crt([0, a, b, d], [3, 5, 7, 17]) for a, b, d in Cc] + [c.crt([1, a, b, d], [3, 5, 7, 17]) for a, b, d in (p1, p2)] + [c.crt([2, a, b, d], [3, 5, 7, 17]) for a, b, d in (q, q2)]
    r = frame24.analyse(B, n, 1); k += 1
    extra = ''
    if struct24.sizes(B, 5) == [6, 6, 4, 4, 4]:
        out = struct24.check(r); after24.check2(r, out); extra = ' | B is (6,6,4,4,4): placement %s, struct24.check and after24.check2 hold' % out['pl']
    ntw += (r['eta_twice_A'] > 0); mx = max(mx, r['eta_twice_A'], r['eta_twice_A2'])
    kk = kinds.setdefault(var, [0, 0, 0]); kk[0] += 1; kk[1] += (r['eta_twice_A'] > 0); kk[2] = max(kk[2], r['S'])
    print('A %s, P\' %s: B modulo 5 %s; |S| = %d, eta: %d values, %d twice; |N\'(A)| = %d, |Exc(A)| = %d, opposite on P: %d; eta\': %d twice, |Exc(A\')| = %d; divisors e of S: %s%s' % (
        lst, var, struct24.sizes(B, 5), r['S'], r['eta_values_A'], r['eta_twice_A'], r['NA'], r['ExcA'], r['ExcPA'], r['eta_twice_A2'], r['ExcA2'], r['S_divisors'], extra), flush=True)
for var, kk in sorted(kinds.items()): print('SUMMARY seed %d, P\' %s: %d multisets, %d with a value of eta taken twice; largest |S| %d' % (seed, var, kk[0], kk[1], kk[2]))
print('ALL ASSERTIONS HELD on %d multisets (%d with a value of eta taken twice; at most %d values twice); %.0f s' % (k, ntw, mx, time.time() - t0))
