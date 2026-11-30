# The multisets that the text names, recounted with my own programs.
import sys
sys.argv = ['t20.py', '0', '0', 'none']
import pieces20, cyc, list_c
import importlib.util
spec = importlib.util.spec_from_file_location('t20mod', 't20.py')
src = open('t20.py').read().split("MODL = [")[0]          # the definitions only, not the runs
ns = {}
exec(compile(src, 't20-defs', 'exec'), ns)
analyse = ns['analyse']
cases = [
    ('the brief\'s multiset, Z_2835', 2835, [779, 779, 780, 780, 1156, 1156, 1633, 1633, 1940, 1940, 1967, 1967, 2238, 2238, 2307, 2307, 2569, 2569, 2736, 2736]),
    ('the text\'s built (12,2,2,2,2), Z_15', 15, [3, 3, 5, 5, 5, 5, 5, 5, 6, 6, 9, 9, 10, 10, 10, 10, 10, 10, 12, 12]),
    ('the text\'s n7x example, Z_105', 105, [0, 4, 19, 21, 29, 34, 42, 44, 59, 63, 64, 74, 79, 84, 84, 84, 84, 89, 94, 104]),
]
for name, n, B in cases:
    o = analyse(B, n)
    extra = ''
    if 'k' in o:
        kX, kY, kZ = o['k']
        extra = ' FF %d FC %d CF %d' % (list_c.FF(kX, kY, kZ), list_c.FC(kX, kY), list_c.FC(kX, kZ))
    print(name, '|', o, extra)

# a multiset of my run 'one' (seed 203) with exactly one large union and |S'| = 128
n = 525
B = [3, 30, 30, 30, 30, 55, 205, 206, 213, 303, 314, 314, 317, 356, 363, 370, 430, 437, 463, 478]
o = analyse(B, n)
print('mine, exactly one large, Z_525 |', o)
Bo, j0 = pieces20.reorder(B, n)
for name, part in (('X', Bo[0:8]), ('Y', Bo[8:14]), ('Z', Bo[14:20])):
    print('  ', name, part, 'mod 5:', sorted(b % 5 for b in part), 'mod 25:', sorted(b % 25 for b in part), 'mod 7:', sorted(b % 7 for b in part))
