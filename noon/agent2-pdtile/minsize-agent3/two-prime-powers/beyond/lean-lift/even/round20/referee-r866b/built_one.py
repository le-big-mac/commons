# Referee's own: built multisets with exactly one large union beside a union with 20 signings of N_7x (N_5 empty),
# all of X u Y in one class modulo 7 (so that a signing bad at 5 is bad at 35).
import sys
sys.argv = ['t20.py', '0', '0', 'none']
src = open('t20.py').read().split("MODL = [")[0]
ns = {}
exec(compile(src, 't20-defs', 'exec'), ns)
analyse, crt = ns['analyse'], ns['crt']


def mk(X, Y, Z, mods):
    out = []
    for r3, part in ((0, X), (1, Y), (2, Z)):
        for res in part:
            out.append(crt([r3] + list(res), mods))
    return out


X = [(0, 0)] * 4 + [(1, 0), (2, 0), (3, 0), (4, 0)]
Zs = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)]
cases = {
    'X u Y (6,2,2,2,2), X u Z ((8,1^6);0) of 7': (X, [(0, 0), (0, 0), (1, 0), (2, 0), (3, 0), (4, 0)], Zs),
    'X u Y (4,4,2,2,2), X u Z ((8,1^6);0) of 7': (X, [(1, 0), (1, 0), (1, 0), (2, 0), (3, 0), (4, 0)], Zs),
    'both unions ((8,1^6);0) of 7 (neither large)': (X, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)], Zs),
    'X u Y (6,2,2,2,2) with Y in several classes of 7': (X, [(0, 1), (0, 1), (1, 0), (2, 0), (3, 0), (4, 0)], Zs),
    'X u Y (6,2,2,2,2), Y the class of six; X u Z (2^7) of 7': ([(0, 0), (0, 0), (1, 1), (1, 1), (2, 2), (2, 2), (3, 3), (3, 3)], [(4, 0)] * 6, [(0, 4), (0, 4), (1, 5), (1, 5), (2, 6), (2, 6)]),
}
for name, (X_, Y_, Z_) in cases.items():
    B = mk(X_, Y_, Z_, [3, 5, 7])
    o = analyse(B, 105)
    print(name, '| Z_105', sorted(B), '|', {k: o[k] for k in ('kind', 'Sp', 'TX', 'TY', 'TZ', 'Np', 'nXY', 'nXZ', 'nYZ', 'n5XY', 'n5XZ', 'total')})
