"""cayley55.py X0 [R] : a test graph for rings2.py with FIVE rings of 11 and six neighbours in which graphs DO pass a sieve: the Cayley graph of
the group of order 55 (pairs (x, a), x modulo 11, a modulo 5, (x,a)(y,b) = (x + R^a y, a + b), R of order 5 modulo 11) with the six
generators (+-1, 0), (+-X0, 0), (0, +-1).  Ring a is the points (., a); inside it the jumps R^a {+-1, +-X0}; from ring a to ring a+1 the
jump 0.  Its matrices B_j (j not 0) all have the same five eigenvalues (those of the group's two representations of degree 5, which are
complex conjugates of each other, and the matrix is Hermitian): so these five numbers, or four of them, are a set of 'needed numbers' that
this graph passes for every j, and the traces' condition must hold for it.  Prints B_1..B_10's eigenvalues (they must agree) and the
option need=... for rings2.py."""
import sys, numpy as np
P = 11; x0 = int(sys.argv[1]); R = int(sys.argv[2]) if len(sys.argv) > 2 else 3; assert pow(R, 5, P) == 1 and R % P != 1 and x0 % P not in (0, 1, P - 1)
L = [sorted({(pow(R, a, P) * s * j) % P for s in (1, -1) for j in (1, x0)}) for a in range(5)]; w = np.exp(2j * np.pi / P)
ev = []
for j in range(1, P):
    B = np.zeros((5, 5), dtype=complex)
    for a in range(5):
        B[a, a] = sum(w ** (j * x) for x in L[a]); B[a, (a + 1) % 5] += 1; B[(a + 1) % 5, a] += 1
    ev.append(np.sort(np.linalg.eigvalsh(B)))
ev = np.array(ev); spread = float(np.max(ev.max(axis=0) - ev.min(axis=0))); assert spread < 1e-9, spread
B0 = np.zeros((5, 5))
for a in range(5): B0[a, a] = 4; B0[a, (a + 1) % 5] += 1; B0[(a + 1) % 5, a] += 1
e0 = np.linalg.eigvalsh(B0); mu = ev[0]; assert min(abs(a - b) for a in mu for b in e0) > 1e-6 and min(abs(mu[i] - mu[i + 1]) for i in range(4)) > 1e-6
f = [sum(1 for a in range(5) if x in L[a]) for x in range(P)]
print('inner sets:', L); print('the five eigenvalues of every B_j, j = 1..10 (they agree to %.1e):' % spread, ' '.join('%.12f' % x for x in mu))
print('eigenvalues of the table of sizes:', ' '.join('%.6f' % x for x in e0)); print('F = sum of f(x)^2 =', sum(v * v for v in f), ' t =', sum(f))
print('need5=' + ','.join(repr(float(x)) for x in mu)); print('need4=' + ','.join(repr(float(x)) for x in mu[:4])); print('need4b=' + ','.join(repr(float(x)) for x in mu[1:]))
