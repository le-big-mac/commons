"""T24: what the 50 closed rows of Theorem A24 need of each "Given" number (the like of T22's Remarks B and B').
Each number is raised ALONE, the others held, and the table (tables24.rows24, with the case lists of Lemmas L213 and L195
formed again from the raised numbers) is evaluated: (1) for b(18), ..., b(23): the rows whose number changes when b(r)
rises by 2; (2) for each number of a list: the largest value at which all 50 rows are still closed, and the row that opens
first above it.  Arithmetic only; nothing is a proof.  usage: sens24.py"""
from math import comb
import tables24 as T
P = dict(S19=57346, O1=215998)          # T19's Lemma S19; O21's Theorem O (O1)
def L213():
    i = T.NUo[21] + T.NP[20]
    return i, max(T.b[21] + i, 2 * P['O1']), T.b[21] + i, 2 * P['O1']
def L195(nn=False):
    NC, BC, OC = T.NUo[19], T.b[19], P['S19']
    mC = max((T.b[a] * T.b[19 - a], (a, 19 - a)) for a in range(10, 19))
    for sp in T.splits(19):
        if len(sp) == 3 and sp != (17, 1, 1): mC = max(mC, (T.b[sp[0]] * T.b[sp[1]] * T.b[sp[2]], sp))
    m = mC[0]; s3 = 2 * comb(17, 9); oth = T.NP[18]; cs = {}
    cs['K (3,1,1), j_K < j_C'] = (6 if nn else 8) * NC
    cs['K (3,1,1), j_K = j_C, C (17,1,1)'] = (0 if nn else 2 * NC) + 3 * s3 + 6 * oth
    cs['K (3,1,1), j_K = j_C'] = (0 if nn else 2 * NC) + 6 * OC
    cs['K (3,1,1), j_K > j_C'] = 2 * BC + 6 * m
    cs['K (3,2), j_K >= j_C'] = 2 * BC + 4 * m
    cs['K (3,2), j_K < j_C'] = (0 if nn else 2 * NC) + 4 * BC
    cs['K another 3-split'] = 2 * BC
    return max(cs.values()), cs, mC
assert L213() == T.L213() and L195() == T.L195() and L195(True) == T.L195(True)
T.L213 = L213; T.L195 = L195
def rows():
    for r in T.b: T.O[r] = T.b[r] - T.Z(r)
    T.NUo[15] = NU15[0]
    return {r[0]: r[8] for r in T.rows24(NU15[0])}
NU15 = [1202]
base = rows(); closed0 = {sp for sp, v in base.items() if v <= T.TARGET}
assert len(closed0) == 50
def setter(kind, key):
    if kind == 'b': return (lambda: T.b[key]), (lambda v: T.b.__setitem__(key, v))
    if kind == 'NP': return (lambda: T.NP[key]), (lambda v: T.NP.__setitem__(key, v))
    if kind == 'NU': return ((lambda: NU15[0]), (lambda v: NU15.__setitem__(0, v))) if key == 15 else ((lambda: T.NUo[key]), (lambda v: T.NUo.__setitem__(key, v)))
    if kind == 'os': return (lambda: T.OS24[key]), (lambda v: T.OS24.__setitem__(key, v))
    return (lambda: P[key]), (lambda v: P.__setitem__(key, v))
def opened(): return sorted(sp for sp in closed0 if rows()[sp] > T.TARGET)
print('(1) the rows whose number changes when b(r) alone rises by 2:')
for r in range(18, 24):
    get, put = setter('b', r); v0 = get(); put(v0 + 2); now = rows(); put(v0); rows()
    ch = [sp for sp in base if now[sp] != base[sp]]
    print('   b(%d) = %d: %s' % (r, v0, ', '.join('%s%s' % (str(sp).replace(' ', ''), '' if sp in closed0 else ' (open)') for sp in ch) or 'no row'))
