from ref18core import analyse
def crt(r3, r5, r7, n=105):
    return next(x for x in range(n) if x % 3 == r3 and x % 5 == r5 and x % 7 == r7)
def show(name, B, n=105):
    r = analyse(B, n)
    print(name, sorted(B), {k: v for k, v in r.items() if k not in ('cls', 'm', 'n', 'F0', 'E_in_II')}, 'S\'+N\' =', r['Sp'] + r['Np'])
# (10,2,2,2,2): K_1 six elements of the class of ten in six classes modulo 7; K_2, K_3 = (2,1,1,1,1) in the seventh class
B = [crt(0, 0, t) for t in range(1, 7)] + [crt(1, r, 0) for r in (0, 0, 1, 2, 3, 4)] + [crt(2, r, 0) for r in (0, 0, 1, 2, 3, 4)]
show('(10,2,2,2,2) k=(6,0,0,0,0),(2,1,1,1,1)x2, T=K_c in one class mod 7', B)
# (8,4,2,2,2): k = (0,3,1,1,1) -> A-vector (8,1,1,1,1); k=(4,2,0,0,0) -> (4,2,2,2,2); third = (4,-1..) no.  try (2,1,1,1,1)x? 
for ks in [((6,0,0,0,0),(2,1,1,1,1),(0,3,1,1,1)), ((4,2,0,0,0),(4,2,0,0,0),(0,0,2,2,2)), ((4,2,0,0,0),(2,1,1,1,1),(2,1,1,1,1))]:
    for r7s in [((1,2,3,4,5,6),(0,)*6,(0,)*6), ((0,)*6,(0,)*6,(0,)*6), ((1,2,3,4,5,6),(0,)*6,(1,2,3,4,5,6))]:
        B = []
        for c in range(3):
            res5 = [t for t in range(5) for _ in range(ks[c][t])]
            B += [crt(c, res5[u], r7s[c][u]) for u in range(6)]
        show('(8,4,2,2,2) ' + str(ks) + str(r7s), B)
