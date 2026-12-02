# lift7.py -- a start file (n, C) is lifted to modulus 7n with residue 0 modulo 7: usage lift7.py IN OUT
import sys
n, C = eval(open(sys.argv[1]).read()); assert n % 7
def l(x):
    for y in range(x, 7 * n, n):
        if y % 7 == 0: return y
open(sys.argv[2], 'w').write(repr((7 * n, [l(x) for x in C])) + '\n')
print(7 * n, [l(x) for x in C])