print('(2) each number raised alone: the largest value at which all 50 closed rows stay closed, and the rows that open first above it (searched up to the value plus 2000000):')
LIST = [('b', r) for r in range(7, 23)] + [('NP', r) for r in (10, 12, 14, 16, 18, 20, 22, 24)] + [('NU', r) for r in (9, 11, 13, 15, 17, 19, 21, 23)] + [('os', r) for r in (5, 7, 9, 11, 13, 15, 17, 19)] + [('S19', 'S19'), ('O1', 'O1')]
for kind, key in LIST:
    get, put = setter(kind, key); v0 = get(); lo, hi = v0, v0 + 2000000
    put(hi)
    if not opened(): put(v0); rows(); print('   %s(%s) = %d: no closed row opens' % (kind, key, v0)); continue
    while hi - lo > 1:
        mid = (lo + hi) // 2; put(mid)
        if opened(): hi = mid
        else: lo = mid
    put(hi); first = opened(); put(v0); rows()
    print('   %s(%s) = %d: closed up to %d (%d of room); above it open: %s' % (kind, key, v0, lo, lo - v0, ', '.join(str(sp).replace(' ', '') for sp in first)))
assert rows() == base
NU15[0] = 1204; now = rows(); NU15[0] = 1202
print('(3) with 1204 for NU(15) = 1202: rows whose number changes: %d; closed rows that open: %d; the row (9,9,6): %d' % (sum(1 for sp in base if now[sp] != base[sp]), sum(1 for sp in closed0 if now[sp] > T.TARGET), now[(9, 9, 6)]))
mixed = [sp for sp in T.splits(24) if len(sp) == 3 and sp[2] > 1 and not all(r % 2 == 0 for r in sp)]
R = T.Rules(T.NP, T.OS24)
less = [sp for sp in mixed if R.R6pp(*([r for r in sp if r % 2 == 0] + [r for r in sp if r % 2])) < R.R6(*([r for r in sp if r % 2 == 0] + [r for r in sp if r % 2]))]
print('(4) rows of one even and two odd classes (each of at least two elements): %d; (R6\'\') is smaller than (R6) in %d of them: %s' % (len(mixed), len(less), ', '.join(str(sp).replace(' ', '') for sp in less)))
print('(5) first splits with a class of odd size: %d, all closed: %s; the largest of them: %s' % (sum(1 for sp in base if any(r % 2 for r in sp)), all(base[sp] <= T.TARGET for sp in base if any(r % 2 for r in sp)), max((base[sp], sp) for sp in base if any(r % 2 for r in sp))))
# (6) Remark OS': (R3) by case.  f(T, o, T', o') = T T' - (T - o)(T' - o')/2 increases with each variable (o <= T, o' <= T').
def f(Tt, o, T2, o2): return Tt * T2 - (Tt - o) * (T2 - o2) // 2
c17 = [('(15,1,1)', 17394, 4448 + 136), ('another 3-split', 15344, 15344)]
c15 = [('(13,1,1)', 4654, 1202 + 34), ('another 3-split', 4384, 4384)]
v17 = [(f(Tt, o, 28, 8), name, Tt, o) for name, Tt, o in c17]; v15 = [(f(Tt, o, 96, 30), name, Tt, o) for name, Tt, o in c15]
print('(6) (R3) by the case of the larger class: (17,7): %s; the larger %d; the row %d (%d to spare); the table has %d' % ('; '.join('%s (T, o) = (%d, %d): %d' % (nm, Tt, o, v) for v, nm, Tt, o in v17), max(v17)[0], max(v17)[0] + T.NP[24], T.TARGET - max(v17)[0] - T.NP[24], base[(17, 7)]))
print('    (15,9): %s; the larger %d; the row %d (%d to spare); the table has %d' % ('; '.join('%s (T, o) = (%d, %d): %d' % (nm, Tt, o, v) for v, nm, Tt, o in v15), max(v15)[0], max(v15)[0] + T.NP[24], T.TARGET - max(v15)[0] - T.NP[24], base[(15, 9)]))
assert max(v17)[0] <= base[(17, 7)] - T.NP[24] and max(v15)[0] <= base[(15, 9)] - T.NP[24] and f(17394, 15344, 28, 8) == base[(17, 7)] - T.NP[24] and f(4654, 4384, 96, 30) == base[(15, 9)] - T.NP[24]
b2 = dict(base); b2[(17, 7)] = max(v17)[0] + T.NP[24]; b2[(15, 9)] = max(v15)[0] + T.NP[24]; b3 = dict(b2); b3[(18, 4, 2)] = 350064 + 13068 + 12 * 8468 + T.NP[24]
for name, tb in (('the table', base), ('with Remark OS\'', b2), ('with Remark OS\' and Remark R1842\' (iii)', b3)):
    cl = sorted(((v, sp) for sp, v in tb.items() if v <= T.TARGET), reverse=True); od = sorted(((v, sp) for sp, v in tb.items() if any(r % 2 for r in sp)), reverse=True)
    print('    %s: the largest closed rows: %s; the largest rows with a class of odd size: %s; so above %d only the open rows, and with an odd class at most %d' % (name, '; '.join('%s %d' % (str(sp).replace(' ', ''), v) for v, sp in cl[:3]), '; '.join('%s %d' % (str(sp).replace(' ', ''), v) for v, sp in od[:3]), cl[0][0] + T.Z(24), od[0][0] + T.Z(24)))
