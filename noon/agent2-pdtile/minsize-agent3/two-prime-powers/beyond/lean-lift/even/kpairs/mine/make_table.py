"""agent3, 29 November 2026.  The table of the combination text, made from the two programs' output files
(P3's table_s.py: mine/table-s-*.out and p3/table-s-14671_1000000.out; its referee's p3check.table through my driver:
mine/check_with_referee_table*.out).  For each s: parse both, assert that they agree, print one Markdown row.
usage: python make_table.py   (run in kpairs/)"""
import re, sys
from fractions import Fraction as Fr
from decimal import Decimal, ROUND_CEILING
ROWS = [('14671/1000000', 'p3/table-s-14671_1000000.out', 'mine/check_with_referee_table.14671.out', "section 21's first text, Theorem 2 (0)"),
        ('13622/1000000', 'mine/table-s-13622_1000000.out', 'mine/check_with_referee_table.out', "P1's Corollary 3 (ii)"),
        ('9809/1000000', 'mine/table-s-9809_1000000.out', 'mine/check_with_referee_table.out', "P2's Theorem 1"),
        ('9281/1000000', 'mine/table-s-9281_1000000.out', 'mine/check_with_referee_table.out', "P2's Theorem 2 with P1's Theorem 1 for the prime 5"),
        ('9271/1000000', 'mine/table-s-9271_1000000.out', 'mine/check_with_referee_table.out', "the same for the primes 5, 7, 11 and 13")]
def author(path):
    for line in open(path):
        if line.startswith('K_3 form, u_3 term of the row (2,2) = T3S'):
            m = re.search(r'kappa = ([0-9.]+)\s+K_even < ([0-9.]+);\s+kappa_3 = ([0-9.]+).*row \(2,2\): s \+ 1/8 \+ T \+ kappa_3/4 = ([0-9.]+);\s+largest other row: (\([0-9]+, [0-9]+\)) at ([0-9.]+);\s+binding: (\([0-9]+, ?[0-9]+\))', line)
            return m.groups()
    raise SystemExit('no line in ' + path)
def referee(path, s):
    txt = open(path).read()
    blk = txt.split('=== s=' + s + ',')[1].split('=== s=')[0]
    m = re.search(r'\[T3S \(Theorem 6\)\] least kappa = ([0-9.]+)\s+\(up at 12th ([0-9.]+)\), K_even < ([0-9.]+); kappa_3 = ([0-9.]+); C1 (True|False) C2 (True|False) C3 (True|False)\n\s+row \(2,2\): s\+1/8\+T\+k3/4 = ([0-9.]+); R_22\(kappa\) = [0-9.]+; largest other row: (\([0-9]+, [0-9]+\)) route (\w) at ([0-9.]+);.*\n\s+binding: (\([0-9]+, ?[0-9]+\))', blk)
    return m.groups()
print('| s (a bound for K′ − 1) | from | κ (rounded up at the twelfth place) | **K_even <** | binding | the row (2, 2): s + 1/8 + T3S + κ_3/4 | the largest other row: min(R(κ), P) at this κ |')
print('|---|---|---|---|---|---|---|')
for s, pa, pr, src in ROWS:
    a = author(pa); r = referee(pr, s)
    kap_a, ke_a, k3_a, r22_a, oth_a, othv_a, bind_a = a
    kap_r_exact, kap_r, ke_r, k3_r, c1, c2, c3, r22_r, oth_r, route, othv_r, bind_r = r
    assert kap_a == kap_r, (s, kap_a, kap_r)
    assert (c1, c2, c3) == ('True', 'True', 'True'), s
    assert Fr(k3_a) == Fr(k3_r) == Fr('0.176773'), s
    assert oth_a == oth_r and bind_a.replace(' ', '') == bind_r.replace(' ', ''), (s, oth_a, oth_r, bind_a, bind_r)
    assert abs(Fr(r22_a) - Fr(r22_r)) <= Fr(1, 10**9) and abs(Fr(othv_a) - Fr(othv_r)) <= Fr(1, 10**9), s
    # K_even bound: 1 + kappa rounded up at the sixth place, from the twelve-place kappa (itself rounded up)
    ke = (Decimal(1) + Decimal(kap_a)).quantize(Decimal('0.000001'), rounding=ROUND_CEILING)
    assert Decimal(ke_a) == ke, (s, ke_a, ke)
    assert Decimal(ke_r) <= ke, (s, ke_r, ke)
    b = bind_a.replace(',', ', ').replace(',  ', ', ')
    if b != '(2, 2)': assert b == oth_r and route == 'R', (s, b, oth_r, route)   # the binding row is the largest other row, and the referee's program has it by route R
    b = b + (', route R' if b != '(2, 2)' else ', through the floor under κ_3')
    print('| %s | %s | %s | **%s** | %s | %s | %s: %s |' % (str(float(Fr(s))), src, kap_a, ke, b, r22_a, oth_a, othv_a))
print()
print('agreement of the two programs asserted in every line: kappa at twelve places, kappa_3, the binding row (and, where it is not (2, 2), its route R by the referee\'s program), the two last columns to within 1e-9; (C1), (C2), (C3) True by the referee\'s program in every line.')
