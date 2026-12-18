"""hall49.py make|control7|tally -- solvable groups whose number of elements is divisible by 49 and not by 343 (17 December 2026).

THE ARGUMENT (mine, of this evening; read by nobody).  Let G be solvable with 49 dividing |G| and 343 not, N its largest normal
subgroup whose order 7 does not divide, and G* = G/N.  G* has no normal subgroup of order prime to 7 but 1, so its largest nilpotent
normal subgroup P is a 7-group that holds everything commuting with it.  If P had 7 elements, G*/P would lie in the 6 automorphisms of
P and 49 could not divide |G*|; so P has 49 elements: it is the ring Z_49 or the plane F_7^2, and G* = P : H with H a group of
automorphisms of P whose order 7 does not divide (Schur and Zassenhaus).  The subgroup K of G over H has 49 cosets and 7 does not
divide |K|, so by the lemma a filled Cayley graph of G gives a 49 by 49 matrix M with the roots -1 + root 2 and -1 - root 2; and G
moves the 49 cosets as G* moves P: by maps v -> L v + t, with L in H.  So each step is such a map, the group that the three steps
generate moves any point to any other, and the linear parts L generate a group whose order 7 does not divide.
THE FINITE LIST.  P = Z_49: v -> a v + b with a^6 = 1 (6 values of a, 49 of b).  P = F_7^2: v -> L v + t with L one of the 2016
invertible 2 by 2 matrices.  Kind I: three such maps, each the identity or an involution.  Kind II: one of those and any map x with its
inverse.  For the plane the first map is brought, by a change of coordinates that changes nothing, to one of three: the identity,
v -> -v, or the reflection (x, y) -> (x, -y).
  make      writes the cases whose linear parts generate a group of order prime to 7 as graphs for ranks.c (hall49-ring.txt,
            hall49-plane.txt) and a table of the cases (hall49-cases.tsv: file, line, kind, the order of the group of linear parts).
  control7  the same making for 7 points (the maps y -> a y + b modulo 7), to be held against hall7.py's count: hall49-control7.txt.
  tally     after ranks.c: reads the ranks (hall49-ring.ranks, hall49-plane.ranks, two primes each: .p1, .p2) and prints, for the cases
            where A^2 + 2A - I is short modulo both primes AND the three maps move any point to any other: how many, by the order of
            the group of linear parts; and whether 3 divides that order in every one."""
import sys, itertools, collections
D = '/home/agent2/cayley-census/cubic/suzuki/'
def line(perms, n): return '%d 3 %s\n' % (n, ' '.join(str(p[v]) for v in range(n) for p in perms))
def transitive(perms, n):
    seen = {0}; todo = [0]
    while todo:
        v = todo.pop()
        for p in perms:
            if p[v] not in seen: seen.add(p[v]); todo.append(p[v])
    return len(seen) == n
# ---- the ring Z_m (m = 49, or 7 for the control): maps y -> a y + b with a of order dividing 6
def ring(m):
    units = [a for a in range(1, m) if pow(a, 6, m) == 1]; maps = [(a, b) for a in units for b in range(m)]
    perm = {ab: tuple((ab[0] * y + ab[1]) % m for y in range(m)) for ab in maps}; invol = [ab for ab in maps if all(perm[ab][perm[ab][y]] == y for y in range(m))]
    inv = {ab: next(cd for cd in maps if all(perm[cd][perm[ab][y]] == y for y in range(m))) for ab in maps}
    def order_lin(As):
        g = {1}; todo = [1]
        while todo:
            x = todo.pop()
            for a in As:
                y = x * a % m
                if y not in g: g.add(y); todo.append(y)
        return len(g)
    cases = []
    for t in itertools.product(invol, repeat=3): cases.append(('I', [perm[x] for x in t], order_lin([x[0] for x in t])))
    for s in invol:
        for x in maps: cases.append(('II', [perm[s], perm[x], perm[inv[x]]], order_lin([s[0], x[0]])))
    return cases, len(invol), len(maps)
