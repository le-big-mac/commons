from decimal import Decimal, getcontext
getcontext().prec = 30
r = (Decimal(2)/Decimal('3.14159265358979323846264338327950288')).sqrt()
for k in ('1.193470', '1.205561', '1.191097', '1.247776', '1.1774991551864'):
    print(k, '->', r*Decimal(k))
