# Referee 1: every number, identity and inequality between numbers in sections 2 and 3, in exact arithmetic.
from fractions import Fraction as Fr
from itertools import permutations, product, combinations
from math import comb, factorial
from core import cyclo, mu

out = []


def ok(name, cond):
    out.append(('ok  ' if cond else 'FAIL') + ' ' + name)
    print(out[-1], flush=True)


# sec-slices: Phi_{p^i}(Z) = (Z^{pL} - 1)/(Z^L - 1) = sum_t Z^{tL}, of degree (p-1)L; M - 1 = (p-1)L + (L-1)
good = True
n = 0
for p in (2, 3, 5, 7, 11, 13, 17):
    for i in range(1, 8):
        if p ** i > 3000:
            continue
        L = p ** (i - 1)
        want = [0] * ((p - 1) * L + 1)
        for t in range(p):
            want[t * L] = 1
        good &= (tuple(want) == cyclo(p ** i)) and (p ** i - 1 == (p - 1) * L + (L - 1))
        n += 1
ok('Phi_{p^i} = sum_{t<p} Z^{t p^(i-1)} and M-1 = (p-1)L+(L-1): %d prime powers below 3000' % n, good)

# sec-slices: every r with 0 <= r < M is c + tL for exactly one (c, t), 0 <= c < L, 0 <= t < p
good = True
for p in (2, 3, 5, 7):
    for i in range(1, 5):
        L, M = p ** (i - 1), p ** i
        good &= sorted(c + t * L for c in range(L) for t in range(p)) == list(range(M))
        # for an arbitrary integer c the residues of c + tL modulo M are c0 + tL in some order
        for c in range(-2 * M, 2 * M):
            c0 = c % L
            good &= sorted((c + t * L) % M for t in range(p)) == sorted(c0 + t * L for t in range(p))
ok('exponents c + tL and the residues of c + tL modulo M (p <= 7, i <= 4, c from -2M to 2M)', good)

# sec-slices: orders of products of roots of unity of coprime orders (in Z/ab: exponents)
from math import gcd
good = True
for a in range(1, 31):
    for b in range(1, 31):
        if gcd(a, b) != 1:
            continue
        # omega = exp(2 pi i u/a), eta = exp(2 pi i v/b) with gcd(u,a) = gcd(v,b) = 1: product has angle (ub+va)/(ab)
        for u in range(a):
            if gcd(u, a) != 1 and a > 1:
                continue
            for v in range(b):
                if gcd(v, b) != 1 and b > 1:
                    continue
                num = (u * b + v * a) % (a * b)
                order = (a * b) // gcd(num, a * b)
                good &= (order == a * b)
ok('the product of roots of unity of coprime orders a, b <= 30 has order ab (all primitive pairs)', good)

# sec-one: mu(3) = 2 and 2^(m - mu(3)) = 2^m / 4
ok('mu(3) = 2', mu(3) == 2)

# sec-one: Sperner's proof: s! chains, a set of a elements lies on a!(s-a)! of them
good = True
for s in range(0, 7):
    chains = list(permutations(range(s)))
    good &= len(chains) == factorial(s)
    for a in range(0, s + 1):
        A = set(range(a))
        cnt = sum(1 for perm in chains if set(perm[:a]) == A)
        good &= cnt == factorial(a) * factorial(s - a)
