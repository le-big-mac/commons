# flatmax.py -- (1) my tables against the author's salib.direct_tables and against np-star.tsv;
# (2) every list of cells of m elements at a prime power: the exact number of signings with all cells
#     flat and sum not 0, and Lemma A3's number prod a - prod b, against the table terms V_k, Pi°_k.
# Usage: flatmax.py MTAB MENUM
import sys, time, importlib.util
from math import comb
from fractions import Fraction as F
import mydirect as my

t0 = time.time()
MTAB = int(sys.argv[1])
MENUM = int(sys.argv[2])
MOTHER = int(sys.argv[3]) if len(sys.argv) > 3 else MTAB
MTAB5 = MTAB
SA = '/home/agent3/lean/lift-check/even/below/sa/'
spec = importlib.util.spec_from_file_location('salib', SA + 'salib.py')
salib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(salib)

fails = 0
# ---------------------------------------------------------------- (1) tables
for p in (5, 7, 11, 13):
    MTAB = MTAB5 if p == 5 else min(MTAB5, MOTHER)
    Xint, Aint = salib.cell_tables(p, MTAB)
    if p == 5:
        ex = [0] * (MTAB + 1)
        for R in range(5, MTAB + 1):
            v, a = salib.x_exact(5, R)
            ex[R] = v
        # the author's sum of maxima against mine, and the author's exact maximum against mine
        for R in range(2, MTAB + 1):
            sx, ex_x, sa, ex_a = my.full_cell(5, R) if R >= 5 else (0, (0, None), 0, (0, None))
            if sx != Xint[R] or ex_x[0] != ex[R]:
                fails += 1
                print('FAIL X', p, R, sx, Xint[R], ex_x, ex[R])
        Xint = ex
    cmpX = cmpA = 0
    for R in range(2, MTAB + 1):
        cmpX += 1
        if R % 2 == 0 and my.X(p, R) != Xint[R]:
            fails += 1
            print('FAIL X', p, R, my.X(p, R), Xint[R])
        cmpA += 1
        if my.A(p, R) != Aint[R]:
            fails += 1
            print('FAIL A', p, R, my.A(p, R), Aint[R])
    Dt, Vt, Pot = salib.direct_tables(Xint, Aint, MTAB, MTAB // 2)
    cmpD = 0
    for m in range(2, MTAB + 1, 2):
        for k in range(1, m // 2 + 1):
            cmpD += 1
            if my.V(p, k, m) != Vt[k][m] or my.PiO(p, k, m, 2) != Pot[k][m] or my.Dk(p, k, m) != Dt[k][m]:
                fails += 1
                print('FAIL D', p, k, m, my.V(p, k, m), Vt[k][m], my.PiO(p, k, m, 2), Pot[k][m])
    print('p = %d: my X, A (R = 2..%d) and V_k, Pi°_k, D_k (even m <= %d, every k): %d + %d + %d comparisons with salib; failures so far %d; %.1f s'
          % (p, MTAB, MTAB, cmpX, cmpA, cmpD, fails, time.time() - t0), flush=True)

# np-star.tsv, column Direct(5,1), six decimals
MTAB = MTAB5
rows = [l.rstrip('\n').split('\t') for l in open(SA + 'np-star.tsv')]
head = rows[0]
ci = head.index('Direct(5,1)')
ntsv = 0
worst = 0.0
kwhere = {}
for r in rows[1:]:
    m = int(r[0])
    if m > MTAB:
        continue
    v, k = my.direct_int(5, 1, m)
    kwhere[m] = k
    diff = abs(float(F(v, 2 ** m)) - float(r[ci]))
    worst = max(worst, diff)
    ntsv += 1
    if diff > 5.1e-7:
        fails += 1
        print('FAIL tsv', m, float(F(v, 2 ** m)), r[ci])
print('np-star.tsv column Direct(5,1): %d rows (even m from 10 to %d) against my 2^-m * direct_int(5,1,m): largest difference %.2e (the file has six decimals); failures so far %d'
      % (ntsv, MTAB, worst, fails))
print('number of cells at which my Direct(5,1,m) is taken:', sorted(set((k, min(m for m in kwhere if kwhere[m] == k), max(m for m in kwhere if kwhere[m] == k)) for k in set(kwhere.values()))))
print('even m from 10 to %d at which Direct(5,1,m) is taken with two cells:' % MTAB, sorted(m for m in kwhere if kwhere[m] == 2), ' with more:', sorted(m for m in kwhere if kwhere[m] not in (1, 2)))
qs = [(F(my.full_cell(5, R)[0], my.full_cell(5, R)[1][0]), R) for R in range(10, MTAB + 1) if my.full_cell(5, R)[1][0]]
assert all(q >= 1 for q, R in qs)
print('p = 5, R = 10..%d: sum of maxima over the exact maximum of the sum: never below 1; largest %.4f at R = %d' % (MTAB, float(max(qs)[0]), max(qs)[1]))
print('one-cell lists of the exact maximum, m = 26, 28, 30, 40, 100, 190:', [my.full_cell(5, R)[1] for R in (26, 28, 30, 40, 100, 190) if R <= MTAB])
print('2^26 * Direct(5,1,26) =', my.direct_int(5, 1, 26), ' the one-cell list:', my.full_cell(5, 26)[1])
for (p, j) in ((5, 1), (5, 2), (5, 3), (7, 1), (7, 2), (11, 1), (13, 1)):
    print('  2^m * Direct(%d, %d, m), m = 10..30:' % (p, j), [my.direct_int(p, j, m) for m in range(10, 31, 2)])

# ---------------------------------------------------------------- (2) every list of cells
def cell_types(p, R):
    """the kinds of cells of R >= 2 elements that can be flat, as (name, dist, full, odd):
    dist[u] = number of signings of the cell that are flat with value u.
    A cell that is not p-full is flat only with value 0; among those of R elements the single subclass
    has the largest number C(R, R/2) (Vandermonde), so only that one is kept: it is at least as large
    in both numbers that are maximised.  Every p-full list of one parity is kept."""
    out = []
    if R % 2 == 0:
        out.append((('nf', R), {0: comb(R, R // 2)}, False, False))
    if R >= p:
        lo = 2 if R % 2 == 0 else 1
        for ps in my.parts_one_parity(R, p, lo):
            dist = {}
            u0 = 1
            for n in ps:
                u0 *= my.bino(n, 0)
            if u0:
                dist[0] = u0
            for u in range(1, ps[0] + 1):
                t = 1
                for n in ps:
                    t *= my.bino(n, u)
                if t:
                    dist[u] = t
                    dist[-u] = t
            out.append((ps, dist, True, R % 2 == 1))
    return out


def conv(d1, d2):
    out = {}
    for u, x in d1.items():
        for w, y in d2.items():
            out[u + w] = out.get(u + w, 0) + x * y
    return out


def run_lists(p, m):
    """all multisets of cells with sizes adding up to m; per number k of cells and per case
    ('even': no odd cell, 'odd': some odd cell) the largest of
      exact = #(all flat, sum of the values != 0)   [= #(bad at d, not at 1)]
      a3    = prod a - prod b (times 2^m)            [Lemma A3 (ii)]
      sx    = sum_i x_i prod_{c != i} a_c (times 2^m) [Lemma A3 (iii), no odd cell]
      pa    = prod a (times 2^m)"""
    types = []
    for R in range(2, m + 1):
        for t in cell_types(p, R):
            types.append((R,) + t)
    res = {}
    nlists = 0

    def rec(start, left, chosen):
        nonlocal nlists
        if left == 0:
            nlists += 1
            k = len(chosen)
            dist = {0: 1}
            pa = 1
            pb = 1
            anyodd = False
            anyfull = False
            for (R, name, d, full, odd) in chosen:
                dist = conv(dist, d)
                a = sum(d.values())
                pa *= a
                pb *= d.get(0, 0)
                anyodd |= odd
                anyfull |= full
            exact = pa - dist.get(0, 0)
            a3 = pa - pb
            sx = 0
            for i, (R, name, d, full, odd) in enumerate(chosen):
                a = sum(d.values())
                sx += (a - d.get(0, 0)) * (pa // a)
            assert exact <= a3 <= sx
            case = 'odd' if anyodd else 'even'
            key = (k, case)
            cur = res.setdefault(key, dict(exact=(0, None), a3=(0, None), sx=(0, None), pa=(0, None), n=0, nfull=0))
            cur['n'] += 1
            cur['nfull'] += anyfull
            names = tuple(c[1] for c in chosen)
            for nm, val in (('exact', exact), ('a3', a3), ('sx', sx), ('pa', pa)):
                if val > cur[nm][0]:
                    cur[nm] = (val, names)
            return
        for i in range(start, len(types)):
            R = types[i][0]
            if R > left:
                break
            if left - R == 1:
                continue
            rec(i, left - R, chosen + [types[i]])

    types.sort(key=lambda t: t[0])
    rec(0, m, [])
    return res, nlists


tot_lists = 0
tot_checks = 0
print()
print('Every list of cells (the kinds that can be flat; cells not p-full by the single subclass):')
print('p m k case | lists | exact max #(all flat, sum != 0) | max 2^m(prod a - prod b) | the table term | exact/table')
sharp = {}
for p in (5, 7, 11, 13):
    for m in range(10, MENUM + 1, 2):
        res, nl = run_lists(p, m)
        tot_lists += nl
        for (k, case) in sorted(res):
            cur = res[(k, case)]
            if case == 'even':
                term = my.V(p, k, m)
                # the table bounds sum_i x_i prod a
                ok = cur['sx'][0] <= term and cur['a3'][0] <= term
            else:
                term = my.PiO(p, k, m, 2)
                ok = cur['pa'][0] <= term and cur['a3'][0] <= term
            tot_checks += 1
            if not ok or cur['a3'][0] > my.Dk(p, k, m):
                fails += 1
                print('FAIL lists', p, m, k, case, cur, term)
            if cur['a3'][0] > 0 and (m in (10, 14, 16, 18, 26) or (m == MENUM)):
                print(p, m, k, case, '|', cur['n'], '|', cur['exact'][0], cur['exact'][1], '|', cur['a3'][0], '|', term, '|',
                      '%.4f' % (cur['exact'][0] / term) if term else '-')
        # the maximum over k >= G against Direct, for the ranks 1, 2, 3
        for j in (1, 2, 3):
            G = 1 + (j - 1) * (p - 1)
            ex = max([res[key]['exact'][0] for key in res if key[0] >= G], default=0)
            a3 = max([res[key]['a3'][0] for key in res if key[0] >= G], default=0)
            d = my.direct_int(p, j, m)[0]
            tot_checks += 1
            if a3 > d or ex > d:
                fails += 1
                print('FAIL direct', p, j, m, ex, a3, d)
            sharp[(p, j, m)] = (ex, a3, d)
    print('  p = %d done, %.1f s' % (p, time.time() - t0), flush=True)
print()
print('p j m : exact max of #(all flat, sum != 0) over the lists with k >= G | max of 2^m(prod a - prod b) | 2^m Direct | exact/Direct')
for key in sorted(sharp):
    ex, a3, d = sharp[key]
    if d:
        print(key, ':', ex, '|', a3, '|', d, '|', '%.4f' % (ex / d))
print()
print('lists run through:', tot_lists, ' comparisons with table terms:', tot_checks, ' FAILURES IN ALL:', fails)
print('done %.1f s' % (time.time() - t0))
