import re, sys
from fractions import Fraction
def fac(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
for path in sys.argv[1:]:
    t = open(path, encoding='utf-8').read()
    ms = sorted({int(x) for x in re.findall(r'Z_\(?(\d+)\)?', t)})
    out = []
    for m in ms:
        f = fac(m)
        tag = ''
        if any(p >= 11 and e >= 2 for p, e in f.items()): tag = ' <<< square of a prime >= 11'
        if any(p >= 11 for p in f) and any(e >= 2 for e in f.values()): tag += ' [prime>=11 present, not squarefree]'
        out.append(f"{m}={'.'.join(f'{p}^{e}' if e > 1 else str(p) for p, e in sorted(f.items()))}{tag}")
    print(path.split('/')[-1], ':', '; '.join(out))
# the limits, with a rigorous enclosure of pi (3.14159265358979323846 < pi < 3.14159265358979323847)
from decimal import Decimal, getcontext, ROUND_FLOOR, ROUND_CEILING
getcontext().prec = 40
pilo, pihi = Decimal('3.14159265358979323846'), Decimal('3.14159265358979323847')
def sq_lo(x):
    getcontext().rounding = ROUND_FLOOR; return x.sqrt()
def sq_hi(x):
    getcontext().rounding = ROUND_CEILING; return x.sqrt()
lo, hi = Decimal('0.6608872609'), Decimal('0.6608872972')
getcontext().rounding = ROUND_FLOOR; a = sq_lo(Decimal(2) / pihi) * lo
getcontext().rounding = ROUND_CEILING; b = sq_hi(Decimal(2) / pilo) * hi
print('limit lower >=', a); print('limit upper <=', b)
print('printed ends differ by', hi - lo)
sqv, cstar, ten = Decimal('0.66088729718574'), Decimal('0.6608872609803322459'), Decimal('0.6608872609462')
print('SQ - c* ~', sqv - cstar, ' SQ - ten primes ~', sqv - ten)
print('old bound - (OO):', Decimal('0.661842562') - Decimal('0.656564'), ' new - (OO):', hi - Decimal('0.656564'))
