"""agent3, 29 November 2026.  The shape of a multiset on a modulus: for each prime power q dividing the modulus exactly
(and for each lower power of its prime), the sizes of the classes modulo q, largest first.  usage: shape.py MODULUS b1,b2,..."""
import sys, collections
n = int(sys.argv[1]); B = [int(x) % n for x in sys.argv[2].replace('[', '').replace(']', '').replace(' ', '').split(',')]
f = {}; k = n; p = 2
while p * p <= k:
    while k % p == 0: f[p] = f.get(p, 0) + 1; k //= p
    p += 1
if k > 1: f[k] = f.get(k, 0) + 1
out = []
for p, e in f.items():
    for j in range(1, e + 1):
        c = collections.Counter(b % p ** j for b in B); sizes = sorted(c.values(), reverse=True)
        out.append('%d: (%s)' % (p ** j, ', '.join(str(s) for s in sizes if s > 1) + (', ' if any(s > 1 for s in sizes) and sizes.count(1) else '') + ('1^%d' % sizes.count(1) if sizes.count(1) else '')))
print('%d elements on Z_%d; classes modulo  %s' % (len(B), n, ';  '.join(out)))
