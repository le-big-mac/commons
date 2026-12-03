# Referee RB, point 4: what the table for 26..38 needs of the text; b(25), os(25) from the Given numbers and U(25) alone;
# the odd rules against the odd tables' two coarser rules; T3 <= T1 by numbers.
from fractions import Fraction
from math import comb
from rblib import *

nums = Nums()
U = {m: U_of(m)[0] for m in range(5, 40, 2)}

print("== 25 elements: every row of Statement 2 with the Given numbers and U(25) = %d ==" % U[25])
rows = splits(25)
vals = sorted([(odd_row(s, nums, U[25]), s) for s in rows], reverse=True)
osv = sorted([(odd_os_row(s, nums, U[25]), s) for s in rows], reverse=True)
os7tab = {3: 0}
for m in range(5, 24, 2):
    os7tab[m] = max(odd_os_row(s, nums, NUo[m], o7=os7tab) for s in splits(m))
# the smaller of the Given os and the rule's os for the class of Remark O7
osbest = {a: min(os7tab[a], OSv.get(a, os7tab[a])) for a in os7tab}
os7 = sorted([(odd_os_row(s, nums, U[25], o7=osbest), s) for s in rows], reverse=True)
print("rows:", len(rows))
print("largest rows:", [(int(v), s) for v, s in vals[:5]])
print("b(25) <= %d ; times sqrt(25)/2^25 = %.5f" % (vals[0][0], float(vals[0][0]) * 5 / 2 ** 25))
print("largest os rows (O6):", [(int(v), s) for v, s in osv[:5]])
print("largest os rows with Remark O7 (os(a) = the smaller of the Given list and the rule):", [(int(v), s) for v, s in os7[:5]])
valsnoD = sorted([(odd_row(s, nums, U[25], useD=False), s) for s in rows], reverse=True)
assert [v for v, s in vals] == [v for v, s in valsnoD]
print("ASSERTED: rule D changes no row of 25")
print("PP(25,3) = O(25) + os(25) = %d + %d = %d (with O7: %d)" % (vals[0][0], osv[0][0], vals[0][0] + osv[0][0], vals[0][0] + os7[0][0]))

print()
print("== the odd rules against the odd tables' rules, m = 7..25 (Given numbers; U(25) at 25) ==")
worse = 0
ncmp3 = ncmp4 = 0
for m in range(7, 26, 2):
    for s in splits(m):
        if len(s) != 3 or 1 in s:
            continue
        nodd = sum(1 for c in s if c % 2)
        x, y, z = s
        if nodd == 3:
            mine = Ecount(s) + sprime_bound(s, ptab(s, nums))
            theirs = Ecount(s) + nums.NP(x + y) * 2 ** z + nums.NP(x + z) * 2 ** y + nums.NP(y + z) * 2 ** x
            ncmp3 += 1
        else:
            o = [c for c in s if c % 2][0]
            ev = [c for c in s if c % 2 == 0]
            R6, R6pp = r6pair(o, ev[0], ev[1], nums)
            mine = min(R6, R6pp)
            theirs = min(nums.NU(o + ev[0]) * 2 ** ev[1], nums.NU(o + ev[1]) * 2 ** ev[0])
            ncmp4 += 1
        if mine > theirs:
            worse += 1
            print("LARGER than the odd tables' rule:", s, mine, theirs)
assert worse == 0
print("ASSERTED: (O3) in %d rows and (O4) in %d rows (classes of at least 2) never larger than the odd tables' rules" % (ncmp3, ncmp4))

print()
print("== which numbers beyond the Given the odd sub-tables need (Statement 2, rows of r = 25..37) ==")


class Rec(Nums):
    def __init__(self):
        Nums.__init__(self)
        self.need = set()
        outer = self

        class D(dict):
            def __init__(s, name, base):
                dict.__init__(s, base)
                s.name = name

            def __missing__(s, k):
                outer.need.add((s.name, k))
                return 2
        self.b = D('b', self.b)
        self.NPd = D('NP', self.NPd)
        self.NUd = D('NU(odd)', self.NUd)


for r in range(25, 38, 2):
    rc = Rec()
    kinds = {}
    for s in splits(r):
        rc.need = set()
        odd_row(s, rc, 0)
        odd_os_row(s, rc, 0)
        nodd = sum(1 for c in s if c % 2)
        kind = {1: '(r)', 2: 'two classes', 3: 'three classes'}[len(s)]
        if len(s) == 3:
            kind = ('three odd' if nodd == 3 else 'one odd, two even') + (', a class of one' if 1 in s else '')
        if len(s) == 2 and s[1] == 1:
            kind = '(r-1,1)'
        kinds.setdefault(kind, [0, set()])
        kinds[kind][0] += 1
        kinds[kind][1] |= rc.need
    print("r = %d (NU(r) = U(r) = %d in every row):" % (r, U[r]))
    for kind in sorted(kinds):
        nd = kinds[kind][1]
        def fmt(name):
            ks = sorted(k for (n_, k) in nd if n_ == name)
            return '%s of %s' % (name, ks) if ks else ''
        print("   %-34s %3d rows; beyond the Given: %s" % (kind, kinds[kind][0], '; '.join(x for x in (fmt('NP'), fmt('b'), fmt('NU(odd)')) if x) or 'nothing'))

print()
print("== T3 <= T1 (Statement 3 (iii')), every pattern prime to 3 with need <= m, m = 5..40 (both parities) ==")


def cdeg(r):
    return Fraction(M(r), 2 ** r) if r >= 1 else Fraction(1)


def gamma(m, N):
    return max(2 * cdeg(r) * cdeg(max(m - 2 * r, r) - 2 * (N - 3)) for r in range(1, (m - 1) // 2 + 1))


def patterns(m):
    ps = [p for p in primes_upto(m) if p >= 5]
    out = []

    def rec(i, chosen):
        if i == len(ps):
            if chosen:
                q = max(p for p, j in chosen)
                s = max((j - 1) * (p - 1) for p, j in chosen)
                need = q + 2 * s
                if len(chosen) >= 2 and s == 0:
                    need = q + 1
                if need <= m:
                    out.append((q, s, len(chosen)))
            return
        rec(i + 1, chosen)
        p = ps[i]
        j = 1
        while p + 2 * (j - 1) * (p - 1) <= m:
            rec(i + 1, chosen + [(p, j)])
            j += 1
    rec(0, [])
    return out


npt = 0
nstrict = 0
for m in range(5, 41):
    for (q, s, k) in patterns(m):
        kap = s + q - 1 + (1 if k >= 2 else 0)
        T3 = Fraction(2, 2 ** kap) * cstar(m - 2 * kap + 2)
        N = s + q
        T1 = Fraction(4, 2 ** N) * gamma(m, N)
        assert T3 <= T1, (m, q, s, k)
        npt += 1
        nstrict += T3 < T1
print("ASSERTED: T3 <= T1 in %d cases (pattern, m), strictly in %d" % (npt, nstrict))
