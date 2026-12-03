# refrun2.py -- (a) the constants of the table; (b) every row of 201..LAST and of 601, 602 by my own rules, (*) in integers;
# (c) the number of (O6) in the rows (a, c, 1), a, c odd, with S' alone (the (O3) form of (O6)) at every odd m of (b);
# (d) the fall of the family functions in steps of two; (e) the constant of I9 for the pairs of odd classes.
import sys, time
from fractions import Fraction as Fr
from reflib import Num, Fam, families, fam_split, splits, up6, ubar

LAST = int(sys.argv[1])
T = Num(5010)
M, Z = T.M, T.Z

# (a)
ev = max((Fr(T.b[r], Z[r]), r) for r in range(2, 201, 2))
print('(a) largest b(r)/Z(r), even r <= 200: %s at %d' % (up6(ev[0]), ev[1]))
print('    odd r <= 199 with b(r) > (3/4) M(r):', [r for r in range(1, 200, 2) if 4 * T.b[r] > 3 * M[r]])
print('    odd r <= 199 with os(r) > (11/20) M(r):', [r for r in range(3, 200, 2) if 20 * T.os[r] > 11 * M[r]])
print('    largest b(r)/M(r), odd: %s at %d; largest os(r)/M(r): %s at %d'
      % ((lambda t: (up6(t[0]), t[1]))(max((Fr(T.b[r], M[r]), r) for r in range(1, 200, 2)))
         + (lambda t: (up6(t[0]), t[1]))(max((Fr(T.os[r], M[r]), r) for r in range(3, 200, 2)))))
print('    even r <= 200 with O(r) > (1/4) Z(r):', [r for r in range(2, 201, 2) if 4 * T.O[r] > Z[r]])
print('    all table numbers even:', all(T.b[r] % 2 == 0 for r in range(1, 201)) and all(T.NP[r] % 2 == 0 for r in range(2, 201, 2))
      and all(T.NU[r] % 2 == 0 for r in range(1, 201)) and all(T.os[r] % 2 == 0 for r in range(3, 200, 2)))
sys.stdout.flush()

# (b), (c)
best = {}
fails = 0; nrows = 0
alt_best = (Fr(-1), None)
alt_fail = 0
r5E_smaller = 0; n_ac1odd = 0
for m in list(range(201, LAST + 1)) + [601, 602]:
    T._rows.clear()
    for sp in splits(m):
        nrows += 1
        if m % 2 == 0:
            k, row = T.even_row(sp)
            tot = T.NP[m] + row
            if 4 * tot > Z[m]:
                fails += 1
            sh = Fr(tot, Z[m])
            if sh > best.get(k, (Fr(-1),))[0]:
                best[k] = (sh, m, sp)
        else:
            res = T.odd_row(sp)
            k, row, osn = res[0], res[1], res[2]
            tot = T.NU[m] + row; tos = T.NU[m] + osn
            if 4 * tot > 3 * M[m] or 20 * tos > 11 * M[m]:
                fails += 1
            sh = Fr(tot, M[m]); sho = Fr(tos, M[m])
            if sh > best.get(k, (Fr(-1),))[0]:
                best[k] = (sh, m, sp)
            if sho > best.get(k + '/os', (Fr(-1),))[0]:
                best[k + '/os'] = (sho, m, sp)
            if len(res) == 4:           # (a, c, 1) with a, c odd: S' alone
                n_ac1odd += 1
                alt = Fr(T.NU[m] + res[3], M[m])
                if 20 * (T.NU[m] + res[3]) > 11 * M[m]:
                    alt_fail += 1
                if alt > alt_best[0]:
                    alt_best = (alt, m, sp)
                if osn < res[3]:
                    r5E_smaller += 1
print('(b) sizes 201..%d and 601, 602: first splits %d; rows that fail (*): %d' % (LAST, nrows, fails))
for k in sorted(best):
    print('    %-6s largest share %s at the size %d, row %s' % (k, up6(best[k][0]), best[k][1], best[k][2]))
print('(c) rows (a, c, 1) with a, c odd at these odd sizes: %d; with NU(m) + (the bound for S\') as the number for os: '
      'above 11/20: %d; largest %s at %d %s; rows where (R5) - E is the smaller of the two: %d'
      % (n_ac1odd, alt_fail, up6(alt_best[0]), alt_best[1], alt_best[2], r5E_smaller))
sys.stdout.flush()

# (d)
t0 = time.time()
ncmp = 0; rises = 0
for start, stop in ((601, 700), (1001, 1004), (2001, 2004), (5001, 5004)):
    prev = {}
    for m in range(start, stop + 1):
        F = Fam(T, m)
        cur = {}
        for kind, p in families(m % 2):
            cur[(kind, p)] = F.F(kind, p)
        old = prev.get(m % 2)
        if old is not None:
            for key, (f, fos) in cur.items():
                ncmp += 1
                if f > old[key][0]:
                    rises += 1
                if fos is not None:
                    ncmp += 1
                    if fos > old[key][1]:
                        rises += 1
        prev[m % 2] = cur
        if m in (5003, 5004):
            bb = max((v[0], k) for k, v in cur.items())
            print('    m = %d: largest F %s at %s' % (m, up6(bb[0]), bb[1]))
print('(d) F(m+2) <= F(m): comparisons %d on 601..700, 1001..1004, 2001..2004, 5001..5004; rises: %d; seconds %.0f'
      % (ncmp, rises, time.time() - t0))
sys.stdout.flush()

# (e) III of a row of one even class x and two odd classes y >= z, in units of Z(x) M(y) M(z):
#     PP(y, z)/(M(y) M(z)) + (O(x)/Z(x)) (O(y)/M(y)) (O(z)/M(z)), with O(x)/Z(x) = 1/4 (a large even class),
#     y, z table sizes or "large" (W = 3/4, V = 11/20); only pairs that occur in rows that are not heavy: y + z >= 201
def wv(r):
    if r == 'L':
        return T.W, T.V
    return Fr(T.b[r], M[r]), Fr(T.os[r], M[r])
cands = list(range(3, 200, 2)) + ['L']
bestk = (Fr(-1), None); n069 = 0; npairs = 0
for y in cands:
    for z in cands:
        if y != 'L' and (z == 'L' or z > y):
            continue
        if y != 'L' and y + z < 201:
            continue
        npairs += 1
        (wy, vy), (wz, vz) = wv(y), wv(z)
        k = wy * wz - (wy - vy) * (wz - vz) / 2 + Fr(1, 4) * wy * wz
        if k > Fr(69, 100):
            n069 += 1
        if k > bestk[0]:
            bestk = (k, (y, z))
print('(e) pairs (y, z) of odd classes of a row that is not heavy (table sizes with y + z >= 201, or y large): %d; '
      'with the constant above 0.69: %d; largest %s at %s; both large: %s'
      % (npairs, n069, up6(bestk[0]), bestk[1], up6(T.W**2 - (T.W - T.V)**2 / 2 + T.W**2 / 4)))
print('RESULT: done')
