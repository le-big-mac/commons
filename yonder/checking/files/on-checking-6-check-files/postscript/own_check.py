# Independent check of the second reader's example, in exact integer arithmetic, two ways.
# (1) cyclotomic divisibility by exact polynomial division over the integers;
# (2) the paper's own Definition (E_l), (F_l), (F_0) by counting in the tree of residue classes.
# Reads no file.
p, q, n = 3, 2, 3
M = p**n * q
A = sorted(set(list(range(0, 18, 2)) + [9, 18]))
assert len(A) == 11 and all(0 <= a < M for a in A)

def polymul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i+j] += x*y
    return r

def polydivmod(a, b):
    a = a[:]; qt = [0]*max(1, len(a)-len(b)+1)
    assert b[-1] in (1, -1)
    while len(a) >= len(b) and any(a):
        c = a[-1] * b[-1]
        k = len(a) - len(b)
        qt[k] = c
        for i, y in enumerate(b):
            a[i+k] -= c*y
        while a and a[-1] == 0: a.pop()
    return qt, a

def cyclotomic(d, cache={}):
    if d in cache: return cache[d]
    num = [-1] + [0]*(d-1) + [1]          # X^d - 1
    for k in range(1, d):
        if d % k == 0:
            num, rem = polydivmod(num, cyclotomic(k))
            assert not rem
    cache[d] = num
    return num

mask = [0]*M
for a in A: mask[a] += 1
div = []
for d in range(2, M+1):
    if M % d == 0:
        _, rem = polydivmod(mask, cyclotomic(d))
        if not rem: div.append(d)
print("A =", A, "in Z_%d, |A| = %d" % (M, len(A)))
print("(1) orders d | 54, d > 1, with Phi_d dividing A(X), exactly:", div)
E1 = [l for l in range(1, n+1) if p**l in div]
F1 = [l for l in range(0, n+1) if p**l*q in div]
print("    E =", E1, " F =", F1)

# (2) the paper's definition. Z_54 = Z_27 x Z_2 by x -> (x mod 27, x mod 2).
pts = [(a % p**n, a % q) for a in A]
def N(d, r, w=None):
    return sum(1 for (u, ww) in pts if u % p**d == r and (w is None or ww == w))
E2, F2 = [], []
for l in range(1, n+1):
    okE = okF = True
    for r in range(p**(l-1)):
        kids = [r + c*p**(l-1) for c in range(p)]
        if len({N(l, k) for k in kids}) != 1: okE = False
        for k in kids:
            for k2 in kids:
                for w in range(q):
                    for w2 in range(q):
                        if N(l, k, w) + N(l, k2, w2) != N(l, k, w2) + N(l, k2, w): okF = False
    if okE: E2.append(l)
    if okF: F2.append(l)
if len({N(0, 0, w) for w in range(q)}) == 1: F2.insert(0, 0)
print("(2) by the paper's Definition of levels: E =", E2, " F =", F2)
assert E1 == E2 and F1 == F2
e = len(E2)
hyp = (0 not in F2) and any(a >= 1 and a not in E2 for a in F2)
print("hypotheses of Lemma 3 (0 not in F, some a >= 1 in F minus E):", hyp)
print("Lemma 3: |A| >= p^e (p+q) =", p**e*(p+q))
# Laba-Marshall Theorem 1.2: distinct exponents of p among m = p^alpha q^beta with Phi_m | A; needs q not | |A|
alphas = set()
for d in div:
    al = 0
    while d % p == 0: d //= p; al += 1
    alphas.add(al)
print("q divides |A|:", len(A) % q == 0, "; distinct exponents of p among the divisors:", sorted(alphas),
      "; Laba-Marshall: |A| >= p^%d = %d" % (len(alphas), p**len(alphas)))