# (7) two "what if" lines of part 6
for z, why in ((8468, "W18's Theorem 8"), (8488, 'without T14\'s Remark N14\''), (8526, 'without T16\'s Remark P86\''), (8558, 'without both')):
    print('(7) (18,4,2) with |Z(X)| <= %d (%s): 350064 + 13068 + %d + %d = %d (%+d against %d)' % (z, why, 12 * z, T.NP[24], 350064 + 13068 + 12 * z + T.NP[24], 350064 + 13068 + 12 * z + T.NP[24] - T.TARGET, T.TARGET))
print('    (21,3) with T21\'s 245886 for O21\'s 215998: III <= %d, row %d (%+d); with O21\'s Theorem O\' (210194): III <= %d, row %d' % (max(2 * 245886, T.b[21] + 65016), max(2 * 245886, T.b[21] + 65016) + T.NP[24], max(2 * 245886, T.b[21] + 65016) + T.NP[24] - T.TARGET, max(2 * 210194, T.b[21] + 65016), max(2 * 210194, T.b[21] + 65016) + T.NP[24]))
# (8) the "Given" numbers as the programs hold them, and the small arithmetic of the text
assert rows() == base and T.NUo[15] == 1202
print('(8) b(r), r = 1..23: %s' % ', '.join(str(T.b[r]) for r in range(1, 24)))
print('    O(r) = b(r) - Z(r): %s' % ', '.join('%d: %d' % (r, T.O[r]) for r in range(1, 24)))
print('    NP(r), r = 2, 4, ..., 24: %s; NU(r), r = 1, 3, ..., 23: %s; os(r), r = 3, 5, ..., 21: %s' % (', '.join(str(T.NP[r]) for r in range(2, 25, 2)), ', '.join(str(T.NUo[r]) for r in range(1, 24, 2)), ', '.join(str(T.OS24[r]) for r in range(3, 22, 2))))
print('    pair lemmas of the open rows: %s' % ', '.join('%s: %d' % (k, v[0]) for k, v in T.PAIR.items()))
print('    C(24,12) = %d; 2^24 = %d; C(18,10) = %d; C(18,9) = %d; 2 C(17,9) = %d; 2 C(19,10) = %d; 2*16668 = %d; 4*2178 = %d; 4*2178 + 2*1088 = %d; 12*8984 = %d; 6*2178 = %d; 668516 - 501954 = %d; 501954 - 30928 = %d; 501954 - 30928 - 159192 = %d' % (
    comb(24, 12), 2 ** 24, comb(18, 10), comb(18, 9), 2 * comb(17, 9), 2 * comb(19, 10), 2 * 16668, 4 * 2178, 4 * 2178 + 2 * 1088, 12 * 8984, 6 * 2178, 668516 - 501954, 501954 - 30928, 501954 - 30928 - 159192))
