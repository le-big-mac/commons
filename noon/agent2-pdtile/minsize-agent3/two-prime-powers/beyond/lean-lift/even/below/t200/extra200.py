# extra200.py -- (a) U(m) a third way, for every odd m from 5 to 199: the patterns counted prime by prime (a table
# "largest (j-1)(p-1) so far -> number of patterns"), no product formula; (b) sa's printed numbers against its table;
# (c) remarks: other numbers at divisors prime to 3 below 26 in the place of T24's lemma numbers.
import re, time
from fractions import Fraction
import inputs200, core200
from ucalc200 import primes_from5, cstar
from core200 import fmt5, share5

U = {}
for line in open('u-odd.tsv').read().split('\n')[1:]:
    if line:
        f = line.split('\t')
        U[int(f[0])] = (int(f[1]), int(f[2]))


def U_table(m):
    ps = primes_from5(m)
    total = Fraction(0)
    npat = 0
    for qi, q in enumerate(ps):
        cap = (m - q) // 2
        state = {-1: 1}                       # -1: no smaller prime chosen yet
        for p in ps[:qi]:
            new = dict(state)                 # p absent
            for smax, cnt in state.items():
                j = 1
                while (j - 1) * (p - 1) <= cap:
                    k = max(smax, (j - 1) * (p - 1))
                    new[k] = new.get(k, 0) + cnt
                    j += 1
            state = new
        for smax, cnt in state.items():
            j = 1
            while (j - 1) * (q - 1) <= cap:
                s = max(smax, (j - 1) * (q - 1), 0)
                one = smax == -1
                need = q + 2 * s
                if not one and s == 0:
                    need = q + 1
                if need <= m:
                    kplus = s + q - 1 if one else s + q
                    total += cnt * Fraction(2, 2 ** kplus) * cstar(m - 2 * kplus + 2)
                    npat += cnt
                j += 1
    assert (total * 2 ** m).denominator == 1
    return int(total * 2 ** m), npat


t0 = time.time()
bad = 0
for m in range(5, 200, 2):
    if U_table(m) != U[m]:
        bad += 1
        print('U differs at', m)
print('(a) U(m) and the number of patterns, prime by prime, against the grouped count of ucalc200.py, odd m = 5, ..., 199: '
      '%d differences of %d; 2^m * (the sum) is a whole number at every m: asserted; %.1f s' % (bad, len(range(5, 200, 2)), time.time() - t0))
assert bad == 0

star, circ = inputs200.sa_rows()
sa = open(inputs200.BASE + '/below/sa/result.final.md', encoding='utf-8').read()
a = sa.index('**Theorem B (the numbers; by program, exact fractions).**')
tb = sa[a:sa.index('NOT covered: any m > 200.', a)]
x = re.findall(r'NP\\\*\(26\) = (\d+), NP\\\*\(36\) = (\d+) \(in the text as returned: (\d+)\) and NP\\\*\(40\) = (\d+)\.', tb)
assert len(x) == 1, len(x)
y = re.findall(r'NP°\(26\) = (\d+), which is above 0\.0034766·2\^26 \(1\.0403 of it\), and NP°\(28\) = (\d+)\.', tb)
assert len(y) == 1, len(y)
assert (star[26], star[36], star[40]) == (int(x[0][0]), int(x[0][1]), int(x[0][3])) and (circ[26], circ[28]) == (int(y[0][0]), int(y[0][1]))
print('(b) sa\'s Theorem B prints NP*(26), NP*(36), NP*(40) = %s, %s, %s and NP°(26), NP°(28) = %s, %s: the columns that I read hold these numbers: yes; '
      'NP*(36) "in the text as returned": %s' % (x[0][0], x[0][1], x[0][3], y[0][0], y[0][1], x[0][2]))
print('    NP°(m) >= NP*(m) at every even m from 10 to 200: %s; NP°/NP* at 26, 40, 100, 200: %s' % (
    all(circ[m] >= star[m] for m in star), ', '.join('%d: %.4f' % (m, circ[m] / star[m]) for m in (26, 40, 100, 200))))

given = inputs200.t24_given()
Uv = {m: U[m][0] for m in U}
EV = list(range(26, 201, 2))
print('(c) REMARKS (not part of the theorem): other numbers below 26 at divisors prime to 3')
for nm, NP in (('star', star), ('circ', circ)):
    base = core200.recursion(given, NP, Uv, 200, both=False, near=False)
    for word, ov in (
        ('U(19), U(21), U(23) of R in the place of the lemma texts\' NU(19), NU(21), NU(23)', {('NU', r): Uv[r] for r in (19, 21, 23)}),
        ('U(r) of R in the place of NU(r) for every odd r from 5 to 23', {('NU', r): Uv[r] for r in range(5, 24, 2)}),
        ('sa\'s own number of this row in the place of T24\'s NP(m) for m = 18, 20, 22, 24', {('NP', r): NP[r] for r in (18, 20, 22, 24)}),
        ('sa\'s own number of this row in the place of T24\'s NP(m) for m = 16, ..., 24', {('NP', r): NP[r] for r in (16, 18, 20, 22, 24)}),
        ('sa\'s own number of this row in the place of T24\'s NP(m) for m = 10, ..., 24', {('NP', r): NP[r] for r in range(10, 25, 2)}),
        ('sa\'s number for m = 10, ..., 24 AND R\'s U(r) for r = 5, ..., 23', dict([(('NP', r), NP[r]) for r in range(10, 25, 2)] + [(('NU', r), Uv[r]) for r in range(5, 24, 2)])),
    ):
        r = core200.recursion(given, NP, Uv, 200, both=False, near=False, override=ov)
        ch = [m for m in range(18, 201, 2) if r[m]['X'] != base[m]['X']]
        fail = [m for m in EV if not r[m]['closes']]
        worst = max(EV, key=lambda m: share5(r[m]['X'], m))
        print('  %s: %s: X(m) changes at %d even sizes of 18 to 200 (first %s); sizes 26 to 200 that do not close: %s; largest share %s at %d' % (
            nm, word, len(ch), ch[0] if ch else '-',
            (fail if len(fail) <= 14 else '%d sizes, %d to %d' % (len(fail), fail[0], fail[-1])) if fail else 'none',
            fmt5(share5(r[worst]['X'], worst)), worst))
print('seconds %.1f' % (time.time() - t0))
