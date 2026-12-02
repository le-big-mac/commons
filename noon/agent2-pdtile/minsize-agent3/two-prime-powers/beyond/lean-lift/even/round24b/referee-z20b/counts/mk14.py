# mk14.py -- fourteen elements with 3-split (10,2,2) built to reach W18's 580 = 420 + 152 + 8: the class of ten is three times
# the class of ten of the tree with 824 (3-split (6,2,2), |Z| = 38 expected), with residues (4,2,2,1,1) modulo 5; each pair
# has one element in each of the two classes modulo 5 that hold one element of the class of ten.
from zc20 import analyze, show
def crt2(r, q, s, p):
    for x in range(r, q * p, q):
        if x % p == s: return x
r81 = [0, 0, 18, 18, 6, 6, 3, 3, 9, 9]; r5 = [0, 0, 0, 0, 1, 1, 2, 2, 3, 4]
D = [crt2(a, 81, b, 5) for a, b in zip(r81, r5)] + [crt2(1, 81, 3, 5), crt2(1, 81, 4, 5), crt2(2, 81, 3, 5), crt2(2, 81, 4, 5)]
r = analyze(405, D)
print('built on Z_405: %s' % D)
print('   |Z(D)| = %d against 580: %s;  %s' % (r['Z'], 'ABOVE' if r['Z'] > 580 else ('EQUAL' if r['Z'] == 580 else 'below'), show(r)))
r10 = analyze(405, D[:10]); print('   the class of ten alone: |Z| = %d, split %s' % (r10['Z'], r10['split']))
open('planted14.txt', 'w').write(repr((405, D)) + '\n')
