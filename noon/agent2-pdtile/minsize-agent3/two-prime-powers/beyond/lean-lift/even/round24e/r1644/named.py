"""Role R1644: the multisets that the text names, built without any random choice, printed and counted (asserting counter).
 M1  (6,6,4,4,4): Y inside one class of six, Z two and two in the two classes of six: S' at 15 is 4096 (the map: 2880)
 M2  (6,6,6,4,2): Y inside one class of six, Z two and two in that class and another six: 3840 (the map: 2700)
 M3  the best multiset of the row with a level of 11, (4,2^10): 500818
 M4  the best multiset known (pairs, the coordinator's): 500810
usage: named.py"""
import cnt1644, arith1644 as ar
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
X = [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]
C0 = [x for x in X for _ in (0, 1)]; Y0 = [3646] * 4; Z0 = [8021] * 4
def build5(s, y, z):
    c = [st - yt - zt for st, yt, zt in zip(s, y, z)]
    c5 = [t for t in range(5) for _ in range(c[t])]; y5 = [t for t in range(5) for _ in range(y[t])]; z5 = [t for t in range(5) for _ in range(z[t])]
    f = lambda b, r5: crt([b % 243, r5, b % 7], [243, 5, 7])
    return [f(b, r) for b, r in zip(C0, c5)], [f(b, r) for b, r in zip(Y0, y5)], [f(b, r) for b, r in zip(Z0, z5)]
for name, s, y, z, want, mapnum in (('M1', (6,6,4,4,4), (0,4,0,0,0), (2,2,0,0,0), 4096, 2880), ('M2', (6,6,6,4,2), (0,0,4,0,0), (0,2,2,0,0), 3840, 2700)):
    C, Y, Z = build5(s, y, z)
    print('%s on Z_8505: C = %s, Y = %s, Z = %s' % (name, sorted(C), sorted(Y), sorted(Z)))
    r = cnt1644.analyse(8505, C, Y, Z, name)
    assert r['firstII'].get(15) == want and r['S_PP'] == want and r['F'] == want and ar.F(s, y, z) == want
    best = max(ar.F(s, yy, zz) for yy in ar.VEC for zz in ar.VEC if all(a + b <= c for a, b, c in zip(yy, zz, s)) and ar.heavy20(s, yy) and ar.heavy20(s, zz))
    assert best == want
    print('   %s: %d signings of S\' outside N\'(B) are first bad at 15 (the map has %d for this list); F = %d is the largest F of the list' % (name, r['firstII'][15], mapnum, want))
c11 = [k for k in range(1, 9) for _ in (0, 1)]; y11 = [9, 9, 10, 10]; z11 = [0, 0, 0, 0]
C = [crt([a, b], [8505, 11]) for a, b in zip(C0, c11)]; Y = [crt([a, b], [8505, 11]) for a, b in zip(Y0, y11)]; Z = [crt([a, b], [8505, 11]) for a, b in zip(Z0, z11)]
print('M3 on Z_93555: C = %s, Y = %s, Z = %s' % (sorted(C), sorted(Y), sorted(Z)))
r = cnt1644.analyse(93555, C, Y, Z, 'M3')
assert (r['total'], r['outside'], r['E'], r['S'], r['IIIo'], r['Np']) == (3204974, 500818, 382096, 8706, 79488, 30528)
import collections
B = C + Y + Z
for q in (3, 5, 7, 11): print('   M3 classes modulo %d: %s' % (q, sorted(collections.Counter(b % q for b in B).values(), reverse=True)))
r = cnt1644.analyse(8505, C0, Y0, Z0, 'M4')
assert (r['total'], r['outside']) == (3204966, 500810)
print('named.py: every assertion passed')