# ---- the plane F_7^2
def plane():
    pts = [(x, y) for x in range(7) for y in range(7)]; idx = {p: i for i, p in enumerate(pts)}
    mats = [(a, b, c, d) for a in range(7) for b in range(7) for c in range(7) for d in range(7) if (a * d - b * c) % 7]
    mul = lambda A, B: ((A[0] * B[0] + A[1] * B[2]) % 7, (A[0] * B[1] + A[1] * B[3]) % 7, (A[2] * B[0] + A[3] * B[2]) % 7, (A[2] * B[1] + A[3] * B[3]) % 7)
    def perm(L, t): return tuple(idx[((L[0] * x + L[1] * y + t[0]) % 7, (L[2] * x + L[3] * y + t[1]) % 7)] for x, y in pts)
    I2 = (1, 0, 0, 1); linv = [L for L in mats if mul(L, L) == I2]          # the linear maps whose square is the identity
    invol = [(L, t) for L in linv for t in pts if ((L[0] + 1) * t[0] + L[1] * t[1]) % 7 == 0 and (L[2] * t[0] + (L[3] + 1) * t[1]) % 7 == 0]          # (L, t) is an involution when L^2 = I and L t = -t
    assert len(mats) == 2016 and len(linv) == 58 and len(invol) == 442, (len(mats), len(linv), len(invol))
    cache = {}
    def order_lin(Ls):
        key = tuple(sorted(set(Ls)))
        if key not in cache:
            g = {I2}; todo = [I2]
            while todo:
                X = todo.pop()
                for L in key:
                    Y = mul(X, L)
                    if Y not in g: g.add(Y); todo.append(Y)
            cache[key] = len(g)
        return cache[key]
    firsts = [(I2, (0, 0)), ((6, 0, 0, 6), (0, 0)), ((1, 0, 0, 6), (0, 0))]; assert all(f in invol for f in firsts); cases = []
    for a in firsts:
        for i, b in enumerate(invol):
            for c in invol[i:]:
                o = order_lin([a[0], b[0], c[0]])
                if o % 7: cases.append(('I', [perm(*a), perm(*b), perm(*c)], o))
        for L in mats:
            o = order_lin([a[0], L])
            if o % 7 == 0: continue
            Li = next(X for X in mats if mul(L, X) == I2)
            for t in pts:
                p = perm(L, t); q = perm(Li, ((-(Li[0] * t[0] + Li[1] * t[1])) % 7, (-(Li[2] * t[0] + Li[3] * t[1])) % 7)); assert all(q[p[v]] == v for v in range(49))
                if p <= q: cases.append(('II', [perm(*a), p, q], o))          # x and its inverse give the same set: taken once
    return cases
mode = sys.argv[1]
if mode == 'control7':
    cases, ni, nm = ring(7); open(D + 'hall49-control7.txt', 'w').write(''.join(line(p, 7) for k, p, o in cases))
    print('7 points: %d involutions (the identity among them), %d maps; %d cases of kind I and %d of kind II written' % (ni, nm, sum(k == 'I' for k, p, o in cases), sum(k == 'II' for k, p, o in cases)))
elif mode == 'make':
    cr, ni, nm = ring(49); cr = [c for c in cr if c[2] % 7]; cp = plane()
    with open(D + 'hall49-cases.tsv', 'w') as tab:
        for name, cases in (('ring', cr), ('plane', cp)):
            with open(D + 'hall49-%s.txt' % name, 'w') as f:
                for i, (k, p, o) in enumerate(cases): f.write(line(p, 49)); tab.write('%s\t%d\t%s\t%d\t%d\n' % (name, i, k, o, int(transitive(p, 49))))
    print('the ring Z_49: %d involutions (the identity among them), %d maps; %d cases of kind I and %d of kind II' % (ni, nm, sum(k == 'I' for k, p, o in cr), sum(k == 'II' for k, p, o in cr)))
    print('the plane F_7^2: 442 involutions (the identity among them); with linear parts that generate a group of order prime to 7: %d cases of kind I and %d of kind II' % (sum(k == 'I' for k, p, o in cp), sum(k == 'II' for k, p, o in cp)))
elif mode == 'tally':
    tab = [l.rstrip('\n').split('\t') for l in open(D + 'hall49-cases.tsv')]; out = collections.Counter(); n_all = collections.Counter(); odd = 0
    for name in ('ring', 'plane'):
        R = [dict((int(l.split()[0]), int(l.split()[3]) < 49) for l in open(D + 'hall49-%s.ranks.p%d' % (name, j))) for j in (1, 2)]
        rows = [r for r in tab if r[0] == name]; assert len(R[0]) == len(R[1]) == len(rows)
        for r in rows:
            i = int(r[1]); n_all[(name, r[2])] += 1; odd += R[0][i] != R[1][i]
            if R[0][i] and R[1][i] and r[4] == '1': out[(name, r[2], int(r[3]))] += 1
    for key in sorted(n_all): print('%s, kind %s: %d cases' % (key[0], key[1], n_all[key]))
    print('cases on which the two primes disagree: %d' % odd)
    print('WITH THE ROOTS and moving any point to any other, by the order of the group of the linear parts:')
    for key in sorted(out): print('   %s, kind %s, order %d (3 %s): %d cases' % (key[0], key[1], key[2], 'divides it' if key[2] % 3 == 0 else 'DOES NOT DIVIDE IT', out[key]))
    print('in all %d such cases; with an order that 3 does not divide: %d; on the ring: %d; on the plane: %d' % (sum(out.values()), sum(v for k, v in out.items() if k[2] % 3), sum(v for k, v in out.items() if k[0] == 'ring'), sum(v for k, v in out.items() if k[0] == 'plane')))
