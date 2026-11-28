from decimal import Decimal, getcontext
getcontext().prec = 40
pi = Decimal('3.14159265358979323846264338327950288419716939937510')
r = (Decimal(2) / pi).sqrt()
for name, k in (('1.1774991551864', '1.1774991551864'), ('1.247776', '1.247776'), ('1.177368 (section 21, lower)', '1.177368'), ('9876481/8388608', None), ('1.248953 (section 21, upper)', '1.248953')):
    v = Decimal(9876481) / Decimal(8388608) if k is None else Decimal(k)
    print(f'sqrt(2/pi) * {name} = {r * v:.10f}')