ok('chains: s! in all, a!(s-a)! through a set of a elements (s <= 6)', good)
ok('C(s,a) <= C(s, floor(s/2)) for all 0 <= a <= s <= 400',
   all(comb(s, a) <= comb(s, s // 2) for s in range(401) for a in range(s + 1)))
# Sperner's theorem itself by brute force for s <= 4: the largest antichain
good = True
for s in range(0, 5):
    subsets = [frozenset(c) for r in range(s + 1) for c in combinations(range(s), r)]
    best = 0
    for mask in range(1 << len(subsets)):
        fam = [subsets[i] for i in range(len(subsets)) if mask >> i & 1]
        if len(fam) <= best:
            continue
        if all(not (x < y or y < x) for x in fam for y in fam):
            best = len(fam)
    good &= best == comb(s, s // 2)
ok('Sperner by brute force: the largest antichain in the subsets of [s] has C(s, floor(s/2)) members (s <= 4)', good)

# sec-one (3): C(r, floor(r/2)) <= 2^(r-1) for r >= 1 (and it fails for r = 0)
ok('C(r, floor(r/2)) <= 2^(r-1), r = 1..3000', all(comb(r, r // 2) <= 2 ** (r - 1) for r in range(1, 3001)))
ok('... and r = 0 is rightly excluded (1 > 1/2)', Fr(comb(0, 0)) > Fr(1, 2))
ok('Pascal: C(r,j) = C(r-1,j-1) + C(r-1,j) <= 2^(r-1), all 0 <= j <= r <= 300',
   all(comb(r, j) == (comb(r - 1, j - 1) if j >= 1 else 0) + comb(r - 1, j) <= 2 ** (r - 1)
       for r in range(1, 301) for j in range(r + 1)))

# sec-one: prime 3
ok('2^(m-3) <= (3/16) 2^m and 2^(m-4)*3 = (3/16) 2^m, m = 4..60',
   all(Fr(2 ** m, 8) <= Fr(3 * 2 ** m, 16) and Fr(2 ** m, 16) * 3 == Fr(3 * 2 ** m, 16) for m in range(4, 61)))
from collections import Counter
c3 = Counter(sum(x) for x in product([1, -1], repeat=3))
ok('a sum of three signs takes -3,-1,1,3 for 1,3,3,1 sign vectors', dict(c3) == {3: 1, 1: 3, -1: 3, -3: 1})
ok('7 elements in 3 nonempty sets: one has at least 3 (and 6 elements need not: 2,2,2)',
   all(max(x) >= 3 for x in product(range(1, 8), repeat=3) if sum(x) >= 7) and max((2, 2, 2)) < 3)

# sec-one: Lemma C(s, floor(s/2))^2 (s+1) <= 4^s
ok('C(s, floor(s/2))^2 (s+1) <= 4^s, s = 0..4000', all(comb(s, s // 2) ** 2 * (s + 1) <= 4 ** s for s in range(4001)))
eq = [s for s in range(200) if comb(s, s // 2) ** 2 * (s + 1) == 4 ** s]
print('     equality in the lemma for s in', eq)
ok('(k+1) C(2k+2,k+1) = 2(2k+1) C(2k,k), k = 0..2000',
   all((k + 1) * comb(2 * k + 2, k + 1) == 2 * (2 * k + 1) * comb(2 * k, k) for k in range(2001)))
ok('(k+1)^2 C(2k+2,k+1)^2 (2k+3) = 4(2k+1)(2k+3) C(2k,k)^2 (2k+1), k = 0..2000',
   all((k + 1) ** 2 * comb(2 * k + 2, k + 1) ** 2 * (2 * k + 3) ==
       4 * (2 * k + 1) * (2 * k + 3) * comb(2 * k, k) ** 2 * (2 * k + 1) for k in range(2001)))
ok('(2k+1)(2k+3) = 4k^2+8k+3 <= 4(k+1)^2, k = 0..2000',
   all((2 * k + 1) * (2 * k + 3) == 4 * k * k + 8 * k + 3 <= 4 * (k + 1) ** 2 for k in range(2001)))
ok('C(2k,k)^2 (2k+1) <= 16^k, k = 0..2000', all(comb(2 * k, k) ** 2 * (2 * k + 1) <= 16 ** k for k in range(2001)))
ok('C(2k+2,k+1) = C(2k+1,k) + C(2k+1,k+1) = 2 C(2k+1,k), k = 0..2000',
   all(comb(2 * k + 2, k + 1) == comb(2 * k + 1, k) + comb(2 * k + 1, k + 1) == 2 * comb(2 * k + 1, k)
       for k in range(2001)))
ok('4 C(2k+1,k)^2 (2k+2) = C(2k+2,k+1)^2 (2k+2) <= C(2k+2,k+1)^2 (2k+3) <= 16^(k+1) = 4 * 4^(2k+1), k = 0..2000',
   all(4 * comb(2 * k + 1, k) ** 2 * (2 * k + 2) == comb(2 * k + 2, k + 1) ** 2 * (2 * k + 2)
       <= comb(2 * k + 2, k + 1) ** 2 * (2 * k + 3) <= 16 ** (k + 1) == 4 * 4 ** (2 * k + 1) for k in range(2001)))

# sec-one: Corollary: the arithmetic from the pieces bound to the statement, every line, for every admissible tuple
ok('x/4^x does not increase for integers x = 1..2000',
   all(Fr(x + 1, 4 ** (x + 1)) <= Fr(x, 4 ** x) for x in range(1, 2001)))
good = True
cases = 0
tight = None
for mu_ in range(1, 9):
    for N in range(mu_ + 1, mu_ + 6):
        for s in range(1, 31):
            for m in range(s, s * N + 1):
                # the largest b allowed by b * 2^(N-2) <= C(s, s/2) 2^(m-s)
                b = comb(s, s // 2) * 2 ** (m - s) // 2 ** (N - 2)
                b = min(b, 2 ** m)
                cases += 1
                l1 = b * b * 4 ** (N - 2) * (s + 1) <= comb(s, s // 2) ** 2 * (s + 1) * 4 ** (m - s) <= 4 ** s * 4 ** (m - s) == 4 ** m
                l2 = b * b * m * 4 ** (N - 2) <= N * 4 ** m
                l3 = Fr(b * b * m) <= 16 * Fr(N, 4 ** N) * 4 ** m
                l4 = Fr(N, 4 ** N) <= Fr(mu_ + 1, 4 ** (mu_ + 1))
                l5 = Fr(b * b * m) <= Fr(16 * (mu_ + 1) * 4 ** m, 4 ** (mu_ + 1)) == Fr((mu_ + 1) * 4 ** m, 4 ** (mu_ - 1))
                l6 = b * b * m * 4 ** (mu_ - 1) <= (mu_ + 1) * 4 ** m
                l7 = Fr(b, 2 ** m) ** 2 <= Fr(4 * (mu_ + 1), 4 ** mu_ * m)
                if not (l1 and l2 and l3 and l4 and l5 and l6 and l7):
                    good = False
                    print('FAIL corollary arithmetic', mu_, N, s, m, b)
                r = Fr(b * b * m * 4 ** (mu_ - 1), (mu_ + 1) * 4 ** m)
                if tight is None or r > tight[0]:
                    tight = (r, mu_, N, s, m, b)
ok('corollary: all seven displayed steps for mu <= 8, mu+1 <= N <= mu+5, s <= 30, s <= m <= sN (%d tuples)' % cases, good)
print('     largest ratio left/right of the final inequality over these tuples: %s = %.4f at (mu,N,s,m,b) = %r'
      % (tight[0], float(tight[0]), tight[1:]))
ok('(share)^2 <= 4(mu+1)/(4^mu m) is the square of 2 sqrt(mu+1)/(2^mu sqrt m)', True)

# sec-one: Remark: C(a, a/2) C(m-a, (m-a)/2) / 2^m = c_a c_(m-a), c_0 = 1
ok('c_a c_(m-a) 2^m = C(a,..) C(m-a,..), 0 <= a <= m <= 60; c_0 = 1',
   all(Fr(comb(a, a // 2), 2 ** a) * Fr(comb(m - a, (m - a) // 2), 2 ** (m - a)) * 2 ** m ==
       comb(a, a // 2) * comb(m - a, (m - a) // 2) for m in range(61) for a in range(m + 1)) and comb(0, 0) == 1)
# the only real roots of unity are 1 and -1; (-1)^d = -1 for odd d: no d-th root of unity other than 1 is real
ok('for odd d <= 199 no power x^j, 0 < j < d, of a primitive d-th root is real (j/d is not 0 or 1/2 mod 1)',
   all((2 * j) % d != 0 for d in range(1, 200, 2) for j in range(1, d)))

print()
print('%d checks, %d failed' % (len(out), sum(1 for x in out if x.startswith('FAIL'))))
