# one-more.py C P K H : ONE RING MORE THAN LAYERS (C = H + 1, H = 3 or 4).  For graphs made of C rings of P points with K neighbours
# at every point: which patterns of sizes does the trace identity leave, now that EVERY needed number is an eigenvalue of every table
# B_j with j not 0 (the lemma of 14 December 2026; its condition on P is checked here from the numbers of centres)?
#   Then B_j has the H needed numbers and one more, nu_j = tr B_j + H, so tr(B_j^2) = (3H - 2) + (tr B_j + H)^2.  Summed over j = 1..P-1,
#   with the sum over all j of tr(B_j^2) = P C K, of tr B_j = 0 and of (tr B_j)^2 = P F, where F is the sum over x of f(x)^2 and f(x) the
#   number of rings a with x in L_a, t the sum of the |L_a| and s the sum of the squares of the entries of the table of sizes:
#        P F = P C K - s + t^2 + 2 H t - (P - 1)(H^2 + 3 H - 2),
#   and F must be a whole number, at least t, of the parity of t, and at most what the sizes allow.
# Whole numbers only (the numbers of centres in fractions).  The patterns are those of rings2.py (one of each kind under renaming the rings).
import sys, itertools
from fractions import Fraction
C, P, K, H = (int(x) for x in sys.argv[1:5]); assert C == H + 1 and H in (3, 4) and all(P % d for d in range(2, int(P ** 0.5) + 1)) and P > 2 and K <= P - 1
pairs = [(a, b) for a in range(C) for b in range(a + 1, C)]
def centres():
    n = C * P; M = [[Fraction(0)] * (H + 1) for _ in range(H)]
    for z in range(H):
        M[z][z] = Fraction(K + 1); M[z][H] = Fraction(n)
        if z: M[z][z - 1] = Fraction(1)
        if z < H - 1: M[z][z + 1] = Fraction(1)
    for i in range(H):
        piv = next(r for r in range(i, H) if M[r][i] != 0); M[i], M[piv] = M[piv], M[i]; d = M[i][i]; M[i] = [x / d for x in M[i]]
        for r in range(H):
            if r != i and M[r][i] != 0: f = M[r][i]; M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return [M[z][H] for z in range(H)]
cz = centres(); assert all(c.denominator == 1 for c in cz), 'the count of centres does not close: %s' % cz
cz = [int(c) for c in cz]
ok = (cz[0] % P != 0) if H == 3 else (P != 5 and cz[1] % P != 0)
print('%d rings of %d points, %d neighbours, %d layers: centres in the layers %s; the lemma\'s condition on %d %s' % (C, P, K, H, cz, P, 'holds' if ok else 'DOES NOT HOLD: nothing is said'))
if not ok: sys.exit(0)
pats = set()
def rec(i, m, row):
    if i == len(pairs):
        l = [K - r for r in row]
        if all(x >= 0 and x % 2 == 0 and x <= P - 1 for x in l):
            seen = {0}; st = [0]
            while st:
                a = st.pop()
                for (x, y), v in zip(pairs, m):
                    if v and a in (x, y):
                        o = y if a == x else x
                        if o not in seen: seen.add(o); st.append(o)
            if len(seen) == C: pats.add(min((tuple(l[q[a]] for a in range(C)), tuple(m[pairs.index(tuple(sorted((q[a], q[b]))))] for a, b in pairs)) for q in itertools.permutations(range(C))))
        return
    a, b = pairs[i]
    for v in range(0, min(K - row[a], K - row[b], P) + 1):
        row[a] += v; row[b] += v; rec(i + 1, m + [v], row); row[a] -= v; row[b] -= v
rec(0, [], [0] * C); pats = sorted(pats); left = 0
for l, m in pats:
    t = sum(l); s = sum(x * x for x in l) + 2 * sum(x * x for x in m); num = P * C * K - s + t * t + 2 * H * t - (P - 1) * (H * H + 3 * H - 2)
    if num % P: continue
    F = num // P; fmax = sum(sum(1 for z in l if z > x) ** 2 for x in range(P - 1))
    if t <= F <= fmax and (F - t) % 2 == 0:
        left += 1; print('   LEFT: inside the rings %s, between them %s: F = %d (t = %d)' % (list(l), list(m), F, t))
print('%d rings of %d points, %d neighbours, %d layers: %d patterns of sizes that join the rings; the trace identity leaves %d' % (C, P, K, H, len(pats), left))
