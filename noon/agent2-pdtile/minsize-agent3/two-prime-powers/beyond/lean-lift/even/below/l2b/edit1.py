# edit1.py -- adds to l2lib.py a form of the sum for |E| that keeps no rows of binomial coefficients (for the tests far out)
p = 'l2lib.py'
s = open(p).read()
old = '''    cx, cy, cz = crow(T, x), crow(T, y), crow(T, z)
    lo = min(x, y, z)
'''
new = '''    lo = min(x, y, z)
    if getattr(T, 'iterE', False):
        if smin > lo:
            return 0
        kx, ky, kz = (x + smin) // 2, (y + smin) // 2, (z + smin) // 2
        ax, ay, az = comb(x, kx), comb(y, ky), comb(z, kz)
        tot = 0
        s = smin
        while True:
            tot += ax * ay * az
            s += 2
            if s > lo:
                break
            ax = ax * (x - kx) // (kx + 1); kx += 1
            ay = ay * (y - ky) // (ky + 1); ky += 1
            az = az * (z - kz) // (kz + 1); kz += 1
        return 2 * tot
    cx, cy, cz = crow(T, x), crow(T, y), crow(T, z)
'''
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
print('edited')
