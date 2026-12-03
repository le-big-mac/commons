# rowsmine.py -- referee: the rows that are not heavy, by R's rules in integers with the numbers of 3.0,
# each held against the estimate of its case of (P3); own case split, own counts.
# usage: rowsmine.py mode m [m ...]   mode: all | mixed | near
import sys, time
from reflib import *
load_table()
nu = NU_BAR
PI = Fr(314159, 100000)
def K(n0, c0):
    assert n0 >= 2 * c0
    return sqrt_up(Fr(2 * (n0 + 1)) / (PI * c0 * (n0 - c0)))
def rG(m0, s0):
    assert 3 * s0 <= 2 * m0
    return sqrt_up(2 / (PI * (min(Fr(s0 * (m0 - s0)), Fr(2 * m0 * m0, 9)) / (m0 + 1))))
ths, ws, vs = Fr(5, 4), Fr(4, 5), Fr(os_(25), M(25))
K3 = (ws * ws + 2 * ws * vs - vs * vs) / 2 + (ths - 1) * ws * ws
r2019 = sqrt_up(Fr(20, 19))
EST = {
 "(b')": nu + ((1 + UBAR) ** 2 - 1) * K(602, 202),
 "(c')": nu + (WBAR**2 + 2*WBAR*VBAR - VBAR**2) / 2 * K(602, 201),
 "(d')": nu + rG(602, 202) + nu * (3 + sqrt_up(Fr(3, 2))),
 "(e')": nu + (1 + nu) * ub(201) * K(603, 201),
 "(f')1": nu + ub(201) * sqrt_up(Fr(800 * 603) / (19 * PI * 602 * 602)) + nu * sqrt_up(Fr(10)) + K3 * rG(602, 201),
 "(f')2a": nu + ub(571) * r2019 + K3 * Fr(3, 8) * sqrt_up(Fr(2 * 573) / (PI * 101 * 471)) * r2019,
 "(f')2b": nu + ub(201) * sqrt_up(Fr(2 * 2021) / (PI * 201 * 1819)) + nu * r2019
           + K3 * Fr(1, 2) * sqrt_up(2 / (102 * PI)) * sqrt_up(Fr(2021 * 10, 9 * 2020)),
 "(O2')": ub(601) + (1 + UBAR) * WBAR * K(601, 201),
 "(O3')": ub(601) + rG(601, 202) + WBAR * ws * ws * rG(601, 202) + nu * (3 + sqrt_up(Fr(3 * 602, 2 * 601))),
 "(O4')a": ub(601) + ub(451) * sqrt_up(Fr(4 * 602, 3 * 601)) + ws * ths * ths * rG(601, 201),
 "(O4')b": ub(601) + ub(201) * sqrt_up(Fr(32 * 602) / (3 * PI * 601 * 601)) + nu * sqrt_up(Fr(2 * 602, 601)) + ws * ths * ths * rG(601, 201),
 "(O5')": ub(601) + (1 + nu) ** 2 * K(602, 201),
}
# pieces of (f') for a finer comparison: (II estimate, III estimate)
PIECE = {
 "(f')1": (ub(201) * sqrt_up(Fr(800 * 603) / (19 * PI * 602 * 602)) + nu * sqrt_up(Fr(10)), K3 * rG(602, 201)),
 "(f')2a": (ub(571) * r2019, K3 * Fr(3, 8) * sqrt_up(Fr(2 * 573) / (PI * 101 * 471)) * r2019),
 "(f')2b": (ub(201) * sqrt_up(Fr(2 * 2021) / (PI * 201 * 1819)) + nu * r2019,
            K3 * Fr(1, 2) * sqrt_up(2 / (102 * PI)) * sqrt_up(Fr(2021 * 10, 9 * 2020))),
}

def case_of(m, cl):
    cl = sorted(cl, reverse=True)
    if len(cl) == 1 or (len(cl) == 2 and cl[1] == 1):
        return 'trivial'
    small = sum(cl[1:])
    if small <= 200:
        return 'heavy'
    if m % 2 == 0:
        if len(cl) == 2:
            return "(b')" if cl[1] % 2 == 0 else "(c')"
        if cl[2] == 1:
            return "(e')"
        if all(t % 2 == 0 for t in cl):
            return "(d')"
        x = [t for t in cl if t % 2 == 0][0]; z = min(t for t in cl if t % 2 == 1)
        if 20 * z > m:
            return "(f')1"
        return "(f')2a" if z <= x else "(f')2b"
    if len(cl) == 2:
        return "(O2')"
    if cl[2] == 1:
        return "(O5')"
    if all(t % 2 == 1 for t in cl):
        return "(O3')"
    z = min(t for t in cl if t % 2 == 0)
    return "(O4')a" if 4 * z <= m else "(O4')b"

