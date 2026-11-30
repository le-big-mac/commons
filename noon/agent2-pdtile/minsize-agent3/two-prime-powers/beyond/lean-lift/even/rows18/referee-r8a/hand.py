# Referee's recomputation of the constants of the part (no modulus: pure counting).
import itertools
import numpy as np
import rc

print('--- arithmetic of the bounds')
print('(8*34 + 2*34 + 2*8)/2 =', (8 * 34 + 2 * 34 + 2 * 8) // 2, '; 8*34/2 =', 8 * 34 // 2, '; (8*2 + 2*2 + 2*8)/2 =', (8 * 2 + 2 * 2 + 2 * 8) // 2,
      '; (6*34 + 2*34 + 2*6)/2 =', (6 * 34 + 2 * 34 + 2 * 6) // 2, '; 2*34/2 =', 2 * 34 // 2)
print('34 + 544 =', 34 + 544, '; 142 + 512 =', 142 + 512, '; 136 + 544 =', 136 + 544, '; 168 + 512 =', 168 + 512, '; 8984 - 7056 - 1248 =', 8984 - 7056 - 1248)
print('largest n_Z with n_X = 2, n_Y = 8 and (n_Y n_Z + n_X n_Z + n_X n_Y)/2 <= 168:', max(z for z in range(0, 35, 2) if (8 * z + 2 * z + 16) // 2 <= 168),
      '; <= 136:', max(z for z in range(0, 35, 2) if (8 * z + 2 * z + 16) // 2 <= 136))
print('largest n_Y with n_X = 2, n_Z = 34 and the sum <= 168:', max(y for y in (0, 4, 6, 8) if (y * 34 + 2 * 34 + 2 * y) // 2 <= 168))

print('--- Statement N14++ (ii): the count of c_0 over the structures of case (C)')
# seven subclasses of G, sizes >= 1, at least one single element, no size 2 (a pair beside a single element is
# impossible), |G| <= 14, R = 14 - |G| not 1 and not 3.  c_0 holds the single elements and at least one element of
# each subclass of three or of five.
least = 99
for G in range(7, 15):
    for part in itertools.combinations_with_replacement(range(1, 9), 7):
        if sum(part) != G or 1 not in part or 2 in part:
            continue
        R = 14 - G
        if R in (1, 3):
            continue
        c0 = sum(1 for x in part if x == 1) + sum(1 for x in part if x in (3, 5))
        t = sum(1 for x in part if x >= 3)
        print('   sizes %s, R = %d, t = %d: at least %d in c_0' % (tuple(sorted(part, reverse=True)), R, t, c0))
        least = min(least, c0)
print('   least:', least)

print('--- the nine structures of N_5 (T14): elements in full groups')
nine = [(((4, 4, 2, 2, 2),), 0), (((6, 2, 2, 2, 2),), 0), (((5, 1, 1, 1, 1), (1, 1, 1, 1, 1)), 0), (((3, 1, 1, 1, 1), (3, 1, 1, 1, 1)), 0),
        (((3, 3, 1, 1, 1), (1, 1, 1, 1, 1)), 0), (((4, 2, 2, 2, 2),), 2), (((3, 1, 1, 1, 1), (1, 1, 1, 1, 1)), 2), (((2, 2, 2, 2, 2),), 4),
        (((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)), 4)]
for groups, out in nine:
    infull = sum(sum(g) for g in groups)
    assert infull + out == 14
    print('   %s with %d outside: %d in full groups, %d full group(s)%s' % (groups, out, infull, len(groups), '; ALL IN ONE GROUP' if len(groups) == 1 and out == 0 else ''))

print('--- deals (k_X, k_Y, k_Z) of the five structures, and orbits under permutations of classes of equal size')
for s in ((4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)):
    deals = []
    for kx in itertools.product(*[range(c + 1) for c in s]):
        if sum(kx) != 8:
            continue
        rest = tuple(a - b for a, b in zip(s, kx))
        for ky in itertools.product(*[range(c + 1) for c in rest]):
            if sum(ky) != 6:
                continue
            deals.append((kx, ky, tuple(a - b for a, b in zip(rest, ky))))
    perms = [p for p in itertools.permutations(range(5)) if all(s[p[t]] == s[t] for t in range(5))]
    orb = set()
    for d in deals:
        orb.add(min(tuple(tuple(k[p[t]] for t in range(5)) for k in d) for p in perms))
    print('   %s: %d deals, %d orbits' % (s, len(deals), len(orb)))

print('--- the count 20 of (2) (case n_X = 0, n_Y = 8, n_Z > 2), by enumeration of all signings of eighteen elements')
S = rc.signs(18)
def count(kx, ky, kz, label):
    # elements: for each class t, X then Y then Z
    part = []; cl = []
    for t in range(5):
        for nm, k in (('X', kx), ('Y', ky), ('Z', kz)):
            part += [nm] * k[t]; cl += [t] * k[t]
    part = np.array(part); cl = np.array(cl)
    def sums(sel_pos, sel_neg):
        # class sums of the signing (eps on sel_pos, -eps on sel_neg)
        out = np.zeros((S.shape[0], 5))
        for t in range(5):
            out[:, t] = S[:, (cl == t) & (part == sel_pos)].sum(axis=1) - S[:, (cl == t) & (part == sel_neg)].sum(axis=1)
        return out
    sx = S[:, part == 'X'].sum(axis=1); sy = S[:, part == 'Y'].sum(axis=1); sz = S[:, part == 'Z'].sum(axis=1)
    e1 = sums('X', 'Z')      # eta' on X u Z
    e2 = sums('X', 'Y')      # eta on X u Y
    c1 = np.all(e1 == 2, axis=1) | np.all(e1 == -2, axis=1)
    five = np.all(e2 == e2[:, :1], axis=1) & (e2[:, 0] != 0)
    same = (np.abs(sx - sy) == 14)
    a = 2 * int((c1 & five).sum()); b = 2 * int((c1 & same & ~five).sum())
    a2 = 2 * int((c1 & five & (sy == sz)).sum()); b2 = 2 * int((c1 & same & ~five & (sy == sz)).sum())
    dif = 2 * int((c1 & (five | same) & ((sx == sy) | (sx == sz))).sum())
    print('   %s: k = %s %s %s: eta with five equal sums: %d; eta of fourteen equal signs: %d; total %d; of them with sigma(Y) = sigma(Z): %d and %d; with sigma(X) equal to another sum: %d'
          % (label, kx, ky, kz, a, b, a + b, a2, b2, dif))
# classes numbered c_a, c_b, c (or c_p), c', c_5
count((2, 0, 2, 2, 2), (0, 2, 2, 2, 0), (2, 2, 0, 0, 0), 'p = a')
count((0, 0, 4, 2, 2), (2, 2, 0, 2, 0), (2, 2, 0, 0, 0), 'p not in {a, b}')
