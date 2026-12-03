# Referee RB, points 2 and 3: the odd rules against the exact values; rule D against (R4); U(m).
from fractions import Fraction
from math import comb
from rblib import *

nums = Nums()
exact = {m: Bv[m] for m in range(5, 24, 2)}
print("== point 2: odd rules (Statement 2) with T24's Given numbers, m = 5..23 ==")
rule_b = {}
rule_os = {}
rule_os7 = {3: 0}
for m in range(3, 24, 2):
    NUm = NUo[m]
    rows = splits(m)
    vals = [(odd_row(s, nums, NUm), s) for s in rows]
    valsnoD = [(odd_row(s, nums, NUm, useD=False), s) for s in rows]
    assert [v for v, s in vals] == [v for v, s in valsnoD], "rule D changes a row at m=%d" % m
    best = max(vals)
    osv = [(odd_os_row(s, nums, NUm), s) for s in rows]
    bos = max(osv)
    os7 = [(odd_os_row(s, nums, NUm, o7=rule_os7), s) for s in rows]
    bos7 = max(os7)
    rule_b[m] = best[0]
    rule_os[m] = bos[0]
    rule_os7[m] = bos7[0]
    row_m211 = odd_os_row((m - 2, 1, 1), nums, NUm) if m >= 3 else None
    # os never above the row number, row by row
    for (v, s), (o, s2) in zip(vals, osv):
        assert o <= v, (m, s)
    if m >= 5:
        assert best[0] >= exact[m], m
    print("m=%2d rows=%3d largest row %s = %d  exact b=%s  above by %s | os rule: %d at %s ; with O7 (recursive): %d at %s ; Given os=%s ; os row (m-2,1,1)=%s"
          % (m, len(rows), best[1], best[0], exact.get(m), (best[0] - exact[m]) if m >= 5 else '-', bos[0], bos[1], bos7[0], bos7[1],
             OSv.get(m), row_m211))
print("ASSERTED: for m = 5..23 the largest row is never below the exact b(m); os row <= row for every first split; rule D changes no odd row for m <= 23")
# second-largest rows
print("-- the three largest rows for each odd m, and the three largest os rows")
for m in range(5, 24, 2):
    NUm = NUo[m]
    vals = sorted([(odd_row(s, nums, NUm), s) for s in splits(m)], reverse=True)[:3]
    osv = sorted([(odd_os_row(s, nums, NUm), s) for s in splits(m)], reverse=True)[:3]
    print(m, vals, '| os:', osv)
# os rule against Given os list
print("-- os: rule minus Given list (positive: the rule's number is the larger)")
for m in sorted(OSv):
    print(m, 'rule', rule_os[m], 'rule with O7', rule_os7[m], 'Given', OSv[m], 'rule-Given', rule_os[m] - OSv[m], 'O7-Given', rule_os7[m] - OSv[m],
          'exact b', Bv[m], 'b - Z(m-1) - ... ')

print()
print("== point 3: rule D against (R4)/(R4'), rows of three classes of one parity; pairs with at most 24 elements (NP known) ==")


def cmpD(m):
    out = []
    for s in splits(m):
        if len(s) != 3:
            continue
        if len({c % 2 for c in s}) != 1:
            continue
        if max(s[0] + s[1], s[0] + s[2], s[1] + s[2]) > 24:
            out.append((s, 'needs NP beyond 24', None, None, None, None))
            continue
        p = ptab(s, nums)
        t, u, delta = sprime_terms(s, p)
        a = sprime_bound(s, p, useD=False)
        b = sprime_bound(s, p, useD=True)
        out.append((s, 'ok', delta < min(t), a, b, (delta, min(t))))
    return out


tot_rows = 0
for m in list(range(6, 39)):
    res = cmpD(m)
    ok = [r for r in res if r[1] == 'ok']
    beyond = [r for r in res if r[1] != 'ok']
    small = [r for r in ok if r[2]]
    changed = [r for r in ok if r[4] < r[3]]
    if m <= 24:
        tot_rows += len(ok)
    print("m=%2d rows of one parity: %3d (pairs<=24: %3d, beyond: %3d); delta < min t in %d; row's S' bound smaller with D in %d"
          % (m, len(res), len(ok), len(beyond), len(small), len(changed)))
    for r in small:
        print("     delta<min t: %s delta=%s min t=%s ; S' bound without D %s, with D %s%s" % (r[0], r[5][0], r[5][1], r[3], r[4], '  CHANGED' if r[4] < r[3] else ''))
print("rows of three classes of one parity with at most 24 elements in all (m = 6..24):", tot_rows)
m24 = [r for r in cmpD(24)]
print("T24's own table: rows of three even classes:", len(m24), "; changed by D:", sum(1 for r in m24 if r[1] == 'ok' and r[4] < r[3]))

print()
print("== U(m), Statement 3 (own enumeration of the patterns prime to 3) ==")
textU = dict(zip(range(5, 40, 2), [2, 10, 36, 130, 494, 1780, 6370, 23750, 88876, 330946, 1241204, 4664560, 17713138, 67629926,
                                    259283380, 996494992, 3844076506, 14857376820]))
textpat = dict(zip(range(5, 40, 2), [1, 2, 3, 4, 9, 17, 18, 39, 75, 81, 158, 177, 197, 400, 679, 767, 941, 1679]))
for m in range(5, 40, 2):
    Um, npat, tot = U_of(m)
    flag = 'equal to the text' if (Um == textU[m] and npat == textpat[m]) else 'DIFFERS from the text (%d, %d patterns)' % (textU[m], textpat[m])
    extra = ''
    if m <= 23:
        extra = ' ; NU(m) Given %d ; U - NU = %d' % (NUo[m], Um - NUo[m])
        assert Um >= NUo[m]
    print("U(%d) = %d from %d patterns ; U/M(m) = %.4f ; %s%s" % (m, Um, npat, Um / M(m), flag, extra))
    assert Um == textU[m] and npat == textpat[m]
print("ASSERTED: U(m) and the numbers of patterns equal the text's for m = 5..39; U(m) >= NU(m) for m <= 23")