def splits(m):
    yield (m,)
    for c in range(1, m // 2 + 1):
        yield (m - c, c)
    for r in range(1, m // 3 + 1):
        for q in range(r, (m - r) // 2 + 1):
            yield (m - q - r, q, r)

def do_row(m, cl, case, best, cnt, skip3):
    unit = M(m)
    if m % 2 == 0:
        if skip3 and case == "(d')":
            return
        kind, row = even_row(cl)
        tot = NP(m) + row
        sh = Fr(tot, unit)
        if case in PIECE:
            ev = [t for t in cl if t % 2 == 0]; od = sorted([t for t in cl if t % 2 == 1], reverse=True)
            x = ev[0]; y, z = od
            ii = II_mixed(x, y, z)[0]; iii = Z(x) * PP(y, z) + O(x) * O(y) * O(z)
            assert ii + iii == row
            assert Fr(ii, unit) <= PIECE[case][0], ('II piece', m, cl, case)
            assert Fr(iii, unit) <= PIECE[case][1], ('III piece', m, cl, case)
            for nm, v in ((case + ' II', Fr(ii, unit)), (case + ' III', Fr(iii, unit))):
                if nm not in best or v > best[nm][0]:
                    best[nm] = (v, cl)
        assert sh <= EST[case], ('ROW ABOVE ESTIMATE', m, cl, case, float(sh))
        assert 4 * tot <= unit
    else:
        if skip3 and case == "(O3')":
            return
        kind, row, osn = odd_row(cl)
        assert osn <= row
        tot = NU(m) + row
        sh = Fr(tot, unit)
        assert sh <= EST[case], ('ROW ABOVE ESTIMATE', m, cl, case, float(sh))
        assert 4 * tot <= 3 * unit and 20 * (NU(m) + osn) <= 11 * unit
    cnt[case] = cnt.get(case, 0) + 1
    if case not in best or sh > best[case][0]:
        best[case] = (sh, cl)

mode = sys.argv[1]
ZMAX, DMAX = 42, 14
if mode.startswith('near:'):
    _, a, b_ = mode.split(':'); ZMAX, DMAX = int(a), int(b_); mode = 'near'
for m in [int(a) for a in sys.argv[2:]]:
    t0 = time.time()
    best = {}; cnt = {}; n_all = 0; n_heavy = 0; n_triv = 0
    if mode in ('all', 'mixed'):
        for cl in splits(m):
            n_all += 1
            case = case_of(m, cl)
            if case == 'heavy':
                n_heavy += 1; continue
            if case == 'trivial':
                n_triv += 1; continue
            do_row(m, cl, case, best, cnt, mode == 'mixed')
        print('m = %d (%s): first splits %d; (m),(m-1,1): %d; heavy: %d; not heavy: %d' % (m, mode, n_all, n_triv, n_heavy, n_all - n_triv - n_heavy))
    else:
        # near: rows of one class of the other parity with a small smallest class, near the border of "heavy"
        seen = set()
        par = m % 2
        for z in range(3 - par, ZMAX, 2):                 # z of the parity of the two like classes: odd for even m, even for odd m
            for d in range(0, DMAX):
                w = 201 - z + d                          # the middle class
                if w < z:
                    continue
                rest = m - w - z
                cl = tuple(sorted((rest, w, z), reverse=True))
                if cl in seen or min(cl) < 1:
                    continue
                seen.add(cl)
                # the parities must be: exactly one class of the parity other than the two others, classes >= 2 (>= 3 if odd)
                odd = [t for t in cl if t % 2 == 1]
                if (m % 2 == 0 and len(odd) != 2) or (m % 2 == 1 and len(odd) != 1) or min(cl) == 1:
                    continue
                case = case_of(m, cl)
                if case in ('heavy', 'trivial'):
                    continue
                do_row(m, cl, case, best, cnt, False)
        print('m = %d (near): rows formed %d' % (m, sum(cnt.values())))
    for k in sorted(best):
        if k in EST:
            print('   %-8s rows %7d  largest %s at %s   estimate %s' % (k, cnt[k], dec_up(best[k][0]), best[k][1], dec_up(EST[k])))
        else:
            print('   %-12s           largest %s at %s' % (k, dec_up(best[k][0]), best[k][1]))
    print('   seconds %.1f' % (time.time() - t0), flush=True)
print('RESULT rowsmine: no row above the estimate of its case; (*) holds in integers for every row formed')
