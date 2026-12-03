# twoleast.py -- one signing of a multiset of 26 elements on Z_385 with two least divisors (5 and 77):
# built by hand from the additive form on Z_7 x Z_11 (a_(i,x) = f_i + g_x, f = (-1,0,..,0), g = (1,1,1,0,..,0)),
# the residues modulo 5 chosen so that the five class sums are 2.  Checked from the definition:
# the signed sum of X^b modulo Phi_d, whole numbers, for every divisor d of 385.
def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def polydiv_exact(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1] // den[-1]
        q[i] = c
        for j, dj in enumerate(den):
            num[i + j] -= c * dj
    assert not any(num)
    return q


PHI = {}


def cyclo(d):
    if d not in PHI:
        num = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d:
                num = polydiv_exact(num, cyclo(e))
        PHI[d] = num
    return PHI[d]


def remainder(poly, d):
    phi = cyclo(d)
    poly = poly[:]
    deg = len(phi) - 1
    for i in range(len(poly) - 1, deg - 1, -1):
        c = poly[i]
        if c:
            for j in range(deg + 1):
                poly[i - deg + j] -= c * phi[j]
    return poly[:deg]


n = 385
els = []       # (residue mod 7, residue mod 11, sign)
for i in range(7):
    for x in range(11):
        a = (-1 if i == 0 else 0) + (1 if x < 3 else 0)
        if a:
            els.append((i, x, a))
plus = [e for e in els if e[2] == 1]
minus = [e for e in els if e[2] == -1]
assert (len(plus), len(minus)) == (18, 8)
res5 = {}
tp = [0] * 4 + [1] * 4 + [2] * 4 + [3] * 3 + [4] * 3
tm = [0] * 2 + [1] * 2 + [2] * 2 + [3] * 1 + [4] * 1
B = []
for e, t in list(zip(plus, tp)) + list(zip(minus, tm)):
    b = next(y for y in range(n) if y % 7 == e[0] and y % 11 == e[1] and y % 5 == t)
    B.append((b, e[2]))
assert len(B) == 26 and len(set(b for b, s in B)) == 26
poly = [0] * n
for b, s in B:
    poly[b] += s
print('the multiset (26 different elements of Z_385), with signs:', sorted(B))
print('sum of the signs:', sum(s for b, s in B))
badat = []
for d in divisors(n):
    r = remainder(poly, d)
    if not any(r):
        badat.append(d)
print('bad at exactly these divisors of 385:', badat)
least = [d for d in badat if not any(e != d and d % e == 0 for e in badat)]
print('least ones (bad there and at no proper divisor):', least)


# fully live, from the definition (quarter/two, part 1)
def primes_of(k):
    return [p for p in range(2, k + 1) if k % p == 0 and all(p % q for q in range(2, p))]


def fully_live(d):
    g = 1
    for p in primes_of(d):
        g *= p
    d0 = d // g
    cells = {}
    for b, s in B:
        c = b % d0
        cells.setdefault(c, []).append(((b % d) - c) // d0)
    return all(any(len(set(k % p for k in pl)) == p for pl in cells.values()) for p in primes_of(d))


print('fully live among the divisors > 1:', [d for d in divisors(n) if d > 1 and fully_live(d)])
